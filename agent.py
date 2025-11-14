#!/usr/bin/env python3
"""
A minimal agent application that does nothing.
"""


class Agent:
    """A simple agent that does nothing."""

    def __init__(self):
        """Initialize the agent."""
        self.name = "DoNothingAgent"
        self.running = False

    def start(self):
        """Start the agent."""
        self.running = True
        print(f"{self.name} started.")

    def run(self):
        """Run the agent main loop."""
        if not self.running:
            print("Agent is not running. Call start() first.")
            return

        # Do nothing
        pass

    def stop(self):
        """Stop the agent."""
        self.running = False
        print(f"{self.name} stopped.")


def main():
    """Main entry point."""
    agent = Agent()
    agent.start()
    agent.run()
    agent.stop()


if __name__ == "__main__":
    main()
