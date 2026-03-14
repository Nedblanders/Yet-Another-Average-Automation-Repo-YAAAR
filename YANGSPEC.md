schema_id: yang_blockly_platform
schema_version: 1.0.0
schema_type: development_contract

product:
  name: YANG Visual Automation Builder
  purpose: >
    Provide a Scratch-like visual editor for network engineers to build
    YANG-based configuration and automation logic without writing code directly.
  users:
    - role: network_engineer
      traits:
        - strong networking knowledge
        - limited software development experience
        - prefers intuitive drag/drop construction
        - expects fast feedback and guardrails
    - role: automation_engineer
      traits:
        - wants reusable templates
        - wants generated code and payloads
        - wants schema-aware validation
    - role: platform_admin
      traits:
        - manages YANG model library
        - controls templates, versions, environments

vision:
  editor_paradigm: hybrid_configuration_and_programming
  explanation: >
    The editor must support both declarative configuration assembly
    (e.g. interfaces, VLANs, BGP neighbors) and procedural program logic
    (e.g. loops, if/else, variables, environment-specific generation).
  primary_output: executable_configuration_program
  output_modes:
    - intermediate_representation
    - yang_json_config
    - netconf_xml
    - restconf_json
    - python_execution_plan
    - dry_run_preview

core_principles:
  - use_yang_as_schema_source
  - use_blockly_as_visual_editor
  - keep_ui_task_focused_not_raw_schema_focused
  - preserve_traceability_from_block_to_yang_path
  - separate_visual_program_from_generated_output
  - support_optional_fields_cleanly
  - support_repeatable_objects_via_loops_or_templates
  - validate_early_and_often
  - keep_program_serializable
  - keep_generated_artifacts_deterministic

model_library:
  source_of_truth:
    upstream_repository: https://github.com/YangModels/yang
    upstream_directories:
      - standard
      - vendor
      - experimental
  local_storage:
    mode: developer_managed_folder
    repository_path: yaar/yang_models
    user_uploads_enabled: false
    developer_workflow:
      - curate required modules from the upstream repository into the local folder
      - keep import and include dependencies together with the curated modules
      - pin supported revisions per vendor and feature set
      - validate curated model sets with pyang before runtime use
      - expose only curated supported models to the YAAR UI
    rationale:
      - keep the supported model set deterministic
      - avoid exposing raw model ingestion UX before the parser and catalog are stable
      - make schema catalog generation reproducible in development and test

system_architecture:
  frontend:
    framework: blockly_embedded_in_browser
    served_by: flask
    responsibilities:
      - render_toolbox
      - render_workspace
      - allow_drag_drop_editing
      - allow_property_editing
      - serialize_workspace_json
      - display_validation_feedback
      - preview_generated_outputs
  backend:
    framework: flask
    responsibilities:
      - ingest_curated_yang_modules
      - resolve_yang_dependencies
      - build_schema_catalog
      - build_block_catalog
      - validate_workspace_program
      - compile_program_to_intermediate_representation
      - render_final_outputs
      - manage_saved_workspaces_and_templates
  schema_engine:
    responsibilities:
      - parse_modules
      - resolve_imports_and_includes
      - understand_types_enums_choices_leafrefs
      - expose_dependency_graph
      - validate_generated_data_against_yang
  persistence:
    responsibilities:
      - read_curated_modules_from_local_folder
      - store_module_catalog_metadata
      - store_workspaces
      - store_templates
      - store_generated_artifacts
      - store_validation_reports

domain_model:
  concept_objects:
    yang_module:
      fields:
        - module_name
        - revision
        - namespace
        - prefix
        - imports
        - includes
        - top_level_nodes
        - dependencies
    schema_node:
      fields:
        - node_id
        - module_name
        - path
        - node_kind
        - name
        - description
        - config_true_false
        - datatype
        - required
        - default
        - enum_values
        - key_fields
        - children
        - constraints
        - when_expression
        - must_expressions
        - leafref_target
        - identityref_base
    config_program:
      fields:
        - program_id
        - version
        - metadata
        - variables
        - blocks
        - execution_roots
        - target_profiles
    execution_context:
      fields:
        - inventory
        - environment
        - site_variables
        - device_variables
        - user_inputs
        - secrets_reference
        - feature_flags

