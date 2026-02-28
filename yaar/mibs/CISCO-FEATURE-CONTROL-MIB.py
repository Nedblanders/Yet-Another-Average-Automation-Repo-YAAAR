# SNMP MIB module (CISCO-FEATURE-CONTROL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FEATURE-CONTROL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:18:48 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoFeatureCtrlMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 377)
)
if mibBuilder.loadTexts:
    ciscoFeatureCtrlMIB.setRevisions(
        ("2021-09-21 00:00",
         "2020-03-17 00:00",
         "2016-11-16 00:00",
         "2016-10-25 00:00",
         "2016-03-11 00:00",
         "2015-10-09 00:00",
         "2014-12-24 00:00",
         "2014-04-09 00:00",
         "2013-07-29 00:00",
         "2013-05-28 00:00",
         "2012-03-22 00:00",
         "2011-06-09 00:00",
         "2009-08-11 00:00",
         "2008-12-05 00:00",
         "2008-06-27 00:00",
         "2008-06-12 00:00",
         "2008-03-13 00:00",
         "2007-05-04 00:00",
         "2007-01-22 00:00",
         "2005-12-27 00:00",
         "2004-12-28 00:00",
         "2004-07-06 00:00",
         "2003-11-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoFeatureCtrlMIB.setLastUpdated("202109210000Z")
if mibBuilder.loadTexts:
    ciscoFeatureCtrlMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFeatureCtrlMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoFeatureCtrlMIB.setDescription("There are two types of features in the system: - Regular features - Optional features The Regular features may or may not need to support the user triggerd control (enabling/disabling). In case the regular features need to support such control, they need to be instrumented in their respective MIBs. The Optional features can be controlled (enabled/ disabled) by the user via CLI/SNMP. The optional features are generally disabled by default. As part of the enabling of such optional feature, the first mandatory step is to explicitly enable the feature using the CLI/SNMP. Following this mandatory step, a feature may require additional feature specific enabling steps similar to the regular features. In addition to the user triggered control, other system specific conditions like licensing may influence the operating state of such optional feature. This MIB module is to facilitate the global level control (enabling/disabling) over the optional features in the system. The disabling of such optional feature using this MIB module would make the feature disabled and the entire feature specific mib objects also unavailable. Glossary of the terms used in this MIB: VSAN - Virtual Storage Area Network, similar to a VLAN. WWN - World Wide Name. Mechanism of identifying devices in Fibre Channel Networks. It is 8 bytes long. AAA - Authentication, Authorization and Accounting FLOGI - Fibre Channel fabric login MDS - Multilayer Director Switch")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoOptionalFeature(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              50,
              51,
              52,
              53,
              54,
              55,
              56,
              57,
              58,
              59,
              60,
              61,
              62,
              63,
              64,
              65,
              66,
              67,
              68,
              69,
              70,
              71,
              72,
              73,
              74,
              75,
              76,
              77,
              78,
              79,
              80,
              81,
              82,
              83,
              84,
              85,
              86,
              87,
              88,
              89,
              90,
              91,
              92,
              93,
              94,
              95,
              96,
              97,
              98,
              99,
              101,
              102,
              103,
              104,
              105,
              106,
              107,
              108,
              109,
              110,
              111,
              112,
              113,
              114,
              115,
              116,
              117,
              118,
              119,
              120,
              121,
              122,
              123,
              124,
              125,
              126,
              127,
              128,
              129,
              130,
              131,
              132,
              134,
              135,
              136,
              137,
              138,
              139,
              140,
              141,
              143,
              144,
              145,
              146,
              147,
              148,
              149,
              150,
              151,
              152,
              153,
              154,
              155,
              156,
              157,
              158,
              159,
              160,
              161,
              162,
              163,
              164,
              165,
              166,
              167,
              168,
              169,
              170,
              171,
              172,
              173,
              174,
              175,
              176,
              177,
              200,
              211,
              212,
              215,
              216,
              217,
              218,
              219,
              220,
              221,
              225,
              226,
              262,
              264,
              265,
              9875)
        )
    )
    namedValues = NamedValues(
        *(("ivr", 1),
          ("fcip", 2),
          ("fcsp", 3),
          ("ficon", 4),
          ("iscsi", 5),
          ("tacacs", 6),
          ("qosManager", 7),
          ("portSecurity", 8),
          ("fabricBinding", 9),
          ("iscsiInterfaceVsanMembership", 10),
          ("ike", 11),
          ("isns", 12),
          ("ipSec", 13),
          ("portTracker", 14),
          ("scheduler", 15),
          ("npiv", 16),
          ("sanExtTuner", 17),
          ("dpvm", 18),
          ("extenedCredit", 19),
          ("cloudDiscovery", 20),
          ("isis", 21),
          ("ospf", 22),
          ("ospfV3", 23),
          ("rip", 24),
          ("bgp", 25),
          ("pim", 26),
          ("igmp", 27),
          ("msdp", 28),
          ("pim6", 29),
          ("eigrp", 30),
          ("sdv", 31),
          ("cluster", 32),
          ("sme", 33),
          ("lacp", 34),
          ("amt", 35),
          ("dot1x", 36),
          ("npv", 37),
          ("l2nac", 38),
          ("glbp", 39),
          ("dhcpSnooping", 40),
          ("hsrp", 41),
          ("svi", 42),
          ("vmm", 43),
          ("pvlan", 44),
          ("tunnelManager", 45),
          ("ethPortSec", 46),
          ("lisp", 47),
          ("trustSec", 48),
          ("copp", 49),
          ("udld", 50),
          ("mcecm", 51),
          ("pbr", 52),
          ("nfm", 53),
          ("isapi", 54),
          ("vrrp", 55),
          ("netSift", 56),
          ("isisL2", 57),
          ("cimServer", 58),
          ("otv", 59),
          ("sanTap", 60),
          ("nasb", 61),
          ("dmm", 62),
          ("u2rib", 63),
          ("isisOtv", 64),
          ("orib", 65),
          ("fcoe", 66),
          ("siaServiceBroker", 67),
          ("evfp", 68),
          ("vtp", 69),
          ("splitter", 70),
          ("sfm", 71),
          ("ioa", 72),
          ("telnetServer", 73),
          ("sshServer", 74),
          ("httpServer", 75),
          ("wccp", 76),
          ("siaSve", 77),
          ("xcvrFreq", 78),
          ("assocMgr", 79),
          ("lldp", 80),
          ("rsvp", 81),
          ("ldp", 82),
          ("te", 83),
          ("mplsOam", 84),
          ("l2vpn", 85),
          ("drap", 86),
          ("bfd", 87),
          ("bfdApp", 88),
          ("fex", 89),
          ("pong", 90),
          ("rtp", 91),
          ("ldap", 92),
          ("privilege", 93),
          ("oim", 94),
          ("mplsMgr", 95),
          ("ulib", 96),
          ("scp", 97),
          ("sftp", 98),
          ("l3vpn", 99),
          ("mvpn", 101),
          ("ipPool", 102),
          ("uufb", 103),
          ("umfb", 104),
          ("ethernetNpv", 105),
          ("wccpClient", 106),
          ("scadaGw", 107),
          ("poe", 108),
          ("flexlink", 109),
          ("niv", 110),
          ("vem", 111),
          ("ewise", 112),
          ("onep", 113),
          ("slaS", 114),
          ("slaR", 115),
          ("rise", 116),
          ("pppManager", 117),
          ("itronMcastAgent", 118),
          ("vsmAggregation", 119),
          ("segmentation", 120),
          ("vrrpv3", 121),
          ("vTracker", 122),
          ("fdmi", 123),
          ("cmm", 124),
          ("ntp", 125),
          ("fabricAccess", 126),
          ("nat", 127),
          ("vlanVnSeg", 128),
          ("bulkStat", 129),
          ("bbu", 130),
          ("vnSegment", 131),
          ("evb", 132),
          ("ngMvpn", 134),
          ("hmm", 135),
          ("vxlan", 136),
          ("mvrp", 137),
          ("evmed", 138),
          ("nSegMgr", 139),
          ("vff", 140),
          ("sol", 141),
          ("nxapi", 143),
          ("itd", 144),
          ("vmTracker", 145),
          ("xosFeatureTest", 146),
          ("xosMIFeatureTest", 147),
          ("nxschema", 148),
          ("mplsStatic", 149),
          ("imp", 150),
          ("evc", 151),
          ("ptp", 152),
          ("bashShell", 153),
          ("nxdb", 154),
          ("ngoam", 155),
          ("mld", 156),
          ("evpn", 157),
          ("smartChannel", 158),
          ("openFlow", 159),
          ("mplsSegmentRouting", 160),
          ("analytics", 161),
          ("ipp", 162),
          ("licenseSmart", 163),
          ("pmn", 164),
          ("dpt", 165),
          ("ngmvpn", 166),
          ("dciTunnelInterop", 167),
          ("fabricTelemetry", 168),
          ("plb", 169),
          ("vmis", 170),
          ("ldbmgr", 171),
          ("icam", 172),
          ("catena", 173),
          ("licensePlr", 174),
          ("containerTracker", 175),
          ("mka", 176),
          ("nxsdkMgr", 177),
          ("poap", 200),
          ("bench", 211),
          ("pnp", 212),
          ("netconf", 215),
          ("restconf", 216),
          ("grpc", 217),
          ("slaTwamp", 218),
          ("mldx", 219),
          ("lispMs", 220),
          ("srv6", 221),
          ("tem", 225),
          ("fpm", 226),
          ("telemetry", 262),
          ("sflow", 264),
          ("hwTelemetry", 265),
          ("elo", 9875))
    )

    if mibBuilder.loadTexts:
        description = "The optional features in the sytem. ivr(1) - Inter VSAN Routing fcip(2) - Fibre Channel over IP Protocol fcsp(3) - Fibre Channel Security Protocol ficon(4) - Fibre Connectivity interface iscsi(5) - iSCSI (Internet Small Computer System Interface) protocol tacacs(6) - Tacacs+ AAA protocol qosManager(7) - Quality Of Service portSecurity(8) - Port Security fabricBinding(9) - Fabric Binding iscsiInterfaceVsanMembership(10) - iSCSI-Interface-VSAN membership ike(11) - Internet Key Exchange feature. This is used to negotiate cryptographic keys for IPsec traffic isns(12) - iSNS (Internet Storage Name Service) server. This provides name service, access control and state change notifications for iSCSI devices ipsec(13) - IPSec security services on the device portTracker(14) - Port Tracker. This allows ports to be brought down and up based on changes in the port states of certain configured (tracked) ports scheduler(15) - Scheduler feature provides jobs to be scheduled at a specified time. A Job is a collection of configuration commands in the device. npiv(16) - Nx_Port ID Virtualization. This is a mechanism by which a N_Port can get more than one Nx_Port_Id from the fibre channel (FC) fabric sanExtTuner(17) - SAN Extension Tuner. This is a tool used to generate and analyze SCSI workloads across the FCIP tunnels. This can be used to tune the FCIP tunnels for desired throughput. dpvm(18) - Dynamic Port Vsan Membership. This manages allocation of VSAN to a port based on the device WWN at the time of device FLOGI extenedCredit(19) - Extended Credit feature. This provides a way to increase the receive buffer to buffer credits on physical FC Ports cloudDiscovery(20)- This feature provides grouping functionality of all the IP networks connected to the various gigabit ethernet interfaces in a 'Fabric' isis(21) - IS-IS Unicast Routing Protocol ospf(22) - Open Shortest Path First Unicast Routing Protocol ospfV3(23) - Open Shortest Path First Version 3 Unicast Routing Protocol rip(24) - Routing Information Protocol bgp(25) - Border Gateway Protocol pim(26) - Protocol Independent Multicast igmp(27) - Internet Group Management Protocol msdp(28) - Multicast Source Discovery Protocol pim6(29) - Protocol Independent Multicast (PIM) for IPv6 eigrp(30) - Enhanced Interior Gateway Routing Protocol sdv(31) - SAN Device-Virtualization Manager cluster(32) - This feature provides a common infrastructure for distributed applications running on multiple switches. It provides consistency and replication of application metadata. It also handles membership and quorum service. sme(33) - SME Daemon lacp(34) - Link Aggregation Control Protocol amt(35) - Auto-Multicast Tunneling dot1x(36) - DOT1X Daemon npv(37) - FC N_port Multiplexer allows multiple end-devices on a switch which does not require a domain_ID to login to a NPIV-capable switch and thereby communicate with other devices in the fabric. l2nac(38) - L2NAC Daemon glbp(39) - Gateway Load Balancing Protocol. This protocol provides support for gateway redundancy and in load balancing traffic. dhcpSnooping(40) - Handles dhcp snooping, IP source guard and Dynamic ARP Inspection (DAI) functionality. hsrp(41) - The Hot Standby Router Protocol, HSRP, provides a mechanism which is designed to support non-disruptive failover of IP traffic in certain circumstances. In particular, the protocol protects against the failure of the first hop router when the source host cannot learn the IP address of the first hop router dynamically. svi(42) - Switch Virtual Interface Manager vmm(43) - Virtual Module Manager pvlan(44) - Private Vlan Manager tunnelManager(45) - Tunnel manager manages tunnel interfaces which includes creation, configuration and deletion of a tunnel interface. ethPortSec(46) - Ethernet Port Security provides a MAC based security feature for L2 ports. lisp(47) - Locator ID Separation Protocol trustSec(48) - Cisco TrustSec. Provides authentication, authorization, encryption and SGACLs (Security Group Access Control Lists). copp(49) - Control Plane Policing. udld(50) - Unidirectional link-detection to ensure ethernet link is working properly mcecm(51) - Multi-Chassis Ether-Channel Manager pbr(52) - PBR uses route-maps to provide policy based routing functionality. nfm(53) - NetFlow provides a key set of services for IP applications, including network traffic accounting, usage-based network billing, network planning, security, Denial of Service monitoring capabilities, and network monitoring. NetFlow provides valuable information about network users and applications, peak usage times, and traffic routing. isapi(54) - This service is a conditional service and enables the various storage applications running on the ISAPI (Intelligent Switch API). vrrp(55) - The Virtual Router Redundancy Protocol, VRRP, provides a mechanism to eliminate the single point of failure as present in default static routed environments. Redundancy is provided in using any of the virtual router's IP addresses as the default first hop router by hosts in the LAN. netSift(56) - Enable Netsift features of DPI (Deep Packet Inspection) and measurements. isisL2(57) - This feature implements the control plane for DCE (Data Center Ethernet). It provides both unicast and multicast routes to the RIBs (Routing Information Bases) for forwarding DCE frames. cimServer(58) - CISCO's Web Based Enterprise Management (WBEM) Services daemon process. otv(59) - This feature is provides control plane functionality for OTV (Overlay Transport Virtualization). sanTap(60) - SanTap is a fibre channel switch based capability that provides a reliable copy of the data flowing between a set of one or more initiators and a set of one or more targets connected to the fabric. nasb(61) - The TPC (Third-party Copy) or NASB (Network Accelerated Serverless Backup) feature exposes a disk target with Logical Unit Number(LUN) 0 that is capable of processing the SCSI Extended Copy Command (XCOPY) to transfer data from a specified source to a specified destination. dmm(62) - DMM (Data Migration Manager) facilitates migration of data from one storage subsystem to another. u2rib(63) - Layer 2 unicast Routing Information Base component. isisOtv(64) - IS-IS protocol for OTV (Overlay Transport Virtualization) orib(65) - OTV (Overlay Transport Virtualization) Routing Information Base fcoe(66) - Fiber Channel over Ethernet. siaServiceBroker(67) - Nexus Service Insertion Architecture. evfp(68) - Trunking F_Ports and F_Port-Channels. vtp(69) - Vlan Trunking Protocol splitter(70) - FCoE (Fiber Channel over Ethernet) traffic splitter sfm(71) - SCSI (Small Computer serial interface) flow manager used for enabling Fibre Channel Write Acceleration on SSM (Storage Services Module) cards ioa(72) - This feature allows more flexible I/O acceleration services such as write acceleration or tape acceleration telnetServer(73) - Telnet Server sshServer(74) - SSH Server httpServer(75) - HTTP Server wccp(76) - Web Cache Communication Protocol for Nexus7k siaSve(77) - SIA Services Virtualization Endpoint xcvrFreq (78) - X2 Transceiver Frequency configuration assocMgr(79) - The feature enables VLAN <--> VSAN translation and acts as a bridge between LAN and SAN world. It manages the mappings of VLANs with associated VSANs and vice versa lldp(80) - Link Layer Discovery Protocol rsvp(81) - Implements the RSVP protocol that is used to make resource reservations for an application for example MPLS/TE ldp(82) - MPLS Label Distribution Protocol te(83) - MPLS Traffic Engineering mplsOam(84) - MPLS Operations and Management l2vpn(85) - Layer2 VPN drap(86) - DRAP bfd(87) - BFD bfdApp(88) - BFD_APP fex(89) - FEX pong(90) - Layer 2 connectivity and latency measurement tool based on 1588 constructs rtp(91) - Real-time Transport Protocol ldap(92) - Lightweight Directory Access Protocol privilege(93) - Enable IOS like privilege support for authorization oim(94) - The interface manager for advanced features like OTV, TE, mVPN etc mplsMgr(95) - Manages general MPLS related functionality ulib(96) - Unified label information base responsible for the storage of MPLS label forwarding information scp(97) - scp protocal sftp(98) - sftp protocal l3vpn(99) - Layer 3 Virtual Private Networks mvpn(101) - Provides multicast service if customer sites are partitioned ipPool(102) - Creates and manages the IP Address uufb(103) - Unknown Unicast Flood Blocking umfb(104) - Unknown Multicast Flood Blocking ethernetNpv(105) - An enhanced form of FIP snooping over an ethernet bridge connecting FCoE hosts to FCoE FCF wccpClient(106) - Web Cache Communication Protocol Client Side scadaGw(107) - scada protocol translations poe(108) - Power over Ethernet flexlink(109) - Manager process for switchport backup feature niv(110) - Network Interface Virtualization vem(111) - Virtual Ethernet Module ewise(112) - Energywise for N7K onep(113) - Allows third parties to create network applications slaS(114) - SLA sender slaR(115) - SLA receiver rise(116) - rise feature enables tighter integration with the Nexus 7000 for attached Cisco appliances that support Remote Integrated Service Extenders (RISE) functionality pppManager(117) - Point-to-point protocol manager creates and manages of Point-to-Point protocol instances itronMcastAgent(118) - This is a process listens for multicast traffic and implement the itron specify reliability protocol over smart grid RF networks vsmAggregation(119) - VSM aggregation feature on Cisco Nexus 1000v enables multiple N1K control planes to be combined to manage a single DVS (distributed virtual switch) segmentation(120) - Vxlan feature on Cisco Nexus 1000v enables scalable cloud architecture with replicated server pods in different subnets. It provides a means to stretch a layer 2 network by using a layer 2 overlay scheme over a layer 3 network vrrpv3(121) - The Virtual Router Redundancy Protocol version 3, dynamically assign responsibility for routing to one of a group of routers participating in the protocol. VRRPv3 supports both IPv4 and IPv6 vTracker(122) - vTracker feature allows network-admin to view and monitor the virtualized environment in a data-center network. It also enables the network-admin to get the attributes of servers and virtual machines from the hypervisor management framework such as Vcenter for VMware. fdmi(123) - FDMI feature allows network-admin to view and monitor Fabric devices like Host Bus Adaptors in a data center network. cmm(124) - Cable Management Manager feature on allows auto detection of cabling errors in clos and non-clos network designs. ntp(125) - Network Time Protocol feature allows clock synchronization of router to other servers and clients. fabricAccess(126) - Single point of Access feature for the Fabric Network. nat(127) - IP Network Address Translation Manager vlanVnSeg(128) - Vlan based vn-segment is a simplified multi-tenancy solution in Vinci. This allows Vinci to support more than 4k tenants for the whole network but with limit(<4k) for each leaf node. bulkStat(129) - Bulk Stats Collection and Export feature is a solution to collect bulk/stats and export to NMS. This feature uses CM services to collect data and transfers raw and processed date to NMS. bbu(130) - BBU is a Battery Backup Unit support feature on Smart Grid platforms. vnSegment(131) - Multi-Tenancy and Virtual Network Segment(VN-Segment) allows the creation of virtual network segments to facilitate the creation and operation of virtual data centers. evb(132) - Edge Virtual Bridge feature is based on 802.1Qbg and defines the interaction between virtual switching environments in a hypervisor and the first-layer in a switching environment. ngMvpn(134) - Next Generation MVPN features. hmm(135) - Host Mobility Manager maintains local and 'remote interest' host database, detects and tracks host/VM movement. vxlan(136) - Virtual Extensible LAN feature is an encapsulation protocol for running an overlay network on existing Layer 3 infrastructure. mvrp(137) - MVRP feature is an industry standard vlan-pruning protocol. It helps in filtering unrequited traffic downstream. evmed(138) - EVMED feature allows network-admin to use EEM to monitor Application, Interface Statistics and TImer based events and schedule actions on occurance of those events nSegMgr(139) - Manage bridge domains as objects, exposing them by providing APIs to external virtualization servers such as VMware vCloud Director, Virtual Machine Manager Openstack Quantum and Horizon. vff(140) - Dynamic Forwarding Automation sol(141) - Serial over LAN provides a mechanism which enables the serial controller of a managed system to be redirected over an IPMI session using LAN packets. nxapi(143) - nxapi feature exposes CLIs that traditionally run on the switch to the outside of the switch through HTTP/HTTPs. itd(144) - With Intelligent Traffic Director(ITD), customer can deploy service appliances from any vendors with no Network/Topology change. vmTracker(145) - vmTracker tracks all the virtual machines in a given system. xosFeatureTest(146) - To test single instance feature. xosMIFeatureTest(147) - To test multi instance feature. nxschema(148) - Provide schema documentation for any XMLised command. mplsStatic(149) - Static LSP support for IPv4 and IPv6 next hops. imp(150) - IMP feature is used in OSPFv3 for IPSEC security. evc(151) - Ethernet Virtual Connection. ptp(152) - Precision Time protocol. bashShell(153) - Access Bourne-Again Shell. nxdb(154) - Native XML Database. ngoam(155) - Next generation OAM functionality. mld(156) - Multicast listener discovery protocol. evpn(157) - For the evpn feature. That box is evpn capable. smartChannel(158) - smartChannel is a layer 2 traffic redirection. openFlow(159) - OpenFlow is a SDN protocol that enables the SDN Controller to interact with the forwarding plane. mplsSegmentRouting(160) - This feature enables segment-routing over mpls. analytics(161) - Feature to support analytics module that facilitates Tetration analytics. ipp(162) - Interconnect Policy Provisioning feature to automate configuration of DCI switch via policy modeling objects notification. licenseSmart(163) - Smart Licensing is a way of licensing that simplifies the licensing experience across the enterprise and adds flexibility. pmn(164) - On the leaf, this feature manages the uplink bandwidth to spine for multiple multicast traffic streams so that no link is over-subscribed while sending traffic to or receiving traffic from the spine. dpt(165) - Programmatic way to configure packet tracing for a particular flow on a given switch. ngmvpn(166) - Next generation MVPN. dciTunnelInterop(167) - This feature enables interop between various tunnels. fabricTelemetry(168) - Feature for collecting analytics for TCP/CPU/IO. plb(169) - This feature provides the capability to do server and appliance load-balancing across a Programmable Fabric built with the Nexus Switches. vmis(170) - This would facilitate the identification of the virtual machines running on the host, which can be used for VM statistics collection, VM monitoring, Slow drain. ldbmgr(171) - To keep track of adjacency found in CDP, LLDP etc for higher level consumption. icam(172) - ICAM is a TCAM Analytics Feature, which gets all the information about the TCAM. catena(173) - Catena is a feature which aids in chaining of network appliances so that packets are redirected through multiple set of devices. licensePlr(174) - Permanent License Reservation is a set of capabilities that have been designed for highly secure environments where communications with outside environments is difficult to impossible. containerTracker(175) - To track containers from device which can be kubernetes, Docker etc. mka(176) - Feature mka enables support for the Macsec Key Agreement protocol which allows the device to discover MACsec peers, negotiates the keys used for MACsec. nxsdkMgr(177) - NXSDK Manager to manage third party services needing to interact with NXOS infra. poap(200) - Power-On Auto Provisioning. bench(211) - Benchmarking Tools. pnp(212) - Plug and Play. netconf(215) - Netconf Agent. restconf(216) - Restconf Agent. grpc(217) - gRPC Agent. slaTwamp(218) - Feature SLA TWAMP. mldx(219) - Feature MLD is used by IPv6 routers for discovering multicast listeners on a directly attached link. lispMs(220) - Locator/ID seperation protocol mapping system. srv6(221) - Feature Segment Routing over IPv6 dataplane. tem(225) - Feature Tunnel Encryption Manager. fpm(226) - Feature Fabric Performance Manager. telemetry(262) - Feature telemetry. sflow(264) - Feature SFLOW. hwTelemetry(265) - Feature Hardware Telemetry. elo(9875) - Feature ELO. ."


