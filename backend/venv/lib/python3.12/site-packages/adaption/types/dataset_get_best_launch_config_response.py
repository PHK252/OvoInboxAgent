# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DatasetGetBestLaunchConfigResponse", "BestJobConfig"]


class BestJobConfig(BaseModel):
    """
    Launch-parity snapshot for the experiment best job (terminal experiment with `best_finetune_job_id`) or, when no experiment exists, the newest succeeded standalone job (`training_experiment_id` null). Null while an experiment is non-terminal, when no best job was chosen yet, or when no qualifying job exists.
    """

    finetune_job_id: str
    """Fine-tune job whose config is shown (experiment best or standalone)."""

    training_experiment_id: Optional[str] = None
    """
    Training experiment when this snapshot is the AutoScientist best job; null for a
    standalone job.
    """

    original_model_name: Optional[str] = None
    """Base model id the job was launched with."""

    trained_model_name: Optional[str] = None
    """Output label / suffix for the trained model.

    Taken from the value recorded at launch when present; otherwise derived from the
    current dataset name, in which case it can differ from the label the job was
    submitted with if the dataset was renamed. Null only when no label was recorded
    and the dataset is unavailable.
    """

    training_method: Optional[Literal["sft", "dpo"]] = None

    training_type: Optional[Literal["lora", "full"]] = None

    data_format: Optional[Literal["chat", "instruction", "preference"]] = None

    hyperparams: Optional[Dict[str, object]] = None
    """Hyperparameters the job was launched with."""


class DatasetGetBestLaunchConfigResponse(BaseModel):
    best_job_config: Optional[BestJobConfig] = None
    """
    Launch-parity snapshot for the experiment best job (terminal experiment with
    `best_finetune_job_id`) or, when no experiment exists, the newest succeeded
    standalone job (`training_experiment_id` null). Null while an experiment is
    non-terminal, when no best job was chosen yet, or when no qualifying job exists.
    """
