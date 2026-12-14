with source as (

    {% if target.type == 'snowflake' %}

    select
        payload:event_id::string        as event_id,
        payload:user_id::integer        as user_id,
        payload:session_id::string      as session_id,
        payload:event_type::string      as event_type,
        payload:page::string            as page,
        payload:feature_name::string    as feature_name,
        payload:timestamp::timestamp    as event_timestamp
    from {{ source('raw_staging', 'clickstream') }}

    {% else %}

    select * from {{ source('raw_staging', 'clickstream') }}

    {% endif %}
),

cleaned as (

    select
        event_id                                        as event_id,
        user_id::integer                                as user_id,
        session_id                                       as session_id,
        lower(trim(event_type))                          as event_type,
        page                                              as page,
        feature_name                                     as feature_name,
        event_timestamp::timestamp                       as event_timestamp,
        event_timestamp::date                            as event_date

    from source

)

select * from cleaned