class CiscoOptionalFeatureSet(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("fcoe", 1),
          ("l2mp", 2),
          ("fex", 3),
          ("mpls", 4),
          ("fabric", 7),
          ("fcoenpv", 8))
    )

    if mibBuilder.loadTexts:
        description = "The optional feature Set in the sytem. fcoe(1) - Fabric Channel over Ethernet l2mp(2) - Layer 2 Multipathing fex(3) - Fabric Extender mpls(4) - Multiprotocol Label Switching fabric(7) - Fabric Feature-set fcoenpv(8) - FCoE NPV feature-set ."


class CiscoFeatureAction(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("noOp", 1),
          ("enable", 2),
          ("disable", 3),
          ("install", 4),
          ("uninstall", 5),
          ("allow", 6),
          ("disallow", 7))
    )

    if mibBuilder.loadTexts:
        description = "Action trigger for the feature. noOp(1) - No operation enable(2) - Enable the feature or feature set disable(3) - Disable the feature or feature set install(4) - Install the feature or feature set uninstall(5) - Uninstall the feature or feature set allow(6) - Allow the feature or feature set to be enabled disallow(7) - Do not allow the feature or feature set to be enabled ."


class CiscoFeatureStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("enabled", 2),
          ("disabled", 3),
          ("installed", 4),
          ("uninstalled", 5),
          ("enabledNotRunning", 6))
    )

    if mibBuilder.loadTexts:
        description = "Status of the feature or feature set. unknown(1) - Unknown status enabled(2) - Feature or feature set is operational and available disabled(3) - Feature or feature set is disabled and not available installed(4) - Feature or feature set is installed uninstalled(5) - Feature or feature set is uninstalled enabledNotRunning(6) - Feature enabled but operational status is not running. ."


