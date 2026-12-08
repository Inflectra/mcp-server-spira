"""Test Step sub-artifact config — extracted from RemoteTestStep OpenAPI schema."""

from mcp_server_spira.models import SubArtifactConfig


def _name_linked_steps(steps: list[dict]) -> list[dict]:
    """Rename linked test steps from Spira's bare "Call" to "Call [TC:<id>]".

    Spira gives every linked step the description "Call", so the client cannot
    tell which test case a step calls. Runs on raw data (before field projection),
    so it works even when LinkedTestCaseId is not a requested field.

    Spec:
        - Steps with a truthy LinkedTestCaseId get Description "Call [TC:<id>]"
        - Other steps are returned unchanged
        - Returns a new list of new dicts for renamed steps; input is not mutated
          (embedded data comes from the parent GET response and is reused)
    """
    return [
        {**s, "Description": f"Call [TC:{s['LinkedTestCaseId']}]"}
        if s.get("LinkedTestCaseId")
        else s
        for s in steps
    ]


TEST_STEP_CONFIG = SubArtifactConfig(
    sub_artifact_type="test_steps",
    endpoint_template="projects/{product_id}/test-cases/{artifact_id}/test-steps",
    parent_id_field="TestCaseId",
    openapi_schema="RemoteTestStep",
    embedded_field="TestSteps",
    create_endpoint="projects/{product_id}/test-cases/{parent_id}/test-steps",
    id_field="TestStepId",
    id_prefix="TS",
    required_fields=["Description"],
    writable_fields=[
        "CustomProperties",
        "Description",
        "ExpectedResult",
        "Position",
        "SampleData",
        "Tags",
    ],
    single_endpoint=("projects/{product_id}/test-cases/{parent_id}/test-steps/{artifact_id}"),
    update_endpoint=("projects/{product_id}/test-cases/{parent_id}/test-steps"),
    summary_fields=[
        "TestStepId",
        "Position",
        "Description",
        "ExpectedResult",
        "SampleData",
    ],
    all_fields=[
        "Description",
        "ExecutionStatusId",
        "ExpectedResult",
        "LastUpdateDate",
        "LinkedTestCaseId",
        "Position",
        "Precondition",
        "ProjectId",
        "SampleData",
        "Tags",
        "TestCaseId",
        "TestStepId",
    ],
    post_filter=_name_linked_steps,
    excluded_fields=[
        "ArtifactTypeId",
        "ConcurrencyDate",
        "CustomProperties",
        "Guid",
        "IsAttachments",
        "ProjectGuid",
        "TestCaseGuid",
    ],
)