editor_model:
  workspace_type: serial_program_with_config_roots
  root_blocks:
    - program_root
    - config_root
    - template_root
  toolbox_categories:
    - modules
    - interfaces
    - vlans
    - routing
    - system
    - variables
    - logic
    - loops
    - templates
    - validation
    - outputs
  block_connection_model:
    statement_chains: true
    value_inputs: true
    nested_children: true
    mutators_allowed: true
  serialization:
    format: json
    requirements:
      - stable_block_ids
      - stable_field_names
      - serializable_custom_fields
      - versioned_workspace_schema

block_taxonomy:
  foundational_blocks:
    - type: program_root
      purpose: top-level executable visual program
    - type: config_root
      purpose: root container for generated YANG config tree
    - type: module_scope
      purpose: scopes config to a YANG module or vendor model
    - type: target_scope
      purpose: scopes output to one or more devices/targets

  config_blocks:
    - type: container_block
      maps_to: yang_container
    - type: list_block
      maps_to: yang_list
    - type: list_item_block
      maps_to: yang_list_entry
    - type: leaf_assignment_block
      maps_to: yang_leaf
    - type: leaf_list_block
      maps_to: yang_leaf_list
    - type: choice_block
      maps_to: yang_choice
    - type: case_block
      maps_to: yang_case
    - type: augment_block
      maps_to: yang_augment
    - type: grouping_template_block
      maps_to: yang_grouping_or_uses

  logic_blocks:
    - type: if_block
      purpose: conditional inclusion of config or logic
    - type: if_else_block
      purpose: branching logic
    - type: compare_block
      purpose: compare values or variables
    - type: boolean_block
      purpose: logical true_false or composed expressions

  loop_blocks:
    - type: for_each_block
      purpose: iterate over list input
    - type: for_range_block
      purpose: iterate over numeric range
    - type: while_block
      purpose: optional advanced logic
      enabled_in_mvp: false

  variable_blocks:
    - type: define_variable_block
    - type: set_variable_block
    - type: get_variable_block
    - type: object_variable_block
    - type: list_variable_block

  output_blocks:
    - type: generate_config_block
    - type: validate_config_block
    - type: preview_output_block
    - type: emit_restconf_block
    - type: emit_netconf_block
    - type: emit_python_plan_block

yang_mapping_rules:
  container:
    ui_pattern: parent_statement_with_child_slot
    generation_rule: emit_object_node
  list:
    ui_pattern: repeatable_entity_block
    generation_rule: emit_array_or_keyed_entries
  leaf:
    ui_pattern: inline_field_or_assignment_block
    generation_rule: emit_scalar_value_when_set
  leaf_list:
    ui_pattern: repeated_value_entries
    generation_rule: emit_array_value
  enumeration:
    ui_pattern: dropdown
    generation_rule: emit_selected_enum
  boolean:
    ui_pattern: checkbox_or_true_false_dropdown
    generation_rule: emit_boolean
  identityref:
    ui_pattern: searchable_dropdown
    generation_rule: emit_identity_value
  choice_case:
    ui_pattern: mutually_exclusive_branch_selector
    generation_rule: emit_only_active_case
  optionality:
    rule: omit_unset_optional_values_from_output
    explanation: >
      If description or another non-mandatory leaf is not provided,
      it should not be emitted unless explicitly set to empty and the target
      model permits that.
  defaults:
    rule: support_configurable_default_strategy
    strategies:
      - omit_defaults
      - emit_explicit_defaults
      - emit_target_specific_defaults
  constraints:
    when:
      rule: hide_or_disable_inapplicable_blocks_when_possible
    must:
      rule: validate_on_generate_and_surface_error_message
    leafref:
      rule: validate_reference_targets_exist_in_program_scope_or_runtime_scope

