with source as (
    -- This 'source' function links back to the name we defined in sources.yml
    select * from {{ source('raw_events', 's3_event_stream') }}
),

flattened as (
    select
        -- The ':' operator reaches inside the JSON 'raw_data' column
        raw_data:event_id::string as event_id,
        raw_data:user_id::int as user_id,
        raw_data:event_type::string as event_type,
        raw_data:platform::string as platform,
        raw_data:timestamp::timestamp as event_timestamp,
        ingested_at as loaded_at_utc
    from source
)

select * from flattened
