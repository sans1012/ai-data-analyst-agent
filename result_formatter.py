# result_formatter.py

def format_result(result):

    try:

        return result.head(10).to_string()

    except:

        return str(result)