program_semantics:
  execution_model:
    mode: compile_visual_program_to_intermediate_representation
    stages:
      - parse_workspace
      - normalize_blocks
      - resolve_variables
      - evaluate_logic
      - unroll_loops
      - assemble_config_tree
      - validate_against_yang
      - render_outputs

  loop_semantics:
    for_each_block:
      input_types:
        - list_literal
        - variable_reference
        - generated_sequence
      output_behavior: >
        Repeats child config blocks once per item, binding the current item
        into loop scope.
    for_range_block:
      fields:
        - start
        - end
        - step
      output_behavior: >
        Repeats child blocks for each integer in range and exposes index variable.

  conditional_semantics:
    if_block:
      behavior: execute_child_blocks_when_condition_true
    if_else_block:
      behavior: execute_true_branch_or_false_branch
    supported_conditions:
      - variable_exists
      - variable_equals
      - variable_not_equals
      - boolean_true_false
      - numeric_compare
      - string_compare
      - membership_test
      - device_capability_test
      - feature_flag_test

variable_model:
  scopes:
    - global
    - program
    - loop
    - block_local
    - runtime_input
  variable_types:
    - string
    - integer
    - boolean
    - list
    - object
    - ip_address
    - cidr
    - vlan_id
    - interface_name
    - enum
    - device_reference
  runtime_inputs:
    description: >
      Variables that are not hard-coded in the visual program and must be
      supplied by the generator/executor at run time.
    examples:
      - hostname
      - site_code
      - uplink_interface_names
      - vlan_definitions
      - interface_definitions
      - environment
      - target_device

intermediate_representation:
  name: IR
  purpose: >
    Canonical compiled form between Blockly workspace and final config/output.
  properties:
    - deterministic
    - versioned
    - target_agnostic
    - traceable_to_block_ids
    - traceable_to_yang_paths
  top_level_fields:
    - ir_version
    - program_id
    - metadata
    - variable_bindings
    - compiled_config_tree
    - validation_state
    - output_targets
    - trace_map

compiled_config_tree_rules:
  style: nested_object_tree
  array_handling: preserve_yang_list_structure
  omission_rules:
    - omit_unset_optional_leaves
    - omit_empty_containers_unless_required
  examples:
    interface_without_description:
      interfaces:
        interface:
          - name: GigabitEthernet0/1
            config:
              name: GigabitEthernet0/1
              enabled: true
    interface_with_description:
      interfaces:
        interface:
          - name: GigabitEthernet0/2
            config:
              name: GigabitEthernet0/2
              description: User Access Port
              enabled: true

agent_instructions:
  primary_goal: >
    Generate a Flask-based application with a Blockly frontend capable of
    building YANG-derived configuration programs and compiling them into
    validated configuration output.
  non_goals:
    - do_not_start_with_full_yang_language_coverage
    - do_not_generate_vendor_cli_as_primary_internal_representation
    - do_not_expose_raw_yang_complexity_directly_to_non_programmer_users
    - do_not_expose_model_upload_to_end_users_in_phases_0_to_6
  implementation_order:
    - build_schema_ingestion
    - build_block_catalog
    - build_workspace_serialization
    - build_ir_compiler
    - build_validation_engine
    - build_output_renderers
  code_generation_rules:
    - generate_clean_modular_python
    - keep_yang_parsing_isolated_from_flask_routes
    - keep_block_definitions_generated_from_schema_metadata
    - keep_ir_compiler_pure_and_unit_testable
    - attach_block_id_to_every_generated_ir_node
    - support_workspace_save_load
    - support_template_export_import

