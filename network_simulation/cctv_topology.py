
from mininet.topo import Topo

class CCTVCyberTopology(Topo):

    def build(self):

        # CCTV camera and recording server
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')

        # Network switches
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')
        s3 = self.addSwitch('s3')
        s4 = self.addSwitch('s4')

        # CCTV camera connection
        self.addLink(h1, s1)

        # Primary route
        self.addLink(s1, s2)
        self.addLink(s2, s4)

        # Alternative route
        self.addLink(s1, s3)
        self.addLink(s3, s4)

        # Recording server connection
        self.addLink(s4, h2)

topos = {
    'cctv': lambda: CCTVCyberTopology()
}
