#!/usr/bin/env python3
"""
Documentation generation example for MiMo Code Sentinel.
"""

from code_sentinel import CodeSentinel


def main():
    """Demonstrate documentation generation."""
    
    # Initialize the sentinel
    sentinel = CodeSentinel()
    
    print("=" * 60)
    print("Generating documentation for project")
    print("=" * 60)
    
    # Generate documentation
    result = sentinel.generate_docs("./src", output_dir="./docs/generated")
    
    print(f"Files documented: {result.get('files_documented', 0)}")
    print(f"Total pages: {result.get('total_pages', 0)}")
    print(f"Output directory: {result.get('output_dir', './docs/generated')}")
    print()
    print("Documentation generated successfully!")


if __name__ == "__main__":
    main()
