"""Token Budget Governor.

Enforces per-request and global token ceilings before evidence reaches the answer stage.
"""

from instruction_dataset_builder.components.token_budget_governor.adapter import ROLE, build
from instruction_dataset_builder.components.token_budget_governor.config import CONFIG, TokenBudgetGovernorConfig
from instruction_dataset_builder.components.token_budget_governor.errors import TokenBudgetGovernorError
from instruction_dataset_builder.components.token_budget_governor.service import TokenBudgetGovernorService

__all__ = ["CONFIG", "ROLE", "build", "TokenBudgetGovernorConfig", "TokenBudgetGovernorError", "TokenBudgetGovernorService"]
