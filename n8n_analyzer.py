#!/usr/bin/env python3
"""
n8n Workflow Analyzer and Catalog Generator

Usage:
    python n8n_analyzer.py                    # Generate syntax manual (legacy)
    python n8n_analyzer.py --catalog          # Generate full catalog and stats
    python n8n_analyzer.py --catalog --verbose # With detailed logging

Outputs:
    - n8n_syntax_manual.txt     (node frequency and patterns)
    - docs/WORKFLOW_CATALOG.md  (workflow catalog with HTML table)
    - docs/stats.json           (statistics in JSON format)
    - img/workflow_distribution.svg (bar chart visualization)
"""

import os
import sys
import json
import argparse
import logging
from collections import defaultdict
from typing import Dict, List, Any, Tuple, Optional
from datetime import datetime

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Known trigger node types for classification
TRIGGER_NODES = {
    'n8n-nodes-base.webhook': 'Webhook',
    'n8n-nodes-base.manualTrigger': 'Manual',
    'n8n-nodes-base.scheduleTrigger': 'Schedule',
    'n8n-nodes-base.cron': 'Cron',
    'n8n-nodes-base.interval': 'Interval',
    'n8n-nodes-base.formTrigger': 'Form',
    'n8n-nodes-base.telegramTrigger': 'Telegram',
    'n8n-nodes-base.gmailTrigger': 'Gmail',
    'n8n-nodes-base.googleDriveTrigger': 'Google Drive',
    'n8n-nodes-base.googleSheetsTrigger': 'Google Sheets',
    'n8n-nodes-base.airtableTrigger': 'Airtable',
    'n8n-nodes-base.notionTrigger': 'Notion',
    'n8n-nodes-base.slackTrigger': 'Slack',
    'n8n-nodes-base.microsoftOutlookTrigger': 'Outlook',
    'n8n-nodes-base.typeformTrigger': 'Typeform',
    'n8n-nodes-base.whatsAppTrigger': 'WhatsApp',
    'n8n-nodes-base.rssFeedReadTrigger': 'RSS',
    'n8n-nodes-base.localFileTrigger': 'Local File',
    'n8n-nodes-base.errorTrigger': 'Error',
    'n8n-nodes-base.executeWorkflowTrigger': 'Sub-workflow',
    'n8n-nodes-base.twilioTrigger': 'Twilio',
    'n8n-nodes-base.pipedriveTrigger': 'Pipedrive',
    'n8n-nodes-base.linearTrigger': 'Linear',
    'n8n-nodes-base.stravaTrigger': 'Strava',
    'n8n-nodes-base.lemlistTrigger': 'Lemlist',
    '@n8n/n8n-nodes-langchain.chatTrigger': 'Chat',
    '@n8n/n8n-nodes-langchain.manualChatTrigger': 'Manual Chat',
}

# Integration categories for cleaner display
INTEGRATION_CATEGORIES = {
    'openai': 'OpenAI',
    'langchain': 'LangChain',
    'anthropic': 'Claude',
    'gemini': 'Gemini',
    'ollama': 'Ollama',
    'mistral': 'Mistral',
    'telegram': 'Telegram',
    'slack': 'Slack',
    'discord': 'Discord',
    'gmail': 'Gmail',
    'googleSheets': 'Google Sheets',
    'googleDrive': 'Google Drive',
    'googleDocs': 'Google Docs',
    'googleCalendar': 'Google Calendar',
    'airtable': 'Airtable',
    'notion': 'Notion',
    'postgres': 'PostgreSQL',
    'supabase': 'Supabase',
    'redis': 'Redis',
    'mongodb': 'MongoDB',
    'mysql': 'MySQL',
    'whatsApp': 'WhatsApp',
    'wordpress': 'WordPress',
    'hubspot': 'HubSpot',
    'pipedrive': 'Pipedrive',
    'jira': 'Jira',
    'linear': 'Linear',
    'twitter': 'Twitter',
    'linkedin': 'LinkedIn',
    'qdrant': 'Qdrant',
    'pinecone': 'Pinecone',
    'httpRequest': 'HTTP',
    'webhook': 'Webhook',
    'code': 'Code',
    'elevenlabs': 'ElevenLabs',
}


