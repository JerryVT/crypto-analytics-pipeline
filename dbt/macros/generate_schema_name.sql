-- This macro generates the schema name for a model.
-- If a custom schema name is provided, it uses that; otherwise, it defaults to the target schema.
-- This allows for flexible schema management based on user input or default settings.
{% macro generate_schema_name(custom_schema_name, node) -%}
    {%- if custom_schema_name is none -%}
        {{ target.schema }}
    {%- else -%}
        {{ custom_schema_name | trim }}
    {%- endif -%}
{%- endmacro %}
