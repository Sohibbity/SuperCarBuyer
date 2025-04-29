

# Market Check endpoints
AUTOCOMPLETE_ENDPOINT = "https://mc-api.marketcheck.com/v2/search/car/auto-complete"
VEHICLE_LISTING_ENDPOINT = "https://mc-api.marketcheck.com/v2/search/car/active"


# Market Check API Keys
API_KEY_ONE = "hlFuqeTLlFBA8t2S6WXoKBaNo6OcLOIi"  # Soheeby@gmail.com, limit exceeded
API_KEY_TWO = "G3dpTeCJ6U9IHv1vUztiw8lh860vbA8v"  # Soheebyw@icloud.com

# Parameter keys used in MarketCheck API requests
# These are passed in for endpoints like vehicle listings and autocomplete.
# Defining these here as a single source of information for what params are passed to the available endpoints
# I.E. Autocomplete/ Inventory Search
PARAM_API_KEY = "api_key"
PARAM_YEAR = "year"
PARAM_MAKE = "make"
PARAM_MODEL = "model"
PARAM_TRIM = "trim"
PARAM_ZIP = "zip"
PARAM_RADIUS = "radius"
PARAM_START = "start"
PARAM_ROWS = "rows"
PARAM_FIELD = "field"
PARAM_INPUT = "input"