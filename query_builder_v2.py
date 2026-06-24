def build_query(plan):
    intent = plan.get('intent')
    metric = plan.get('metric')
    group_by = plan.get('group_by')
    filters = plan.get('filters', [])
    limit = plan.get('limit')

    base_df = "df"

    if filters:
        conditions = []
        for filter in filters:
            column = filter['column']
            value = filter['value']
            conditions.append(f"{base_df}['{column}'] == '{value}'")

        condition_string = " & ".join(conditions)
        
        base_df = ( f"{base_df}[{condition_string}]" )

    if intent == 'count_distinct':
        return f"{base_df}['{metric}'].nunique()"
    
    if intent == 'count':
        return f"{base_df}['{metric}'].count()"
    
    if intent == 'sum':
        return f"{base_df}['{metric}'].sum()"
    
    if intent == 'groupby':
        return (
            f"{base_df}"
            f".groupby('{group_by}')"
            f"['{metric}'].sum()"
            ".sort_values(ascending=False)"
        )
    
    if intent == 'min':
        return f"{base_df}['{metric}'].min()"
    
    if intent == 'max':
        return f"{base_df}['{metric}'].max()"
    
    if intent == 'mean':
        return f"{base_df}['{metric}'].mean()"
    
    if intent == "top_n":

        if limit is None:
            limit = 5

        return (
            f"{base_df}"
            f".groupby('{group_by}')"
            f"['{metric}']"
            ".sum()"
            ".sort_values(ascending=False)"
            f".head({limit})"
        )

    return None
