{{ config(materialized='table') }}

with events as (
    select * from {{ ref('stg_events') }}
)

select
    platform,
    event_type,
    count(event_id) as total_events,
    count(distinct user_id) as unique_users,
    max(event_timestamp) as last_event_at
from events
group by 1, 2
