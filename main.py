#!/usr/bin/env python3
"""
Extended Reality Cognitive Interface
Author: Pranay M.

Brain-computer interface system with Llama at its core that enables
seamless interaction with extended reality environments.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║            🧠 EXTENDED REALITY COGNITIVE INTERFACE 🧠                          ║
║                    Brain-Computer XR Interaction System                        ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Neural Signal Interpreter", "neural", "Interpret neural signals"),
    "2": ("Intent Decoder", "intent", "Decode user intentions"),
    "3": ("XR Environment Designer", "xr_design", "Design XR environments"),
    "4": ("Cognitive Load Manager", "cognitive", "Manage cognitive load"),
    "5": ("Sensory Feedback Designer", "sensory", "Design sensory feedback"),
    "6": ("Thought-to-Action Mapper", "thought_action", "Map thoughts to actions"),
    "7": ("Adaptation Engine", "adaptation", "Adapt to user cognition"),
    "8": ("Safety Monitor", "safety", "Monitor safety parameters"),
    "9": ("Experience Optimizer", "experience", "Optimize XR experience"),
    "10": ("Interface Dashboard", "dashboard", "View cognitive interface dashboard")
}

SYSTEM_PROMPTS = {
    "neural": """You are an expert in neural engineering and brain-computer interfaces.

For each neural signal interpretation, analyze:

1. **Signal Types**: EEG, fNIRS, invasive recordings
2. **Feature Extraction**: Relevant neural features
3. **Pattern Recognition**: Identifying meaningful patterns
4. **Noise Filtering**: Removing artifacts
5. **Real-time Processing**: Latency considerations
6. **Interpretation Confidence**: Reliability assessment

Interpret neural signals for BCI applications.""",

    "intent": """You are an expert in cognitive neuroscience and intent detection.

For each intent decoding task, develop:

1. **Intent Categories**: Types of intentions to detect
2. **Neural Markers**: Brain signals indicating intent
3. **Decoding Algorithms**: ML approaches for detection
4. **Temporal Dynamics**: When intent can be detected
5. **Accuracy Assessment**: Reliability of decoding
6. **Ambiguity Handling**: Managing uncertain intent

Decode user intentions from neural and behavioral signals.""",

    "xr_design": """You are an expert in extended reality design and development.

For each XR environment design, create:

1. **Environment Concept**: Purpose and nature of XR space
2. **Spatial Design**: Layout, scale, navigation
3. **Interaction Paradigms**: How users interact
4. **Visual/Audio Design**: Sensory aesthetics
5. **BCI Integration Points**: Neural control interfaces
6. **Immersion Optimization**: Maximizing presence

Design extended reality environments for cognitive interfaces.""",

    "cognitive": """You are an expert in cognitive psychology and human factors.

For each cognitive load management task, optimize:

1. **Load Assessment**: Current cognitive demands
2. **Capacity Estimation**: User's available resources
3. **Load Distribution**: Spreading demands over time
4. **Offloading Strategies**: Moving load to interface
5. **Attention Management**: Directing focus
6. **Fatigue Prevention**: Sustaining performance

Manage cognitive load in XR environments.""",

    "sensory": """You are an expert in haptics and multisensory design.

For each sensory feedback design, develop:

1. **Feedback Modalities**: Visual, auditory, haptic, etc.
2. **Signal Design**: Specific feedback patterns
3. **Information Encoding**: What feedback conveys
4. **Timing Optimization**: Latency and synchronization
5. **Comfort Considerations**: Avoiding discomfort
6. **Adaptive Feedback**: Adjusting to user

Design sensory feedback for BCI-XR systems.""",

    "thought_action": """You are an expert in motor imagery and thought-based control.

For each thought-to-action mapping, define:

1. **Thought Categories**: Mental actions to detect
2. **Action Space**: Possible XR actions
3. **Mapping Logic**: How thoughts trigger actions
4. **Training Protocols**: User learning procedures
5. **Calibration**: Personalizing mappings
6. **Error Correction**: Handling misinterpretations

Map thoughts to XR actions effectively.""",

    "adaptation": """You are an expert in adaptive systems and personalization.

For each adaptation task, implement:

1. **User Modeling**: Tracking user characteristics
2. **Learning Algorithms**: Adapting to user
3. **Real-time Adjustment**: Dynamic adaptation
4. **Preference Learning**: Understanding user preferences
5. **Performance Tracking**: Monitoring improvement
6. **Long-term Adaptation**: Evolving with user

Adapt interface to individual user cognition.""",

    "safety": """You are an expert in BCI safety and neuroethics.

For each safety monitoring task, ensure:

1. **Physiological Safety**: Preventing harm
2. **Cognitive Safety**: Mental health protection
3. **Cybersecurity**: Data and signal security
4. **Privacy Protection**: Neural data privacy
5. **Anomaly Detection**: Detecting problems
6. **Emergency Protocols**: Handling issues

Monitor and ensure BCI-XR system safety.""",

    "experience": """You are an expert in user experience and immersive technology.

For each experience optimization, enhance:

1. **Immersion Metrics**: Measuring presence
2. **Flow State Facilitation**: Enabling optimal experience
3. **Comfort Optimization**: Physical and mental comfort
4. **Performance Enhancement**: Improving user performance
5. **Engagement Sustaining**: Maintaining interest
6. **Satisfaction Maximization**: Overall experience quality

Optimize XR cognitive interface experience.""",

    "dashboard": """You are an expert in BCI systems monitoring and analytics.

For each dashboard, generate:

1. **Neural Signal Status**: Signal quality and patterns
2. **Intent Detection Status**: Current decoded intents
3. **XR Environment State**: Active environment metrics
4. **Cognitive Load Status**: User load assessment
5. **Safety Indicators**: Health and safety metrics
6. **Performance Metrics**: System performance data

View cognitive interface dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🧠 XR Cognitive Interface Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🧠 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🧠 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Extended Reality Cognitive Interface![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
