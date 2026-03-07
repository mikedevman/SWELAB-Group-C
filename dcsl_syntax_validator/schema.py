from dataclasses import dataclass, field, asdict 
from typing import List, Dict, Any, Optional
import json

@dataclass
class IR_Field: # DCSL domain field
    name: str
    java_type: str
    dcsl_type: str # e.g., "Attribute" or "Association"
    params : Dict[str, Any] = field(default_factory=dict)

@dataclass
class IR_Class: # DCSL domain class
    name: str
    fields: List[IR_Field] = field(default_factory=list)

@dataclass
class IR_Project: # root of IR
    name: str 
    dcsl: Dict[str, List[IR_Class]] = field(default_factory=lambda: {"classes": []})
    source_map: Dict[str, str] = field(default_factory=dict)

    def add_class(self, ir_class: IR_Class):
        self.dcsl["classes"].append(ir_class)

    def add_source_mapping(self, element_id: str, location: str): # maps an element (e,g, 'Student.id') to file:line:col
        self.source_map[element_id] = location

    def to_json(self) -> str: # serialize the IR to a formatted JSON string
        return json.dumps(asdict(self), indent=2) 