class CiscoFeatureActionResult(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("actionSuccess", 2),
          ("actionFailed", 3),
          ("actionInProgress", 4))
    )

    if mibBuilder.loadTexts:
        description = "Result of the feature or feature set action. none(1) - No action triggered actionSuccess(2) - Execution of the action triggered is completed Successfully actionFailed(3) - Execution of the action failed actionInProgress(4) - Execution of the action triggered is in progress ."


# MIB Managed Objects in the order of their OIDs

_CiscoFeatureCtrlMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoFeatureCtrlMIBNotifs = _CiscoFeatureCtrlMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 0)
)
_CiscoFeatureCtrlMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFeatureCtrlMIBObjects = _CiscoFeatureCtrlMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1)
)
_CfcFeature_ObjectIdentity = ObjectIdentity
cfcFeature = _CfcFeature_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1)
)
_CfcFeatureCtrlTable_Object = MibTable
cfcFeatureCtrlTable = _CfcFeatureCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cfcFeatureCtrlTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlTable.setDescription("A table consisting of entries for all the features that can be optionally enabled/disabled in the system. This table provides administrative control and current operating state information of the feature. cfcFeatureCtrlTable object is superseded by cfcFeatureCtrl2Table.")
_CfcFeatureCtrlEntry_Object = MibTableRow
cfcFeatureCtrlEntry = _CfcFeatureCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1, 1)
)
cfcFeatureCtrlEntry.setIndexNames(
    (0, "CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlIndex"),
)
if mibBuilder.loadTexts:
    cfcFeatureCtrlEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlEntry.setDescription("An entry (conceptual row) in the 'cfcFeatureCtrlTable'. Each row represents an optional feature in the system. cfcFeatureCtrlEntry object is superseded by cfcFeatureCtrl2Entry.")
