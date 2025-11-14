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


class GreetingAgent:
    """A simple agent that prints greetings."""

    def __init__(self):
        """Initialize the agent."""
        self.name = "GreetingAgent"
        self.running = False
        self.greetings = ["Hello", "Hi", "Welcome", "Greetings"]

    def start(self):
        """Start the agent."""
        self.running = True
        print(f"{self.name} started.")

    def run(self):
        """Run the agent main loop."""
        if not self.running:
            print("Agent is not running. Call start() first.")
            return

        # Print greetings
        for greeting in self.greetings:
            print(f"{self.name}: {greeting}!")

    def stop(self):
        """Stop the agent."""
        self.running = False
        print(f"{self.name} stopped.")


def main():
    """Main entry point."""
    # Run the first agent
    agent1 = Agent()
    agent1.start()
    agent1.run()
    agent1.stop()

    print()  # Add a blank line for readability

    # Run the second agent
    agent2 = GreetingAgent()
    agent2.start()
    agent2.run()
    agent2.stop()


if __name__ == "__main__":
    main()