class WorkflowInfo:
    """Container for extracted workflow information."""

    def __init__(self, file_path: str, category: str):
        self.file_path = file_path
        self.file_name = os.path.basename(file_path)
        self.category = category
        self.name = self._clean_name(self.file_name)
        self.triggers: List[str] = []
        self.integrations: List[str] = []
        self.node_types: List[str] = []
        self.node_count = 0
        self.notes = ""
        self.parse_error: Optional[str] = None

    def _clean_name(self, filename: str) -> str:
        """Clean workflow name from filename."""
        name = filename.replace('.json', '')
        # Remove common emoji prefixes (they appear as special chars)
        for char in ['_', '-']:
            if name.startswith(char):
                name = name[1:]
        return name.strip()

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            'name': self.name,
            'category': self.category,
            'file': self.file_name,
            'triggers': self.triggers,
            'integrations': self.integrations,
            'node_count': self.node_count,
            'notes': self.notes,
        }


class N8nWorkflowAnalyzer:
    """Analyzer for n8n workflow files."""

    def __init__(self, root_dir: str):
        self.root_dir = root_dir
        self.node_types = defaultdict(int)
        self.node_connections = defaultdict(list)
        self.node_parameters = defaultdict(list)
        self.workflow_patterns = []
        self.error_files = []

        # Catalog data
        self.workflows: List[WorkflowInfo] = []
        self.category_counts: Dict[str, int] = defaultdict(int)
        self.trigger_counts: Dict[str, int] = defaultdict(int)
        self.integration_counts: Dict[str, int] = defaultdict(int)

    def find_workflow_files(self, extension: str = '.json') -> List[Tuple[str, str]]:
        """
        Find all workflow files with given extension.
        Returns list of (file_path, category) tuples.
        """
        workflow_files = []

        for root, dirs, files in os.walk(self.root_dir):
            # Skip hidden directories and special folders
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['img', 'docs', 'tools', '__pycache__']]

            # Determine category from folder name
            rel_path = os.path.relpath(root, self.root_dir)
            if rel_path == '.':
                continue  # Skip root directory files

            category = rel_path.split(os.sep)[0]

            for file in sorted(files):  # Sort for deterministic order
                if file.endswith(extension):
                    file_path = os.path.join(root, file)
                    workflow_files.append((file_path, category))

        # Sort by category then filename for deterministic output
        workflow_files.sort(key=lambda x: (x[1], os.path.basename(x[0]).lower()))
        return workflow_files

    def parse_workflow(self, file_path: str) -> Dict[str, Any]:
        """Parse a single workflow file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                try:
                    return json.loads(content)
                except json.JSONDecodeError:
                    # Try to extract JSON from mixed content
                    start_idx = content.find('{')
                    end_idx = content.rfind('}')
                    if start_idx != -1 and end_idx != -1:
                        try:
                            return json.loads(content[start_idx:end_idx+1])
                        except json.JSONDecodeError:
                            self.error_files.append((file_path, "Invalid JSON format"))
                            return {}
                    else:
                        self.error_files.append((file_path, "No JSON object found"))
                        return {}
        except Exception as e:
            self.error_files.append((file_path, str(e)))
            logger.error(f"Error parsing {file_path}: {str(e)}")
            return {}

    def extract_workflow_info(self, file_path: str, category: str) -> WorkflowInfo:
        """Extract detailed information from a workflow file."""
        info = WorkflowInfo(file_path, category)
        workflow = self.parse_workflow(file_path)

        if not workflow:
            info.parse_error = "Failed to parse"
            info.notes = "Parse error"
            return info

        # Get workflow name from metadata if available
        if 'name' in workflow:
            info.name = workflow['name']

        nodes = workflow.get('nodes', [])
        info.node_count = len(nodes)

        seen_triggers = set()
        seen_integrations = set()

        for node in nodes:
            node_type = node.get('type', '')
            info.node_types.append(node_type)

            # Track node types globally
            self.node_types[node_type] += 1

            # Identify triggers
            if node_type in TRIGGER_NODES:
                trigger_name = TRIGGER_NODES[node_type]
                if trigger_name not in seen_triggers:
                    info.triggers.append(trigger_name)
                    seen_triggers.add(trigger_name)
                    self.trigger_counts[trigger_name] += 1

            # Identify integrations
            integration = self._identify_integration(node_type)
            if integration and integration not in seen_integrations:
                info.integrations.append(integration)
                seen_integrations.add(integration)
                self.integration_counts[integration] += 1

        # Sort for deterministic output
        info.triggers.sort()
        info.integrations.sort()

        # Add notes based on workflow characteristics
        notes = []
        if info.node_count > 20:
            notes.append("Complex")
        if 'langchain' in str(info.node_types).lower():
            notes.append("AI Agent")
        if any('vector' in t.lower() for t in info.node_types):
            notes.append("RAG")
        info.notes = ", ".join(notes) if notes else "-"

        return info

    def _identify_integration(self, node_type: str) -> Optional[str]:
        """Identify the integration category from a node type."""
        node_lower = node_type.lower()

        # Skip utility nodes
        skip_patterns = ['stickynote', 'set', 'if', 'switch', 'merge', 'split',
                        'filter', 'limit', 'sort', 'noop', 'wait', 'aggregate']
        if any(p in node_lower for p in skip_patterns):
            return None

        # Match against known integrations
        for key, name in INTEGRATION_CATEGORIES.items():
            if key.lower() in node_lower:
                return name

        return None

    def analyze_workflow(self, workflow: Dict[str, Any], file_name: str):
        """Analyze a single workflow's structure (legacy method)."""
        if not workflow:
            return

        for node in workflow.get('nodes', []):
            node_type = node.get('type', '')
            self.node_types[node_type] += 1

            if 'parameters' in node:
                self.node_parameters[node_type].append(node['parameters'])

        connections = workflow.get('connections', {})
        for source, targets in connections.items():
            if not isinstance(targets, dict):
                continue
            for target_list in targets.values():
                if not isinstance(target_list, list):
                    continue
                for target in target_list:
                    if isinstance(target, dict) and 'node' in target:
                        self.node_connections[source].append(target['node'])

        pattern = self._extract_workflow_pattern(workflow)
        if pattern:
            self.workflow_patterns.append({
                'file': file_name,
                'pattern': pattern
            })

    def _extract_workflow_pattern(self, workflow: Dict[str, Any]) -> List[str]:
        """Extract the sequence of node types in the workflow."""
        try:
            nodes = {node['id']: node['type'] for node in workflow.get('nodes', [])}
            pattern = []

            start_nodes = [node for node in workflow.get('nodes', [])
                          if node.get('type') == 'n8n-nodes-base.start']

            for start in start_nodes:
                current = start['id']
                while current in workflow.get('connections', {}):
                    pattern.append(nodes.get(current, ''))
                    next_nodes = workflow['connections'][current].get('main', [[]])[0]
                    if not next_nodes:
                        break
                    current = next_nodes[0]['node']

            return pattern
        except Exception as e:
            logger.debug(f"Error extracting workflow pattern: {str(e)}")
            return []

    def generate_syntax_manual(self) -> str:
        """Generate a comprehensive syntax manual."""
        manual = []

        manual.append("Section A: Node Types & Frequency")
        manual.append("-" * 40)
        for node_type, count in sorted(self.node_types.items(), key=lambda x: (-x[1], x[0])):
            manual.append(f"- {node_type}: {count} uses")
        manual.append("\n")

        manual.append("Section B: Common Node Connections")
        manual.append("-" * 40)
        for source, targets in sorted(self.node_connections.items()):
            manual.append(f"- {source} -> {', '.join(sorted(set(targets)))}")
        manual.append("\n")

        manual.append("Section C: Common Workflow Patterns")
        manual.append("-" * 40)
        pattern_counts = defaultdict(int)
        for pattern in self.workflow_patterns:
            pattern_str = " -> ".join(pattern['pattern'])
            pattern_counts[pattern_str] += 1

        for pattern, count in sorted(pattern_counts.items(), key=lambda x: (-x[1], x[0])):
            manual.append(f"- {pattern}: {count} occurrences")
        manual.append("\n")

        manual.append("Section D: Node Parameter Patterns")
        manual.append("-" * 40)
        for node_type in sorted(self.node_parameters.keys()):
            params_list = self.node_parameters[node_type]
            if params_list:
                manual.append(f"\n{node_type}:")
                param_keys = set()
                for params in params_list:
                    param_keys.update(params.keys())
                manual.append(f"  Common parameters: {', '.join(sorted(param_keys))}")

        if self.error_files:
            manual.append("\nSection E: Files with Errors")
            manual.append("-" * 40)
            for file_path, error in sorted(self.error_files):
                manual.append(f"- {os.path.basename(file_path)}: {error}")

        return "\n".join(manual)

    def analyze_all_workflows(self, extension: str = '.txt'):
        """Analyze all workflows in the directory (legacy method)."""
        workflow_files = []
        for root, _, files in os.walk(self.root_dir):
            for file in files:
                if file.endswith(extension):
                    workflow_files.append(os.path.join(root, file))

        logger.info(f"Found {len(workflow_files)} workflow files")

        for file_path in sorted(workflow_files):
            logger.debug(f"Analyzing {file_path}")
            workflow = self.parse_workflow(file_path)
            self.analyze_workflow(workflow, os.path.basename(file_path))

        return self.generate_syntax_manual()

    def generate_catalog(self) -> None:
        """Generate the full workflow catalog."""
        logger.info("Starting catalog generation...")

        # Find all JSON workflow files
        workflow_files = self.find_workflow_files('.json')
        logger.info(f"Found {len(workflow_files)} JSON workflow files")

        # Process each workflow
        for file_path, category in workflow_files:
            logger.debug(f"Processing: {file_path}")
            info = self.extract_workflow_info(file_path, category)
            self.workflows.append(info)
            self.category_counts[category] += 1

        logger.info(f"Processed {len(self.workflows)} workflows across {len(self.category_counts)} categories")

    def generate_catalog_markdown(self) -> str:
        """Generate WORKFLOW_CATALOG.md content."""
        lines = []

        # Header
        lines.append("<h1>n8n Workflow Catalog</h1>")
        lines.append("")
        lines.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"**Total Workflows:** {len(self.workflows)}")
        lines.append(f"**Categories:** {len(self.category_counts)}")
        lines.append("")
        lines.append("---")
        lines.append("")

        # Summary statistics
        lines.append("<h2>Summary</h2>")
        lines.append("")
        lines.append("<h3>Workflows by Category</h3>")
        lines.append("")
        lines.append("| Category | Count |")
        lines.append("|----------|-------|")
        for category, count in sorted(self.category_counts.items(), key=lambda x: (-x[1], x[0])):
            lines.append(f"| {category} | {count} |")
        lines.append("")

        lines.append("<h3>Top Trigger Types</h3>")
        lines.append("")
        lines.append("| Trigger | Count |")
        lines.append("|---------|-------|")
        for trigger, count in sorted(self.trigger_counts.items(), key=lambda x: (-x[1], x[0]))[:15]:
            lines.append(f"| {trigger} | {count} |")
        lines.append("")

        lines.append("<h3>Top Integrations</h3>")
        lines.append("")
        lines.append("| Integration | Count |")
        lines.append("|-------------|-------|")
        for integration, count in sorted(self.integration_counts.items(), key=lambda x: (-x[1], x[0]))[:20]:
            lines.append(f"| {integration} | {count} |")
        lines.append("")
        lines.append("---")
        lines.append("")

        # Full catalog table
        lines.append("<h2>Full Workflow Catalog</h2>")
        lines.append("")
        lines.append("<table>")
        lines.append("  <tr><th>Category</th><th>Workflow</th><th>Triggers</th><th>Integrations</th><th>Notes</th></tr>")

        # Group by category for readability
        workflows_by_category = defaultdict(list)
        for wf in self.workflows:
            workflows_by_category[wf.category].append(wf)

        for category in sorted(workflows_by_category.keys()):
            workflows = sorted(workflows_by_category[category], key=lambda x: x.name.lower())
            for wf in workflows:
                triggers_str = ", ".join(wf.triggers) if wf.triggers else "-"
                integrations_str = ", ".join(wf.integrations[:5]) if wf.integrations else "-"
                if len(wf.integrations) > 5:
                    integrations_str += f" (+{len(wf.integrations)-5})"

                # Escape HTML special characters in workflow name
                name_escaped = wf.name.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

                lines.append(f"  <tr><td>{category}</td><td>{name_escaped}</td><td>{triggers_str}</td><td>{integrations_str}</td><td>{wf.notes}</td></tr>")

        lines.append("</table>")
        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("<h2>Top Node Types</h2>")
        lines.append("")
        lines.append("| Node Type | Usage Count |")
        lines.append("|-----------|-------------|")
        for node_type, count in sorted(self.node_types.items(), key=lambda x: (-x[1], x[0]))[:30]:
            lines.append(f"| `{node_type}` | {count} |")
        lines.append("")

        return "\n".join(lines)

    def generate_stats_json(self) -> Dict[str, Any]:
        """Generate statistics dictionary for stats.json."""
        return {
            "generated": datetime.now().isoformat(),
            "total_workflows": len(self.workflows),
            "total_categories": len(self.category_counts),
            "category_counts": dict(sorted(self.category_counts.items(), key=lambda x: (-x[1], x[0]))),
            "trigger_counts": dict(sorted(self.trigger_counts.items(), key=lambda x: (-x[1], x[0]))),
            "integration_counts": dict(sorted(self.integration_counts.items(), key=lambda x: (-x[1], x[0]))),
            "top_node_types": dict(sorted(self.node_types.items(), key=lambda x: (-x[1], x[0]))[:50]),
            "workflows": [wf.to_dict() for wf in sorted(self.workflows, key=lambda x: (x.category, x.name.lower()))],
        }

    def generate_svg_chart(self) -> str:
        """Generate a simple SVG bar chart for workflow distribution."""
        # Sort categories by count descending
        sorted_categories = sorted(self.category_counts.items(), key=lambda x: (-x[1], x[0]))

        # Chart dimensions
        margin_left = 220
        margin_right = 60
        margin_top = 40
        margin_bottom = 30
        bar_height = 25
        bar_gap = 8
        chart_width = 800

        num_bars = len(sorted_categories)
        chart_height = margin_top + margin_bottom + (num_bars * (bar_height + bar_gap))

        max_count = max(c for _, c in sorted_categories) if sorted_categories else 1
        bar_area_width = chart_width - margin_left - margin_right

        lines = []
        lines.append('<?xml version="1.0" encoding="UTF-8"?>')
        lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {chart_width} {chart_height}">')
        lines.append('  <style>')
        lines.append('    .title { font: bold 16px sans-serif; fill: #333; }')
        lines.append('    .label { font: 12px sans-serif; fill: #333; }')
        lines.append('    .count { font: bold 11px sans-serif; fill: #333; }')
        lines.append('    .bar { fill: #4a90d9; }')
        lines.append('    .bar:hover { fill: #2d6cb5; }')
        lines.append('    .grid { stroke: #e0e0e0; stroke-width: 1; }')
        lines.append('  </style>')
        lines.append('')

        # Title
        lines.append(f'  <text x="{chart_width/2}" y="25" text-anchor="middle" class="title">Workflow Distribution by Category</text>')
        lines.append('')

        # Grid lines
        for i in range(5):
            x = margin_left + (bar_area_width * i / 4)
            lines.append(f'  <line x1="{x}" y1="{margin_top}" x2="{x}" y2="{chart_height - margin_bottom}" class="grid"/>')

        # Bars and labels
        for i, (category, count) in enumerate(sorted_categories):
            y = margin_top + i * (bar_height + bar_gap)
            bar_width = (count / max_count) * bar_area_width

            # Truncate long category names
            display_name = category[:28] + "..." if len(category) > 30 else category

            # Category label
            lines.append(f'  <text x="{margin_left - 10}" y="{y + bar_height/2 + 4}" text-anchor="end" class="label">{display_name}</text>')

            # Bar
            lines.append(f'  <rect x="{margin_left}" y="{y}" width="{bar_width}" height="{bar_height}" class="bar" rx="3"/>')

            # Count label
            lines.append(f'  <text x="{margin_left + bar_width + 8}" y="{y + bar_height/2 + 4}" class="count">{count}</text>')

        lines.append('</svg>')

        return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description='n8n Workflow Analyzer and Catalog Generator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python n8n_analyzer.py                    Generate syntax manual only
  python n8n_analyzer.py --catalog          Generate full catalog and stats
  python n8n_analyzer.py --catalog -v       Verbose output
  python n8n_analyzer.py --dir /path/to/workflows --catalog
        """
    )

    parser.add_argument(
        '--catalog',
        action='store_true',
        help='Generate workflow catalog, stats.json, and SVG chart'
    )

    parser.add_argument(
        '--dir', '-d',
        type=str,
        default='.',
        help='Root directory containing workflow folders (default: current directory)'
    )

    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose logging'
    )

    parser.add_argument(
        '--output', '-o',
        type=str,
        default='.',
        help='Output directory for generated files (default: current directory)'
    )

    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    # Resolve paths
    root_dir = os.path.abspath(args.dir)
    output_dir = os.path.abspath(args.output)

    logger.info(f"Analyzing workflows in: {root_dir}")

    analyzer = N8nWorkflowAnalyzer(root_dir)

    if args.catalog:
        # Generate full catalog
        analyzer.generate_catalog()

        # Create output directories
        docs_dir = os.path.join(output_dir, 'docs')
        img_dir = os.path.join(output_dir, 'img')
        os.makedirs(docs_dir, exist_ok=True)
        os.makedirs(img_dir, exist_ok=True)

        # Generate and save WORKFLOW_CATALOG.md
        catalog_md = analyzer.generate_catalog_markdown()
        catalog_path = os.path.join(docs_dir, 'WORKFLOW_CATALOG.md')
        with open(catalog_path, 'w', encoding='utf-8') as f:
            f.write(catalog_md)
        logger.info(f"Generated: {catalog_path}")

        # Generate and save stats.json
        stats = analyzer.generate_stats_json()
        stats_path = os.path.join(docs_dir, 'stats.json')
        with open(stats_path, 'w', encoding='utf-8') as f:
            json.dump(stats, f, indent=2, ensure_ascii=False)
        logger.info(f"Generated: {stats_path}")

        # Generate and save SVG chart
        svg_chart = analyzer.generate_svg_chart()
        svg_path = os.path.join(img_dir, 'workflow_distribution.svg')
        with open(svg_path, 'w', encoding='utf-8') as f:
            f.write(svg_chart)
        logger.info(f"Generated: {svg_path}")

        # Also generate syntax manual
        syntax_manual = analyzer.generate_syntax_manual()
        manual_path = os.path.join(output_dir, 'n8n_syntax_manual.txt')
        with open(manual_path, 'w', encoding='utf-8') as f:
            f.write(syntax_manual)
        logger.info(f"Generated: {manual_path}")

        print(f"\nCatalog generation complete!")
        print(f"  - Workflows: {len(analyzer.workflows)}")
        print(f"  - Categories: {len(analyzer.category_counts)}")
        print(f"  - Output files:")
        print(f"      {catalog_path}")
        print(f"      {stats_path}")
        print(f"      {svg_path}")
        print(f"      {manual_path}")

    else:
        # Legacy mode: generate syntax manual only
        syntax_manual = analyzer.analyze_all_workflows('.txt')

        manual_path = os.path.join(output_dir, 'n8n_syntax_manual.txt')
        with open(manual_path, 'w', encoding='utf-8') as f:
            f.write(syntax_manual)

        logger.info(f"Syntax manual generated: {manual_path}")


if __name__ == "__main__":
    main()