_CfcFeatureCtrlIndex_Type = CiscoOptionalFeature
_CfcFeatureCtrlIndex_Object = MibTableColumn
cfcFeatureCtrlIndex = _CfcFeatureCtrlIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1, 1, 1),
    _CfcFeatureCtrlIndex_Type()
)
cfcFeatureCtrlIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcFeatureCtrlIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlIndex.setDescription("A unique index representing the feature in this entry. cfcFeatureCtrlIndex object is superseded by cfcFeatureCtrlIndex2.")


class _CfcFeatureCtrlName_Type(SnmpAdminString):
    """Custom type cfcFeatureCtrlName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CfcFeatureCtrlName_Type.__name__ = "SnmpAdminString"
_CfcFeatureCtrlName_Object = MibTableColumn
cfcFeatureCtrlName = _CfcFeatureCtrlName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1, 1, 2),
    _CfcFeatureCtrlName_Type()
)
cfcFeatureCtrlName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlName.setDescription("A human readable unique string representing the name of this feature. cfcFeatureCtrlName object is superseded by cfcFeatureCtrlName2.")
_CfcFeatureCtrlAction_Type = CiscoFeatureAction
_CfcFeatureCtrlAction_Object = MibTableColumn
cfcFeatureCtrlAction = _CfcFeatureCtrlAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1, 1, 3),
    _CfcFeatureCtrlAction_Type()
)
cfcFeatureCtrlAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcFeatureCtrlAction.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlAction.setDescription("The action to be triggered for the feature. Setting the value of this object to a value other than 'enable' or 'disable' does not trigger any action for the feature and hence does not affect the value of corresponding instance of 'cfcFeatureCtrlLastAction'. Retrieving the value of this object via SNMP will always return 'noOp'. cfcFeatureCtrlAction object is superseded by cfcFeatureCtrlAction2.")
_CfcFeatureCtrlLastAction_Type = CiscoFeatureAction
_CfcFeatureCtrlLastAction_Object = MibTableColumn
cfcFeatureCtrlLastAction = _CfcFeatureCtrlLastAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1, 1, 4),
    _CfcFeatureCtrlLastAction_Type()
)
cfcFeatureCtrlLastAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastAction.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastAction.setDescription("The last action triggered for the feature. If no action has been triggered for the feature since the last reboot of the sytem, then retrieving the value of this object via SNMP will return 'noOp'. cfcFeatureCtrlLastAction object is superseded by cfcFeatureCtrlLastAction2.")
_CfcFeatureCtrlLastActionResult_Type = CiscoFeatureActionResult
_CfcFeatureCtrlLastActionResult_Object = MibTableColumn
cfcFeatureCtrlLastActionResult = _CfcFeatureCtrlLastActionResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1, 1, 5),
    _CfcFeatureCtrlLastActionResult_Type()
)
cfcFeatureCtrlLastActionResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastActionResult.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastActionResult.setDescription("The result of execution of last action (represented by value of 'cfcFeatureCtrlLastAction') for the feature. When the value of this object is 'actionInProgress', the value of the corresponding instance of 'cfcFeatureCtrlAction' can not be modified. cfcFeatureCtrlLastActionResult object is superseded by cfcFeatureCtrlLastActionResult2.")
_CfcFeatureCtrlLastFailureReason_Type = SnmpAdminString
_CfcFeatureCtrlLastFailureReason_Object = MibTableColumn
cfcFeatureCtrlLastFailureReason = _CfcFeatureCtrlLastFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1, 1, 6),
    _CfcFeatureCtrlLastFailureReason_Type()
)
cfcFeatureCtrlLastFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastFailureReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastFailureReason.setDescription("The failure reason description for the failed execution of last action triggered for the feature. If the corresponding instance of 'cfcFeatureCtrlLastActionResult' has the value 'actionFailed', then this object contains the reason as to why it failed. Otherwise, the value of this object is the zero-length string. cfcFeatureCtrlLastFailureReason object is superseded by cfcFeatureCtrlLastFailureReason2.")
_CfcFeatureCtrlOpStatus_Type = CiscoFeatureStatus
_CfcFeatureCtrlOpStatus_Object = MibTableColumn
cfcFeatureCtrlOpStatus = _CfcFeatureCtrlOpStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1, 1, 7),
    _CfcFeatureCtrlOpStatus_Type()
)
cfcFeatureCtrlOpStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlOpStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlOpStatus.setDescription("The current operating status of the feature. cfcFeatureCtrlOpStatus object is superseded by cfcFeatureCtrlOpStatus2.")
_CfcFeatureCtrlOpStatusReason_Type = SnmpAdminString
_CfcFeatureCtrlOpStatusReason_Object = MibTableColumn
cfcFeatureCtrlOpStatusReason = _CfcFeatureCtrlOpStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 1, 1, 8),
    _CfcFeatureCtrlOpStatusReason_Type()
)
cfcFeatureCtrlOpStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlOpStatusReason.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureCtrlOpStatusReason.setDescription("The reason description for the current operating status (represented by the value of corresponding instance of 'cfcFeatureCtrlOpStatus') of the feature. The reason for the current operating status of the feature could be other than explicit user triggered action on the feature. cfcFeatureCtrlOpStatusReason object is superseded by cfcFeatureCtrlOpStatusReason2.")
_CfcFeatureCtrl2Table_Object = MibTable
cfcFeatureCtrl2Table = _CfcFeatureCtrl2Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cfcFeatureCtrl2Table.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrl2Table.setDescription("A table consisting of entries for all the features that can be optionally enabled/disabled in the system. This table provides administrative control and current operating state information of the feature. This table deprecates cfcFeatureCtrlTable")
_CfcFeatureCtrl2Entry_Object = MibTableRow
cfcFeatureCtrl2Entry = _CfcFeatureCtrl2Entry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1)
)
cfcFeatureCtrl2Entry.setIndexNames(
    (0, "CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlIndex2"),
    (0, "CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlInstanceNum2"),
)
if mibBuilder.loadTexts:
    cfcFeatureCtrl2Entry.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrl2Entry.setDescription("An entry (conceptual row) in the 'cfcFeatureCtrl2Table'. Each row represents an optional feature in the system.")
_CfcFeatureCtrlIndex2_Type = CiscoOptionalFeature
_CfcFeatureCtrlIndex2_Object = MibTableColumn
cfcFeatureCtrlIndex2 = _CfcFeatureCtrlIndex2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 1),
    _CfcFeatureCtrlIndex2_Type()
)
cfcFeatureCtrlIndex2.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcFeatureCtrlIndex2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlIndex2.setDescription("A unique index representing the base feature id in this entry.")
_CfcFeatureCtrlInstanceNum2_Type = Unsigned32
_CfcFeatureCtrlInstanceNum2_Object = MibTableColumn
cfcFeatureCtrlInstanceNum2 = _CfcFeatureCtrlInstanceNum2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 2),
    _CfcFeatureCtrlInstanceNum2_Type()
)
cfcFeatureCtrlInstanceNum2.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcFeatureCtrlInstanceNum2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlInstanceNum2.setDescription("An index representing the feature instance number in this entry.")


class _CfcFeatureCtrlName2_Type(SnmpAdminString):
    """Custom type cfcFeatureCtrlName2 based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CfcFeatureCtrlName2_Type.__name__ = "SnmpAdminString"
