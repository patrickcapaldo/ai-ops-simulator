# tests/test_tutorials.py
import pytest
from unittest.mock import patch, call
from src.tutorial_manager import TutorialManager
from src.commands.base_command import CommandExecutor
from src.commands import get_command_handlers

def assert_printed(mock_print, text, is_title=False):
    """Helper to check if a string or a table with a title was printed."""
    for c in mock_print.call_args_list:
        if not c.args:
            continue
        arg = c.args[0]
        if is_title:
            if hasattr(arg, 'title') and arg.title == text:
                return  # Success
        else:
            if isinstance(arg, str) and text in arg:
                return  # Success
    
    all_calls = "\n".join([str(c.args[0]) for c in mock_print.call_args_list if c.args])
    assert False, f"Expected to find '{text}' in the console output.\nActual calls:\n{all_calls}"

@patch('src.commands.base_command.console')
@patch('src.commands.tutorial_commands.console')
@patch('src.commands.terraform_commands.console')
@patch('src.commands.pytorch_commands.console')
def test_tf_1_1_workflow(mock_pytorch_console, mock_tf_console, mock_tutorial_console, mock_base_console):
    """
    Tests the full, corrected workflow of the `tf_1_1` tutorial,
    including state and output verification at each step.
    """
    # Arrange: Create a single mock for all console outputs
    mock_print = mock_pytorch_console.print
    mock_tf_console.print = mock_print
    mock_tutorial_console.print = mock_print
    mock_base_console.print = mock_print

    manager = TutorialManager()
    executor = CommandExecutor(manager)
    executor.set_command_handlers(get_command_handlers(manager, executor))

    # Start the tutorial
    executor.execute("tutorial start tf_1_1")
    assert manager.active_tutorial is not None
    assert manager.active_tutorial_id == "tf_1_1"

    # --- Step 1: terraform init ---
    step1 = manager.active_tutorial['steps'][manager.tutorial_step]
    assert step1['expected_command'] == 'terraform init'
    executor.execute(step1['expected_command'])
    manager.advance_tutorial()
    
    # Verify output and state
    assert_printed(mock_print, "Terraform has been initialized.")
    
    # --- Step 2: terraform plan ---
    step2 = manager.active_tutorial['steps'][manager.tutorial_step]
    assert step2['expected_command'] == 'terraform plan'
    executor.execute(step2['expected_command'])
    manager.advance_tutorial()

    # Verify output and state
    assert_printed(mock_print, "Terraform will create 1 new nodes.")
    assert len(manager.cluster) == 0, "Plan should not create nodes."

    # --- Step 3: terraform apply ---
    step3 = manager.active_tutorial['steps'][manager.tutorial_step]
    assert step3['expected_command'] == 'terraform apply'
    executor.execute(step3['expected_command'])
    manager.advance_tutorial()

    # Verify output and state
    assert_printed(mock_print, "1 nodes have been provisioned.")
    assert len(manager.cluster) == 1, "Apply should create one node."
    assert 'node-0' in manager.cluster

    # --- Step 4: status ---
    step4 = manager.active_tutorial['steps'][manager.tutorial_step]
    assert step4['expected_command'] == 'status'
    executor.execute(step4['expected_command'])
    manager.advance_tutorial()

    # Verify output (check that the table title is there)
    assert_printed(mock_print, "Cluster Status", is_title=True)

    # --- Step 5: MCQ ---
    step5 = manager.active_tutorial['steps'][manager.tutorial_step]
    assert step5['type'] == 'mcq'
    assert step5['correct_answer'] == 'b'
    
    # Simulate correct answer
    if step5.get("final_step"):
        manager.end_tutorial()
    else:
        manager.advance_tutorial()

    # --- Final Assertion ---
    assert manager.active_tutorial is None, "Tutorial should have ended."