api_contracts:
  - route: GET /api/toolbox
    purpose: return_blockly_toolbox_json
  - route: GET /api/block-definitions
    purpose: return_generated_block_definitions
  - route: POST /api/workspace/validate
    purpose: validate_workspace_structure_and_references
  - route: POST /api/workspace/compile
    purpose: compile_workspace_to_ir
  - route: POST /api/config/validate
    purpose: validate_compiled_ir_against_yang
  - route: POST /api/config/render
    purpose: render_ir_to_selected_output_format
  - route: POST /api/runtime/execute
    purpose: bind_runtime_variables_and_generate_final_payloads
  - route: GET /api/modules/catalog
    purpose: list_loaded_curated_modules_and_dependencies
  - route: POST /api/modules/reload
    purpose: developer_only_refresh_of_on_disk_module_catalog
    enabled_in_mvp: false

validation_model:
  validation_layers:
    - workspace_validation
    - semantic_program_validation
    - yang_schema_validation
    - target_profile_validation
  workspace_validation:
    checks:
      - missing_root_block
      - invalid_block_connection
      - unresolved_variable_reference
      - empty_required_field
  semantic_program_validation:
    checks:
      - invalid_loop_source
      - invalid_condition_operands
      - duplicate_keys_for_yang_list
      - unresolved_leafref
      - conflicting_choice_case_usage
  yang_schema_validation:
    checks:
      - type_validation
      - mandatory_nodes
      - when_constraints
      - must_constraints
      - enum_validation
      - identityref_validation
  target_profile_validation:
    checks:
      - platform_feature_support
      - vendor_model_compatibility
      - execution_environment_constraints

generator_model:
  purpose: >
    Bind runtime variables into the compiled program and produce one or more
    final device-ready configuration payloads.
  inputs:
    - compiled_ir
    - runtime_variables
    - target_profile
  outputs:
    - final_yang_json
    - optional_netconf_xml
    - optional_restconf_payload
    - optional_python_execution_plan
    - validation_report
  runtime_binding_rules:
    - all_required_runtime_variables_must_be_provided
    - typed_variables_must_be_coerced_or_rejected
    - loop_inputs_must_be_iterable
    - generated_payloads_must_be_traceable_to_ir_and_blocks

ui_behavior_rules:
  usability:
    - show_network_friendly_labels
    - hide_raw_schema_noise_where_possible
    - allow_inline_optional_fields
    - allow_bulk_generation_patterns
    - surface_validation_near_block
  examples_of_network_friendly_blocks:
    - Create Interface
    - Set Description
    - Set Enabled
    - Add VLAN
    - Assign VLAN To Interface
    - For Each Interface
    - If Description Exists
  advanced_features_later:
    - searchable_schema_palette
    - block templates
    - property forms
    - bulk edit table view
    - diff preview
    - intent vs rendered config comparison

example_program_patterns:
  create_multiple_interfaces:
    description: >
      Iterate through a runtime list of interface objects. For each interface,
      create an interface config block. Only emit description when provided.
    runtime_input_example:
      interface_definitions:
        - name: GigabitEthernet0/1
          enabled: true
          description: Uplink
        - name: GigabitEthernet0/2
          enabled: true
        - name: GigabitEthernet0/3
          enabled: false
          description: Printer
  create_multiple_vlans:
    description: >
      Iterate through VLAN objects and emit VLAN list entries with optional names.
    runtime_input_example:
      vlan_definitions:
        - vlan_id: 10
          name: Users
        - vlan_id: 20
        - vlan_id: 30
          name: Voice
  conditional_logic:
    description: >
      If an interface object contains a description, add the description leaf.
      Else omit the leaf entirely.
  mixed_program:
    description: >
      Build interfaces, VLANs, and attachment logic in one visual program using
      loops and conditional blocks.

mvp_scope:
  include:
    - developer_curated_model_loading
    - dependency_resolution
    - toolbox_generation
    - custom_blocks_for_container_list_leaf
    - variables
    - for_each
    - if_else
    - compile_to_ir
    - validate_against_yang
    - render_yang_json
  exclude_initially:
    - end_user_model_upload
    - rpc_support
    - notifications
    - advanced_mutators_everywhere
    - multi_user_collaboration
    - vendor_cli_rendering
    - full_expression_language
    - arbitrary_python_execution