_CfcFeatureCtrlName2_Object = MibTableColumn
cfcFeatureCtrlName2 = _CfcFeatureCtrlName2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 3),
    _CfcFeatureCtrlName2_Type()
)
cfcFeatureCtrlName2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlName2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlName2.setDescription("A human readable unique string representing the name of this feature.")
_CfcFeatureCtrlAction2_Type = CiscoFeatureAction
_CfcFeatureCtrlAction2_Object = MibTableColumn
cfcFeatureCtrlAction2 = _CfcFeatureCtrlAction2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 4),
    _CfcFeatureCtrlAction2_Type()
)
cfcFeatureCtrlAction2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcFeatureCtrlAction2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlAction2.setDescription("The action to be triggered for the feature. Setting the value of this object to a value other than 'enable' or 'disable' does not trigger any action for the feature and hence does not affect the value of corresponding instance of 'cfcFeatureCtrlLastAction2'. Retrieving the value of this object via SNMP will always return 'noOp'.")
_CfcFeatureCtrlLastAction2_Type = CiscoFeatureAction
_CfcFeatureCtrlLastAction2_Object = MibTableColumn
cfcFeatureCtrlLastAction2 = _CfcFeatureCtrlLastAction2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 5),
    _CfcFeatureCtrlLastAction2_Type()
)
cfcFeatureCtrlLastAction2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastAction2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastAction2.setDescription("The last action triggered for the feature. If no action has been triggered for the feature since the last reboot of the sytem, then retrieving the value of this object via SNMP will return 'noOp'.")
_CfcFeatureCtrlLastActionResult2_Type = CiscoFeatureActionResult
_CfcFeatureCtrlLastActionResult2_Object = MibTableColumn
cfcFeatureCtrlLastActionResult2 = _CfcFeatureCtrlLastActionResult2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 6),
    _CfcFeatureCtrlLastActionResult2_Type()
)
cfcFeatureCtrlLastActionResult2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastActionResult2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastActionResult2.setDescription("The result of execution of last action (represented by value of 'cfcFeatureCtrlLastAction2') for the feature. When the value of this object is 'actionInProgress', the value of the corresponding instance of 'cfcFeatureCtrlAction2' can not be modified.")
_CfcFeatureCtrlLastFailureReason2_Type = SnmpAdminString
_CfcFeatureCtrlLastFailureReason2_Object = MibTableColumn
cfcFeatureCtrlLastFailureReason2 = _CfcFeatureCtrlLastFailureReason2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 7),
    _CfcFeatureCtrlLastFailureReason2_Type()
)
cfcFeatureCtrlLastFailureReason2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastFailureReason2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlLastFailureReason2.setDescription("The failure reason description for the failed execution of last action triggered for the feature. If the corresponding instance of 'cfcFeatureCtrlLastActionResult2' has the value 'actionFailed', then this object contains the reason as to why it failed. Otherwise, the value of this object is the zero-length string.")
_CfcFeatureCtrlOpStatus2_Type = CiscoFeatureStatus
_CfcFeatureCtrlOpStatus2_Object = MibTableColumn
cfcFeatureCtrlOpStatus2 = _CfcFeatureCtrlOpStatus2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 8),
    _CfcFeatureCtrlOpStatus2_Type()
)
cfcFeatureCtrlOpStatus2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlOpStatus2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlOpStatus2.setDescription("The current operating status of the feature.")
_CfcFeatureCtrlOpStatusReason2_Type = SnmpAdminString
_CfcFeatureCtrlOpStatusReason2_Object = MibTableColumn
cfcFeatureCtrlOpStatusReason2 = _CfcFeatureCtrlOpStatusReason2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 9),
    _CfcFeatureCtrlOpStatusReason2_Type()
)
cfcFeatureCtrlOpStatusReason2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureCtrlOpStatusReason2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlOpStatusReason2.setDescription("The reason description for the current operating status (represented by the value of corresponding instance of 'cfcFeatureCtrlOpStatus2') of the feature. The reason for the current operating status of the feature could be other than explicit user triggered action on the feature.")


