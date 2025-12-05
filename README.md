# Mininet-Topology-Test

## Introduction

The **Mininet-Topology-Test** repository provides a set of scripts and tools to facilitate the creation, testing, and analysis of custom network topologies using Mininet. Mininet is a popular network emulator that enables rapid prototyping and testing of software-defined networking (SDN) applications. This project is designed to help researchers, educators, and network engineers experiment with different network configurations and easily validate networking behaviors in a simulated environment.

## Features

- Scripted creation of custom Mininet topologies
- Automated network testing and validation workflows
- Extensible topology templates for rapid prototyping
- Integration with SDN controllers (e.g., POX, Ryu)
- Logging and reporting of test results
- Sample topology scripts and usage examples

## Installation

To get started, ensure you have the following prerequisites:

- Python 3.x
- Mininet installed (`sudo apt-get install mininet`)
- (Optional) SDN controller, such as POX or Ryu

Clone the repository:

```bash
git clone https://github.com/aahmlemon/Mininet-Topology-Test.git
cd Mininet-Topology-Test
```

Install any required Python dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Running a Custom Topology

To launch a sample topology, navigate to the project directory and run one of the provided scripts:

```bash
sudo python3 <topology_script.py>
```

Replace `<topology_script.py>` with the desired topology or test script file.

### Running Automated Tests

Some scripts are designed to execute tests on the topology automatically. For example:

```bash
sudo python3 test_topology.py
```

This command will set up the specified topology, run connectivity tests (e.g., `pingall`), and output the results.

### Example: Creating a Simple Topology

You can create your own topology by referencing the provided templates. Below is an example of how to define a simple topology in Python:

```python
from mininet.topo import Topo

class SimpleTopo(Topo):
    def build(self):
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        s1 = self.addSwitch('s1')
        self.addLink(h1, s1)
        self.addLink(h2, s1)

topos = {'simpletopo': (lambda: SimpleTopo())}
```

Save this as `simple_topo.py` and run:

```bash
sudo mn --custom simple_topo.py --topo simpletopo --test pingall
```

## Project Structure

- `topologies/` - Custom topology scripts
- `tests/` - Automated test scripts
- `utils/` - Utility modules and helpers
- `README.md` - Project documentation

## Diagram: Typical Workflow

```mermaid
flowchart TD
    A[Start Script] --> B[Initialize Mininet]
    B --> C[Create Topology]
    C --> D[Configure Hosts & Switches]
    D --> E[Attach SDN Controller]
    E --> F[Run Tests]
    F --> G[Collect Results]
    G --> H[Output Report]
    H --> I[Teardown]
```

## Extending the Project

To add new topologies or tests:

- Create a new Python script in the appropriate directory.
- Define your topology by subclassing `mininet.topo.Topo`.
- For tests, use Mininet's CLI or Python API to execute commands and check results.

## Best Practices

- Always run Mininet scripts with `sudo`.
- Clean up after each test with `sudo mn -c` to avoid residual state.
- Document any custom topologies or tests for reproducibility.

## Troubleshooting

- **Permission Errors:** Ensure you are running scripts with `sudo`.
- **Controller Not Found:** Verify your SDN controller is running and accessible.
- **Stale Mininet State:** Run `sudo mn -c` to clean up previous runs.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Contributing

Contributions are welcome! Please submit pull requests or open issues for bug reports, feature requests, or questions.

## Contact

For questions or support, contact the repository maintainer via GitHub Issues.

---

Happy testing with Mininet-Topology-Test!