success_criteria:
  - user_can_build_a_program_without_writing_code
  - user_can_define_multiple_interfaces_and_vlans
  - optional_fields_are_omitted_cleanly
  - loops_generate_repeated_valid_config
  - if_else_logic_changes_output_correctly
  - generated_config_validates_against_target_yang_model
  - workspace_can_be_saved_loaded_and_recompiled_deterministically

implementation_phases:
  phase_0:
    name: constraints_and_source_of_truth
    status: complete
    findings:
      - the Blockly YANG builder is currently greenfield inside YAAR; no implemented YANG or Blockly subsystem has been identified in the Flask app yet
      - this builder is now the intended de-facto long-term configuration generation direction
      - YANG model curation is developer-managed in phases 0 to 6; end users do not upload modules
      - the upstream model source is YangModels/yang, but YAAR works from a curated local subset rather than the full upstream tree at runtime
    decisions:
      - create and use yaar/yang_models as the local curated model folder
      - keep supported module revisions pinned per vendor and feature set
      - keep module import and refresh workflows out of the public UI in phases 0 to 6

  phase_1:
    name: local_model_library_and_catalog
    status: planned
    findings:
      - the first implementation step is on-disk curation of YANG files plus their import and include dependency closure
      - schema catalog generation must work from local files only
      - pyang validation is required before a curated model set is treated as supported
    deliverables:
      - curated module folder structure under yaar/yang_models
      - supported-model manifest with module name, revision, source path, and dependency references
      - loader that indexes the local folder and builds a dependency graph

  phase_2:
    name: schema_ingestion_and_normalization
    status: planned
    findings:
      - start with a config-oriented subset of YANG rather than full language coverage
      - normalize containers, lists, list entries, leafs, leaf-lists, choices, cases, uses and groupings, enums, booleans, identityrefs, and leafrefs first
      - defer rpc, notification, and action support until after the initial builder is stable
    deliverables:
      - normalized schema catalog
      - dependency-aware module parser
      - filtered config tree focused on config true nodes

  phase_3:
    name: block_catalog_and_workspace_contract
    status: planned
    findings:
      - block definitions should be generated from normalized schema metadata rather than handwritten per model
      - toolbox labels must stay task-focused and hide raw schema complexity where possible
      - workspace serialization needs stable block ids and a versioned schema contract from the start
    deliverables:
      - generated toolbox json
      - generated block definitions
      - stable save and load workspace contract

  phase_4:
    name: ir_compiler_and_validation_layers
    status: planned
    findings:
      - the compiler should remain pure and unit-testable outside Flask routes
      - validation must be layered across workspace, semantic program, YANG schema, and target profile checks
      - traceability from Blockly block ids to YANG paths is a hard requirement
    deliverables:
      - workspace to IR compiler
      - validation report format
      - trace map from blocks to compiled config tree nodes

  phase_5:
    name: rendering_and_runtime_binding
    status: planned
    findings:
      - the primary initial output is YANG JSON
      - NETCONF XML and RESTCONF payloads should render from the same IR rather than separate ad hoc generators
      - runtime variable binding happens after compile and before final output generation
    deliverables:
      - YANG JSON renderer
      - runtime variable binder
      - dry-run preview output with validation feedback

  phase_6:
    name: flask_mvp_integration
    status: planned
    findings:
      - the first user-facing release should add a new Blockly-based configuration generation surface inside YAAR rather than replace the existing configuration template workflow in one step
      - public module upload remains disabled in this phase
      - initial access can be admin or developer gated while the curated model set stays small
    deliverables:
      - Blockly workspace page and supporting APIs
      - curated module catalog view
      - workspace save, load, export, and generated artifact persistence flow
    exit_criteria:
      - user_can_build_valid_interface_and_vlan_programs_without_writing_code
      - generated_output_is_deterministic_and_traceable
      - curated_models_load_without_user_upload_workflows