class _CfcFeatureCtrlTag2_Type(SnmpAdminString):
    """Custom type cfcFeatureCtrlTag2 based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfcFeatureCtrlTag2_Type.__name__ = "SnmpAdminString"
_CfcFeatureCtrlTag2_Object = MibTableColumn
cfcFeatureCtrlTag2 = _CfcFeatureCtrlTag2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 2, 1, 10),
    _CfcFeatureCtrlTag2_Type()
)
cfcFeatureCtrlTag2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcFeatureCtrlTag2.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureCtrlTag2.setDescription("A human readable unique string identifying a given instance of a multiple instance feature.")
_CfcFeatureSetTable_Object = MibTable
cfcFeatureSetTable = _CfcFeatureSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cfcFeatureSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetTable.setDescription("This table lists all of feature sets that are supported by the system. The number of feature sets supported is determined by the system. The system creates a row in the cfcFeatureSetTable when it detects a feature set that supports the type of global control described by this MIB module.")
_CfcFeatureSetEntry_Object = MibTableRow
cfcFeatureSetEntry = _CfcFeatureSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3, 1)
)
cfcFeatureSetEntry.setIndexNames(
    (0, "CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetIndex"),
)
if mibBuilder.loadTexts:
    cfcFeatureSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetEntry.setDescription("An entry containing management information for a feature set.")
_CfcFeatureSetIndex_Type = CiscoOptionalFeatureSet
_CfcFeatureSetIndex_Object = MibTableColumn
cfcFeatureSetIndex = _CfcFeatureSetIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3, 1, 1),
    _CfcFeatureSetIndex_Type()
)
cfcFeatureSetIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcFeatureSetIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetIndex.setDescription("A unique index representing the feature set in this entry.")
_CfcFeatureSetName_Type = SnmpAdminString
_CfcFeatureSetName_Object = MibTableColumn
cfcFeatureSetName = _CfcFeatureSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3, 1, 2),
    _CfcFeatureSetName_Type()
)
cfcFeatureSetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureSetName.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetName.setDescription("This object indicates the name of a feature set such as fcoe and fex.")
_CfcFeatureSetAction_Type = CiscoFeatureAction
_CfcFeatureSetAction_Object = MibTableColumn
cfcFeatureSetAction = _CfcFeatureSetAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3, 1, 3),
    _CfcFeatureSetAction_Type()
)
cfcFeatureSetAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcFeatureSetAction.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetAction.setDescription("This object specifies an action for the system to execute against the corresponding feature set.")
_CfcFeatureSetLastAction_Type = CiscoFeatureAction
_CfcFeatureSetLastAction_Object = MibTableColumn
cfcFeatureSetLastAction = _CfcFeatureSetLastAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3, 1, 4),
    _CfcFeatureSetLastAction_Type()
)
cfcFeatureSetLastAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureSetLastAction.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetLastAction.setDescription("This object indicates the last action triggered for the feature set. If no action has been triggered for the feature set since the last reboot of the sytem, then retrieving the value of this object via SNMP will return 'noOp'.")
_CfcFeatureSetLastActionResult_Type = CiscoFeatureActionResult
_CfcFeatureSetLastActionResult_Object = MibTableColumn
cfcFeatureSetLastActionResult = _CfcFeatureSetLastActionResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3, 1, 5),
    _CfcFeatureSetLastActionResult_Type()
)
cfcFeatureSetLastActionResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureSetLastActionResult.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetLastActionResult.setDescription("This object indicates the result of the last action that was applied to the feature set.")
_CfcFeatureSetLastFailureReason_Type = SnmpAdminString
_CfcFeatureSetLastFailureReason_Object = MibTableColumn
cfcFeatureSetLastFailureReason = _CfcFeatureSetLastFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3, 1, 6),
    _CfcFeatureSetLastFailureReason_Type()
)
cfcFeatureSetLastFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureSetLastFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetLastFailureReason.setDescription("This object indicates the failure code of the last action that was applied to the feature set.")
_CfcFeatureSetOpStatus_Type = CiscoFeatureStatus
_CfcFeatureSetOpStatus_Object = MibTableColumn
cfcFeatureSetOpStatus = _CfcFeatureSetOpStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3, 1, 7),
    _CfcFeatureSetOpStatus_Type()
)
cfcFeatureSetOpStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureSetOpStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetOpStatus.setDescription("This object indicates the current status of the feature set.")
_CfcFeatureSetOpStatusReason_Type = SnmpAdminString
_CfcFeatureSetOpStatusReason_Object = MibTableColumn
cfcFeatureSetOpStatusReason = _CfcFeatureSetOpStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 1, 3, 1, 8),
    _CfcFeatureSetOpStatusReason_Type()
)
cfcFeatureSetOpStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFeatureSetOpStatusReason.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetOpStatusReason.setDescription("This object indicates the reason of the current status of the feature set.")
_CfcNotifControl_ObjectIdentity = ObjectIdentity
cfcNotifControl = _CfcNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 2)
)


class _CfcFeatureSetNotifEnable_Type(TruthValue):
    """Custom type cfcFeatureSetNotifEnable based on TruthValue"""
    defaultValue = 2


_CfcFeatureSetNotifEnable_Type.__name__ = "TruthValue"
_CfcFeatureSetNotifEnable_Object = MibScalar
cfcFeatureSetNotifEnable = _CfcFeatureSetNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 1, 2, 1),
    _CfcFeatureSetNotifEnable_Type()
)
cfcFeatureSetNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfcFeatureSetNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetNotifEnable.setDescription("This object specifies whether a notification is generated when a feature set status changes.")
_CiscoFeatureCtrlMIBConformance_ObjectIdentity = ObjectIdentity
ciscoFeatureCtrlMIBConformance = _CiscoFeatureCtrlMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2)
)
_CiscoFeatureCtrlMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoFeatureCtrlMIBCompliances = _CiscoFeatureCtrlMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 1)
)
_CiscoFeatureCtrlMIBGroups_ObjectIdentity = ObjectIdentity
ciscoFeatureCtrlMIBGroups = _CiscoFeatureCtrlMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 2)
)

# Managed Objects groups

cfcFeatureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 2, 1)
)
cfcFeatureGroup.setObjects(
      *(("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlName"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlAction"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlLastAction"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlLastActionResult"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlLastFailureReason"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlOpStatus"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlOpStatusReason"))
)
if mibBuilder.loadTexts:
    cfcFeatureGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfcFeatureGroup.setDescription("A collection of objects for controlling the features in the system. cfcFeatureGroup object is superseded by cfcFeatureGroupRev.")

cfcFeatureGroupRev = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 2, 3)
)
cfcFeatureGroupRev.setObjects(
      *(("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlName2"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlTag2"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlAction2"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlLastAction2"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlLastActionResult2"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlLastFailureReason2"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlOpStatus2"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlOpStatusReason2"))
)
if mibBuilder.loadTexts:
    cfcFeatureGroupRev.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureGroupRev.setDescription("A collection of objects for controlling the features in the system. This group deprecates cfcFeatureGroup.")

cfcFeatureSetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 2, 5)
)
cfcFeatureSetGroup.setObjects(
      *(("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetName"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetAction"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetLastAction"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetLastActionResult"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetLastFailureReason"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetOpStatus"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetOpStatusReason"))
)
if mibBuilder.loadTexts:
    cfcFeatureSetGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetGroup.setDescription("A collection of objects for controlling a feature set in the system.")

cfcFeatureSetNotificationCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 2, 6)
)
cfcFeatureSetNotificationCtrlGroup.setObjects(
    ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetNotifEnable")
)
if mibBuilder.loadTexts:
    cfcFeatureSetNotificationCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcFeatureSetNotificationCtrlGroup.setDescription("This group of objects controls the sending of notifications defined in this MIB module.")


# Notification objects

ciscoFeatureOpStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 0, 1)
)
ciscoFeatureOpStatusChange.setObjects(
    ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlOpStatus")
)
if mibBuilder.loadTexts:
    ciscoFeatureOpStatusChange.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFeatureOpStatusChange.setDescription("Notification to indicate that the operational state of this feature has changed. The 'cfcFeatureCtrlOpStatus' indicates the new state of the feature. ciscoFeatureOpStatusChange object is superseded by ciscoFeatOpStatusChange.")

ciscoFeatOpStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 0, 2)
)
ciscoFeatOpStatusChange.setObjects(
    ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureCtrlOpStatus2")
)
if mibBuilder.loadTexts:
    ciscoFeatOpStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFeatOpStatusChange.setDescription("Notification to indicate that the operational state of this feature has changed. The 'cfcFeatureCtrlOpStatus2' indicates the new state of the feature. This notification deprecates ciscoFeatureOpStatusChange.")

ciscoFeatureSetOpStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 0, 3)
)
ciscoFeatureSetOpStatusChange.setObjects(
    ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetOpStatus")
)
if mibBuilder.loadTexts:
    ciscoFeatureSetOpStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFeatureSetOpStatusChange.setDescription("This notification indicates that the state of this feature set has changed. The 'cfcFeatureSetOpStatus' indicates the new state of the feature set.")


# Notifications groups

cfcNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 2, 2)
)
cfcNotificationGroup.setObjects(
    ("CISCO-FEATURE-CONTROL-MIB", "ciscoFeatureOpStatusChange")
)
if mibBuilder.loadTexts:
    cfcNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cfcNotificationGroup.setDescription("A collection of notifications to monitor state of the features. cfcNotificationGroup object is superseded by cfcNotificationGroupRev.")

cfcNotificationGroupRev = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 2, 4)
)
cfcNotificationGroupRev.setObjects(
    ("CISCO-FEATURE-CONTROL-MIB", "ciscoFeatOpStatusChange")
)
if mibBuilder.loadTexts:
    cfcNotificationGroupRev.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfcNotificationGroupRev.setDescription("A collection of notifications to monitor state of the features.")

cfcFeatureSetNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 2, 7)
)
cfcFeatureSetNotificationGroup.setObjects(
    ("CISCO-FEATURE-CONTROL-MIB", "ciscoFeatureSetOpStatusChange")
)
if mibBuilder.loadTexts:
    cfcFeatureSetNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfcFeatureSetNotificationGroup.setDescription("A collection of notifications to monitor state of a feature set.")


# Agent capabilities


# Module compliance

ciscoFeatureCtrlMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 1, 1)
)
ciscoFeatureCtrlMIBCompliance.setObjects(
      *(("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureGroup"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoFeatureCtrlMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFeatureCtrlMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-FEATURE-CONTROL-MIB.")

ciscoFeatureCtrlMIBComplianceRev = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 1, 2)
)
ciscoFeatureCtrlMIBComplianceRev.setObjects(
      *(("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureGroupRev"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcNotificationGroupRev"))
)
if mibBuilder.loadTexts:
    ciscoFeatureCtrlMIBComplianceRev.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoFeatureCtrlMIBComplianceRev.setDescription("The compliance statement for entities which implement the CISCO-FEATURE-CONTROL-MIB. This compliance deprecates ciscoFeatureCtrlMIBCompliance.")

ciscoFeatureSetCtrlMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 377, 2, 1, 3)
)
ciscoFeatureSetCtrlMIBComplianceRev1.setObjects(
      *(("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetGroup"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetNotificationCtrlGroup"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureSetNotificationGroup"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcFeatureGroupRev"),
        ("CISCO-FEATURE-CONTROL-MIB", "cfcNotificationGroupRev"))
)
if mibBuilder.loadTexts:
    ciscoFeatureSetCtrlMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFeatureSetCtrlMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-FEATURE-CONTROL-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FEATURE-CONTROL-MIB",
    **{"CiscoOptionalFeature": CiscoOptionalFeature,
       "CiscoOptionalFeatureSet": CiscoOptionalFeatureSet,
       "CiscoFeatureAction": CiscoFeatureAction,
       "CiscoFeatureStatus": CiscoFeatureStatus,
       "CiscoFeatureActionResult": CiscoFeatureActionResult,
       "ciscoFeatureCtrlMIB": ciscoFeatureCtrlMIB,
       "ciscoFeatureCtrlMIBNotifs": ciscoFeatureCtrlMIBNotifs,
       "ciscoFeatureOpStatusChange": ciscoFeatureOpStatusChange,
       "ciscoFeatOpStatusChange": ciscoFeatOpStatusChange,
       "ciscoFeatureSetOpStatusChange": ciscoFeatureSetOpStatusChange,
       "ciscoFeatureCtrlMIBObjects": ciscoFeatureCtrlMIBObjects,
       "cfcFeature": cfcFeature,
       "cfcFeatureCtrlTable": cfcFeatureCtrlTable,
       "cfcFeatureCtrlEntry": cfcFeatureCtrlEntry,
       "cfcFeatureCtrlIndex": cfcFeatureCtrlIndex,
       "cfcFeatureCtrlName": cfcFeatureCtrlName,
       "cfcFeatureCtrlAction": cfcFeatureCtrlAction,
       "cfcFeatureCtrlLastAction": cfcFeatureCtrlLastAction,
       "cfcFeatureCtrlLastActionResult": cfcFeatureCtrlLastActionResult,
       "cfcFeatureCtrlLastFailureReason": cfcFeatureCtrlLastFailureReason,
       "cfcFeatureCtrlOpStatus": cfcFeatureCtrlOpStatus,
       "cfcFeatureCtrlOpStatusReason": cfcFeatureCtrlOpStatusReason,
       "cfcFeatureCtrl2Table": cfcFeatureCtrl2Table,
       "cfcFeatureCtrl2Entry": cfcFeatureCtrl2Entry,
       "cfcFeatureCtrlIndex2": cfcFeatureCtrlIndex2,
       "cfcFeatureCtrlInstanceNum2": cfcFeatureCtrlInstanceNum2,
       "cfcFeatureCtrlName2": cfcFeatureCtrlName2,
       "cfcFeatureCtrlAction2": cfcFeatureCtrlAction2,
       "cfcFeatureCtrlLastAction2": cfcFeatureCtrlLastAction2,
       "cfcFeatureCtrlLastActionResult2": cfcFeatureCtrlLastActionResult2,
       "cfcFeatureCtrlLastFailureReason2": cfcFeatureCtrlLastFailureReason2,
       "cfcFeatureCtrlOpStatus2": cfcFeatureCtrlOpStatus2,
       "cfcFeatureCtrlOpStatusReason2": cfcFeatureCtrlOpStatusReason2,
       "cfcFeatureCtrlTag2": cfcFeatureCtrlTag2,
       "cfcFeatureSetTable": cfcFeatureSetTable,
       "cfcFeatureSetEntry": cfcFeatureSetEntry,
       "cfcFeatureSetIndex": cfcFeatureSetIndex,
       "cfcFeatureSetName": cfcFeatureSetName,
       "cfcFeatureSetAction": cfcFeatureSetAction,
       "cfcFeatureSetLastAction": cfcFeatureSetLastAction,
       "cfcFeatureSetLastActionResult": cfcFeatureSetLastActionResult,
       "cfcFeatureSetLastFailureReason": cfcFeatureSetLastFailureReason,
       "cfcFeatureSetOpStatus": cfcFeatureSetOpStatus,
       "cfcFeatureSetOpStatusReason": cfcFeatureSetOpStatusReason,
       "cfcNotifControl": cfcNotifControl,
       "cfcFeatureSetNotifEnable": cfcFeatureSetNotifEnable,
       "ciscoFeatureCtrlMIBConformance": ciscoFeatureCtrlMIBConformance,
       "ciscoFeatureCtrlMIBCompliances": ciscoFeatureCtrlMIBCompliances,
       "ciscoFeatureCtrlMIBCompliance": ciscoFeatureCtrlMIBCompliance,
       "ciscoFeatureCtrlMIBComplianceRev": ciscoFeatureCtrlMIBComplianceRev,
       "ciscoFeatureSetCtrlMIBComplianceRev1": ciscoFeatureSetCtrlMIBComplianceRev1,
       "ciscoFeatureCtrlMIBGroups": ciscoFeatureCtrlMIBGroups,
       "cfcFeatureGroup": cfcFeatureGroup,
       "cfcNotificationGroup": cfcNotificationGroup,
       "cfcFeatureGroupRev": cfcFeatureGroupRev,
       "cfcNotificationGroupRev": cfcNotificationGroupRev,
       "cfcFeatureSetGroup": cfcFeatureSetGroup,
       "cfcFeatureSetNotificationCtrlGroup": cfcFeatureSetNotificationCtrlGroup,
       "cfcFeatureSetNotificationGroup": cfcFeatureSetNotificationGroup}
)
