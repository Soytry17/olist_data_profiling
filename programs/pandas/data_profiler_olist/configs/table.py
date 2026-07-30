BRAZILIAN_STATES = [
    "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA",
    "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN",
    "RS", "RO", "RR", "SC", "SP", "SE", "TO",
]

TABLES = {
    "olist_customers": {
        "file": "datasets/olist_customers_dataset.csv",
        "rules": {
            "primary_key":   "customer_id",
            "row_count_min": 1000,
            "not_null":      ["customer_id", "customer_unique_id", "customer_zip_code_prefix", "customer_city", "customer_state"],
            "not_negative":  [],
            "not_future":    [],
            "allowed_values": {
                "customer_state": BRAZILIAN_STATES,
            },
        },
        "relationships": [],
    },

    "olist_geolocation": {
        "file": "datasets/olist_geolocation_dataset.csv",
        "rules": {
            "primary_key":   None,
            "row_count_min": 1000,
            "not_null":      ["geolocation_zip_code_prefix", "geolocation_lat", "geolocation_lng", "geolocation_city", "geolocation_state"],
            "not_negative":  [],
            "not_future":    [],
            "allowed_values": {
                "geolocation_state": BRAZILIAN_STATES,
            },
        },
        "relationships": [],
    },

    "olist_sellers": {
        "file": "datasets/olist_sellers_dataset.csv",
        "rules": {
            "primary_key":   "seller_id",
            "row_count_min": 100,
            "not_null":      ["seller_id", "seller_zip_code_prefix", "seller_city", "seller_state"],
            "not_negative":  [],
            "not_future":    [],
            "allowed_values": {
                "seller_state": BRAZILIAN_STATES,
            },
        },
        "relationships": [],
    },

    "olist_products": {
        "file": "datasets/olist_products_dataset.csv",
        "rules": {
            "primary_key":   "product_id",
            "row_count_min": 100,
            "not_null":      ["product_id"],
            "not_negative":  ["product_weight_g", "product_length_cm", "product_height_cm", "product_width_cm"],
            "not_future":    [],
            "allowed_values": {},
        },
        "relationships": [],
    },

    "olist_orders": {
        "file": "datasets/olist_orders_dataset.csv",
        "rules": {
            "primary_key":   "order_id",
            "row_count_min": 1000,
            "not_null":      ["order_id", "customer_id", "order_status", "order_purchase_timestamp"],
            "not_negative":  [],
            "not_future":    [],
            "allowed_values": {
                "order_status": [
                    "delivered", "shipped", "canceled", "processing",
                    "invoiced", "approved", "unavailable", "created",
                ],
            },
        },
        "relationships": [
            {
                "fk_col":    "customer_id",
                "ref_table": "olist_customers",
                "ref_col":   "customer_id",
            },
        ],
    },

    "olist_order_items": {
        "file": "datasets/olist_order_items_dataset.csv",
        "rules": {
            "primary_key":   None,
            "composite_key": ["order_id", "order_item_id"],  # item number is sequential per order
            "row_count_min": 1000,
            "not_null":      ["order_id", "order_item_id", "product_id", "seller_id", "price", "freight_value"],
            "not_negative":  ["price", "freight_value"],
            "not_future":    [],
            "allowed_values": {},
        },
        "relationships": [
            {
                "fk_col":    "order_id",
                "ref_table": "olist_orders",
                "ref_col":   "order_id",
            },
            {
                "fk_col":    "product_id",
                "ref_table": "olist_products",
                "ref_col":   "product_id",
            },
            {
                "fk_col":    "seller_id",
                "ref_table": "olist_sellers",
                "ref_col":   "seller_id",
            },
        ],
    },

    "olist_order_payments": {
        "file": "datasets/olist_order_payments_dataset.csv",
        "rules": {
            "primary_key":   None,
            "composite_key": ["order_id", "payment_sequential"],  # sequential installment number per order
            "row_count_min": 1000,
            "not_null":      ["order_id", "payment_sequential", "payment_type", "payment_installments", "payment_value"],
            "not_negative":  ["payment_value", "payment_installments"],
            "not_future":    [],
            "allowed_values": {
                "payment_type": ["credit_card", "boleto", "voucher", "debit_card", "not_defined"],
            },
        },
        "relationships": [
            {
                "fk_col":    "order_id",
                "ref_table": "olist_orders",
                "ref_col":   "order_id",
            },
        ],
    },

    "olist_order_reviews": {
        "file": "datasets/olist_order_reviews_dataset.csv",
        "rules": {
            "primary_key":    None,
            "composite_key":  ["review_id", "order_id"],  # true unique identity
            "row_count_min":  1000,
            "not_null":       ["review_id", "order_id", "review_score"],
            "not_negative":  [],
            "not_future":    [],
            "allowed_values": {
                "review_score": [1, 2, 3, 4, 5],
            },
            "nullable": [
                "review_comment_title",    # optional — customers may skip the title
                "review_comment_message",  # optional — customers may skip the comment
            ],
        },
        "relationships": [
            {
                "fk_col":    "order_id",
                "ref_table": "olist_orders",
                "ref_col":   "order_id",
            },
        ],
    },

    "product_category_name_translation": {
        "file": "datasets/product_category_name_translation.csv",
        "rules": {
            "primary_key":   "product_category_name",
            "row_count_min": 10,
            "not_null":      ["product_category_name", "product_category_name_english"],
            "not_negative":  [],
            "not_future":    [],
            "allowed_values": {},
        },
        "relationships": [],
    },
}
