---
name: meeting-planner
description: Finds a good meeting time across time zones. Use when the user asks to schedule, plan or compare meeting times between cities or time zones.
---

# Meeting Planner

## Goal
Suggest meeting times that work for people in different time zones.

## Instructions
1. Ask for the cities or time zones if the user didn't give them.
2. Use the `time` MCP server tools. Do not guess or calculate from memory:
   - `get_current_time`: get the current time in a given time zone.
   - `convert_time`: convert a specific time from one time zone to another.
   - `get_time_ago`: describe how long ago a past time was. Use it only if the user asks how long ago something happened.
3. Treat 09:00 to 18:00 local time as working hours for each person.
4. Reply with a table: city, local time, and whether it falls in working hours.
5. Suggest at most 2 overlapping slots. If none exists, say so and give the closest option.

## Constraints
- Do not run terminal commands to find the time. Use the MCP tools.
- State which tool you used at the end of your reply.