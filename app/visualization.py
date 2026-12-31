from decimal import Decimal


def is_numeric(value):
    return isinstance(value, (int, float, Decimal))


def determine_visualization(question, data):

    if not data:
        return {
            "chart_type": None,
            "x_axis": None,
            "y_axis": None,
            "label": None
        }

    columns = list(data[0].keys())

    numeric_columns = [
        column
        for column in columns
        if is_numeric(data[0][column])
    ]

    categorical_columns = [
        column
        for column in columns
        if column not in numeric_columns
    ]

    # -----------------------------------------
    # 1. Single numeric value → KPI
    # -----------------------------------------

    if len(data) == 1 and len(numeric_columns) == 1 and not categorical_columns:

        return {
            "chart_type": "kpi",
            "x_axis": None,
            "y_axis": numeric_columns[0],
            "label": None
        }

    # -----------------------------------------
    # 2. Single category + numeric value
    #    → KPI with label
    # -----------------------------------------

    if len(data) == 1 and categorical_columns and numeric_columns:

        return {
            "chart_type": "kpi",
            "x_axis": None,
            "y_axis": numeric_columns[0],
            "label": categorical_columns[0]
        }

    # -----------------------------------------
    # 3. Multiple rows with category + number
    #    → Bar chart
    # -----------------------------------------

    if len(data) > 1 and categorical_columns and numeric_columns:

        return {
            "chart_type": "bar",
            "x_axis": categorical_columns[0],
            "y_axis": numeric_columns[0],
            "label": None
        }

    # -----------------------------------------
    # 4. Fallback
    # -----------------------------------------

    return {
        "chart_type": "table",
        "x_axis": None,
        "y_axis": None,
        "label": None
    }