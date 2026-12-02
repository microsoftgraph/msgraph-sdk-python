from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ..deleted_item_container import DeletedItemContainer
    from ..entity import Entity
    from .custom_task_extension import CustomTaskExtension
    from .insights import Insights
    from .lifecycle_management_settings import LifecycleManagementSettings
    from .lifecycle_policy import LifecyclePolicy
    from .lifecycle_policy_priority_configuration import LifecyclePolicyPriorityConfiguration
    from .task_definition import TaskDefinition
    from .workflow import Workflow
    from .workflow_template import WorkflowTemplate

from ..entity import Entity

@dataclass
class LifecycleWorkflowsContainer(Entity, Parsable):
    # The customTaskExtension instance.
    custom_task_extensions: Optional[list[CustomTaskExtension]] = None
    # Deleted workflows and lifecycle policies in your lifecycle workflows instance.
    deleted_items: Optional[DeletedItemContainer] = None
    # The insight container holding workflow insight summaries for a tenant.
    insights: Optional[Insights] = None
    # The lifecycle policies for guest users and agent identities.
    lifecycle_policies: Optional[list[LifecyclePolicy]] = None
    # The ordered lifecycle policy identifiers for each subject type.
    lifecycle_policy_priority_configurations: Optional[list[LifecyclePolicyPriorityConfiguration]] = None
    # The OdataType property
    odata_type: Optional[str] = None
    # The settings property
    settings: Optional[LifecycleManagementSettings] = None
    # The definition of tasks within the lifecycle workflows instance.
    task_definitions: Optional[list[TaskDefinition]] = None
    # The workflow templates in the lifecycle workflow instance.
    workflow_templates: Optional[list[WorkflowTemplate]] = None
    # The workflows in the lifecycle workflows instance.
    workflows: Optional[list[Workflow]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LifecycleWorkflowsContainer:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LifecycleWorkflowsContainer
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LifecycleWorkflowsContainer()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ..deleted_item_container import DeletedItemContainer
        from ..entity import Entity
        from .custom_task_extension import CustomTaskExtension
        from .insights import Insights
        from .lifecycle_management_settings import LifecycleManagementSettings
        from .lifecycle_policy import LifecyclePolicy
        from .lifecycle_policy_priority_configuration import LifecyclePolicyPriorityConfiguration
        from .task_definition import TaskDefinition
        from .workflow import Workflow
        from .workflow_template import WorkflowTemplate

        from ..deleted_item_container import DeletedItemContainer
        from ..entity import Entity
        from .custom_task_extension import CustomTaskExtension
        from .insights import Insights
        from .lifecycle_management_settings import LifecycleManagementSettings
        from .lifecycle_policy import LifecyclePolicy
        from .lifecycle_policy_priority_configuration import LifecyclePolicyPriorityConfiguration
        from .task_definition import TaskDefinition
        from .workflow import Workflow
        from .workflow_template import WorkflowTemplate

        fields: dict[str, Callable[[Any], None]] = {
            "customTaskExtensions": lambda n : setattr(self, 'custom_task_extensions', n.get_collection_of_object_values(CustomTaskExtension)),
            "deletedItems": lambda n : setattr(self, 'deleted_items', n.get_object_value(DeletedItemContainer)),
            "insights": lambda n : setattr(self, 'insights', n.get_object_value(Insights)),
            "lifecyclePolicies": lambda n : setattr(self, 'lifecycle_policies', n.get_collection_of_object_values(LifecyclePolicy)),
            "lifecyclePolicyPriorityConfigurations": lambda n : setattr(self, 'lifecycle_policy_priority_configurations', n.get_collection_of_object_values(LifecyclePolicyPriorityConfiguration)),
            "settings": lambda n : setattr(self, 'settings', n.get_object_value(LifecycleManagementSettings)),
            "taskDefinitions": lambda n : setattr(self, 'task_definitions', n.get_collection_of_object_values(TaskDefinition)),
            "workflowTemplates": lambda n : setattr(self, 'workflow_templates', n.get_collection_of_object_values(WorkflowTemplate)),
            "workflows": lambda n : setattr(self, 'workflows', n.get_collection_of_object_values(Workflow)),
        }
        super_fields = super().get_field_deserializers()
        fields.update(super_fields)
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        super().serialize(writer)
        writer.write_collection_of_object_values("customTaskExtensions", self.custom_task_extensions)
        writer.write_object_value("deletedItems", self.deleted_items)
        writer.write_object_value("insights", self.insights)
        writer.write_collection_of_object_values("lifecyclePolicies", self.lifecycle_policies)
        writer.write_collection_of_object_values("lifecyclePolicyPriorityConfigurations", self.lifecycle_policy_priority_configurations)
        writer.write_object_value("settings", self.settings)
        writer.write_collection_of_object_values("taskDefinitions", self.task_definitions)
        writer.write_collection_of_object_values("workflowTemplates", self.workflow_templates)
        writer.write_collection_of_object_values("workflows", self.workflows)
    

