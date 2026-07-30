class SummaryProfiler:
    def build(self, structure: dict, content: dict, quality: dict, relationship: dict) -> dict:
        table_name = structure.get("table_name", "")

        def _strip(d: dict) -> dict:
            return {k: v for k, v in d.items() if k != "table_name"}

        return {
            "table_name":   table_name,
            "structure":    _strip(structure),
            "content":      _strip(content),
            "quality":      _strip(quality),
            "relationship": _strip(relationship),
        }
