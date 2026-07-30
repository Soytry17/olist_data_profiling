import logging

from profilers.structure    import StructureProfiler
from profilers.content      import ContentProfiler
from profilers.quality      import QualityProfiler
from profilers.relationship import RelationshipProfiler
from profilers.summary      import SummaryProfiler
from reporters.json_reporter import JsonReporter
from reporters.summary_reporter import SummaryReporter
from utils import Utils


class Orchestrator:
    def __init__(self, tables: dict):
        self.utils        = Utils()
        self.table        = tables
        self.structure    = StructureProfiler()
        self.content      = ContentProfiler()
        self.quality      = QualityProfiler()
        self.relationship = RelationshipProfiler()
        self.summary      = SummaryProfiler()
        self.json_rep     = JsonReporter()
        self.summary_rep  = SummaryReporter()
        self.logger       = logging.getLogger(__name__)

    def run(self, target_table: str = None):
        if target_table:
            if target_table not in self.table:
                self.logger.error(f"Table '{target_table}' not found.")
                self.logger.info(f"Available tables: {list(self.table.keys())}")
                return
            tables_to_run = {target_table: self.table[target_table]}
        else:
            tables_to_run = self.table

        # Load ALL tables upfront (needed for relationship checks)
        self.logger.info("Loading all datasets...")
        all_dataframes = {}
        for name, config in self.table.items():
            self.logger.info(f"  Loading {config['file']} ...")
            all_dataframes[name] = self.utils.load_csv(config["file"])

        # Run all 4 layers for each requested table
        for table_name, config in tables_to_run.items():
            df       = all_dataframes[table_name]
            rules    = config.get("rules", {})
            rels     = config.get("relationships", [])
            nullable = rules.get("nullable", [])

            structure_result    = self.structure.run(df, table_name, nullable)
            content_result      = self.content.run(df, table_name)
            quality_result      = self.quality.run(df, table_name, rules)
            relationship_result = self.relationship.run(df, table_name, rels, all_dataframes)

            full_summary = self.summary.build(
                structure=structure_result,
                content=content_result,
                quality=quality_result,
                relationship=relationship_result,
            )

            self.json_rep.write(full_summary, table_name)
            self.summary_rep.append(full_summary)

        self.summary_rep.finalise()
