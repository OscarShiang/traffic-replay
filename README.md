# Traffic Recorder and Replayer

This tool allows you to record network traffic from a specific interface and save it to a `.pcap` file. You can then replay the captured traffic on a specific interface.

## Installation

1. Clone the repository.
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Recording Traffic

To record traffic, use the `record` command. You need to specify the network interface to capture from and the output file to save the traffic to.

```bash
sudo python3 traffic_tool.py record --interface <interface> --output <output_file.pcap>
```

**Note:** You need to run the tool with `sudo` to have the necessary permissions to capture network traffic.

### Replaying Traffic

To replay traffic, use the `replay` command. You need to specify the network interface to send the traffic to and the input file to read the traffic from.

```bash
sudo python3 traffic_tool.py replay --interface <interface> --input <input_file.pcap>
```

**Note:** You need to run the tool with `sudo` to have the necessary permissions to send network traffic.
