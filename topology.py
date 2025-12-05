from mininet.topo import Topo
from mininet.node import Node

class LinuxRouter(Node):
    def config(self, **params):
        super(LinuxRouter, self).config(**params)

        # Add static routes passed in via params
        if 'routes' in params:
            for (ip, gateway) in params['routes']:
                self.cmd(f'ip route add {ip} via {gateway}')

        # Enable IP forwarding
        self.cmd('sysctl net.ipv4.ip_forward=1')

    def terminate(self):
        self.cmd('sysctl -w net.ipv4.ip_forward=0')
        super(LinuxRouter, self).terminate()


class CourseworkTopo(Topo):
    def build(self):
        # Hosts
        host1 = self.addHost('host1', ip="192.168.0.2/24",
                             defaultRoute='via 192.168.0.1')
        host2 = self.addHost('host2', ip="192.168.0.3/24",
                             defaultRoute='via 192.168.0.1')
        host3 = self.addHost('host3', ip="192.168.2.2/24",
                             defaultRoute='via 192.168.2.1')
        host4 = self.addHost('host4', ip="192.168.2.3/24",
                             defaultRoute='via 192.168.2.1')
        host5 = self.addHost('host5', ip="192.168.3.2/24",
                             defaultRoute='via 192.168.3.1')

        # Routers
        router1 = self.addNode(
            'router1', cls=LinuxRouter, ip="192.168.0.1/24",
            routes=[
                ('192.168.3.0/24', '10.10.1.2'),
                ('192.168.2.0/24', '10.10.0.1')
            ]
        )

        router2 = self.addNode(
            'router2', cls=LinuxRouter, ip="192.168.2.1/24",
            routes=[
                ('192.168.0.0/24', '10.10.0.2'),
                ('10.10.1.0/24', '10.10.0.2'),
                ('192.168.3.0/24', '10.10.0.2')
            ]
        )

        router3 = self.addNode(
            'router3', cls=LinuxRouter, ip="192.168.3.1/24",
            routes=[
                ('192.168.0.0/24', '10.10.1.1'),
                ('10.10.0.0/24', '10.10.1.1'),
                ('192.168.2.0/24', '10.10.1.1')
            ]
        )

        # Switches
        switch1 = self.addSwitch('switch1')
        switch2 = self.addSwitch('switch2')

        # Host to Switch links
        self.addLink(host1, switch1)
        self.addLink(host2, switch1)
        self.addLink(host3, switch2)
        self.addLink(host4, switch2)

        # Host5 to Router3
        self.addLink(host5, router3)

        # Switch to Router links
        self.addLink(
            switch1, router1,
            intfName2='router1-eth1',
            params2={'ip': '192.168.0.1/24'}
        )
        self.addLink(
            switch2, router2,
            intfName2='router2-eth1',
            params2={'ip': '192.168.2.1/24'}
        )

        # Router to Router links
        self.addLink(
            router1, router2,
            intfName1='router1-eth2', intfName2='r2-eth2',
            params1={'ip': '10.10.0.2/24'},
            params2={'ip': '10.10.0.1/24'},
            bw=None, delay='10ms', loss=1
        )

        self.addLink(
            router1, router3,
            intfName1='router1-eth3', intfName2='r3-eth2',
            params1={'ip': '10.10.1.1/24'},
            params2={'ip': '10.10.1.2/24'},
            bw=100, delay='100ms', loss=0
        )


# Register topology
topos = {'courseworkTopo': (lambda: CourseworkTopo())}
