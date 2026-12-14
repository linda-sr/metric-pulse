with clickstream as (

    select * from {{ ref('stg_clickstream') }}

),

session_agg as (

    select
        session_id,
        user_id,
        min(event_timestamp)                                                          as session_start,
        max(event_timestamp)                                                          as session_end,
        {{ dbt.datediff('min(event_timestamp)', 'max(event_timestamp)', 'second') }} as duration_seconds,
        count(*)                                                                      as total_events,
        sum(case when event_type = 'page_view' then 1 else 0 end)                     as page_view_count,
        sum(case when event_type = 'feature_click' then 1 else 0 end)                 as feature_click_count,
        count(distinct page)                                                          as distinct_pages_viewed,
        count(distinct feature_name)                                                  as distinct_features_used,
        min(event_date)                                                               as session_date

    from clickstream
    group by session_id, user_id

)

select * from session_agg