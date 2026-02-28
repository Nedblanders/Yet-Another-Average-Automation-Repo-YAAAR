# SNMP MIB module (CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:12:49 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TimeInterval) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval")


# MODULE-IDENTITY

ciscoDot11CsMgrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228)
)
if mibBuilder.loadTexts:
    ciscoDot11CsMgrMIB.setRevisions(
        ("2003-11-02 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDot11CsMgrMIB.setLastUpdated("200311020000Z")
if mibBuilder.loadTexts:
    ciscoDot11CsMgrMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoDot11CsMgrMIB.setContactInfo(" Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoDot11CsMgrMIB.setDescription("This MIB is intended to be implemented on IEEE 802.11 Wireless LAN management devices for Access Points and Wireless Bridges participating in the context management process and making use of the services provided by entities offering WDS and WNS. This MIB allows NMS to access individual configuration of wireless stations through the SNMP agent at the management device, i.e. WSA. The term '802.11 station' or 'wireless station' refers to one of the Access Point or Wireless Bridge throughout the MIB unless stated otherwise. The hierarchy of the devices offering the wireless domain and network services looks like the following. += = = = + | | | WNS | (Campus level) | | += = = = + / \\ / \\ / \\ / \\ \\/ \\/ += = =+ += = =+ | | | | | WNS | | WNS | | | | | += = =+ += = =+ / \\ \\ / \\ \\ / \\ \\ / \\ \\ \\/ \\/ \\/ +=====+ +=====+ +-----+ +=====+ | | | | | | | | | WDS | | WDS | | WSA | | WDS | ( Subnet | | | | | | | | level- +=====+ +=====+ +-----+ +=====+ Single / \\ \\ :: :: \\ broadcast / \\ \\ :: :: \\ domain ) / \\ \\ :: :: \\ / \\ \\ :: :: \\ / \\ \\ :: :: \\ \\/ \\/ \\/ :: :: \\/ +~-~-~+ +~-~-~+ +~-~-~+ +~-~-~+ + + + + + + + + + AP + + AP + + AP + + AP + + + + + + + + + +~-~-~+ +~-~-~+ +~-~-~+ +~-~-~+ .. . . . . . . . . . . . . . . . . . . . . . . . \\/ \\/ \\/ \\/ \\/ +.....+ +.....+ +-.-.-.+ +~-~-~+ +......+ + + + + + + + + + + + MN + + MN + + WGB + + AP + + MN + + + + + + + + + + + +.....+ +.....+ +-.-.-.+ +~-~-~+ +......+ . . . . . . . . . . . . \\/ \\/ \\/ ++++++++ +......+ +......+ + + + + + + + EN + + MN + + MN + + + + + + + ++++++++ +......+ +......+ The diagram above depicts the overall campus network hierarchy and the services being offered at various levels in the hierarchy. Here, authentication services for infrastructure nodes are offered by the root node, the node providing WNS at the topmost (Campus) level. This node spans an enterprise campus that resides in a geographic location. In this case, an 802.11 station performs initial authentication with the topmost WNS entity. It also gets the keys needed for secure context transfer by communication with that entity. WNS are offered at various levels as shown in the hierarchy to achieve scalability. WNS at the subsequent levels other than the root level include authentication services for MNs and are typically confined to a single building. At the broadcast domain level, the WDS includes authentication and registration services for the APs. An AP provides proxy authentication and registration services for the MNs. The APs that connect to parent APs through the wireless interface ( as shown by the dotted lines ) are Repeater-APs. The WGBs are managed in the same manner as the MNs. However, the Ethernet Nodes ( EN ) that are connected to the WGB won't be served as part of the WDS. GLOSSARY Access Point ( AP ) Any entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. Wireless Bridge An 802.11 entity that provides wireless connectivity between two wired LAN segments and is used in point- to-point or point-to-multipoint configurations. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. WorkGroup Bridge ( WGB ) A work-group bridge is a non-STP AP with an 802.11 primary port and a secondary Ethernet port that provides access to a non-STP secondary Ethernet LAN segment. STP refers to the IEEE 802.1D Spanning Tree Protocol. An 'STP AP' executes the 802.1D STP and the 802.1D STP is operated on an 'STP link'. A 'non-STP AP' does not execute the 802.1D STP. Repeater-AP A repeater is a 'wireless AP' that is attached to a parent AP on an 802.11 primary port. The Ethernet port is disabled in a Repeater-AP. Infrastructure Node ( IN ) This term refers to Access Points, Wireless Bridges and those devices that implement and offer WNS and WDS as shown in the network hierarchy. Ethernet Node ( EN ) The node that gets the uplink to the Wireless AP via the WGB. This node connects to the WGB through its primary Ethernet port. Context The mobility context for an MN includes its current mobility bindings with the APs, IP/802 address bindings, cached configuration parameters, QoS state, IP group membership, authentication state, accounting statistics, and other dynamically derived protocol state information. Wireless Domain Services The set of services being offered at a particular broadcast domain that may be an IP subnet or a particular VLAN. The services include the following. 1. MN security credential caching to provide seamless, secure intra-subnet roaming. 2. Authenticated context transfer for roaming client within the subnet. Since, by definition, the WDS are bound to one subnet ( broadcast domain ), if implemented in a device spanning multiple subnets, the implementation should take care to provide separate set of services for each of the subnets. Wireless Network Services The set of services that can be visualized as being offered at various levels other than the lowest (subnet) level of a hierarchical campus network. At the topmost level, infrastructure authentication services for all the devices in the network that provide WNS and WDS are offered. In case if WNS are not distributed at several levels as shown in the hierarchy above and is confined to be offered only at a single topmost level, the services offered also include authentication services for the MNs. WNS Entity The logical entity that resides in an infrastructure node and offers WNS to the descendants of that infrastructure node in the wireless services hierarchy. WDS Entity The logical entity that resides in an infrastructure node and offers WDS to the descendants of that infrastructure node in the wireless services hierarchy. WS Entity Refers to one of WNS / WDS Entities. Parent Node The entity that immediately precedes an infrastructure node in the hierarchy. For mobile nodes, the parent APs provide proxy wireless services by talking to their immediate parent entities providing WDS. Root Node The entity that is at the highest level in the network hierarchy. The root node acts as the IN Authenticator for the infrastructure nodes. In case if WNS are not distributed, the root node also acts as the Mobile Node Authenticator ( See description below ). Descendant A node that is in the sub-tree of the campus hierarchy tree rooted at the node providing WNS at the campus level. Infrastructure Node ( IN ) Authenticator The logical entity that communicates with the AAA server and provides authentication services for the infrastructure nodes. Details of the IN Authenticator has to be configured in the device providing WDS manually. The AP learns about the IN Authenticator automatically upon registering with its immediate parent. The WDS also includes MN authentication services if the entity providing WDS is at the topmost level in the hierarchy. Mobile Node ( MN ) Authenticator The logical entity that communicates with the AAA server and provides authentication services for mobile nodes. An infrastructure node learns the whereabouts of the MN Authenticator from the root node. Wireless Network Manager ( WNM ) The network management system that manages the entire hierarchy of devices providing WNS and WDS. Advertisement The process by which the Access Points identify their parent entities providing WDS. APs listen to the advertisements of the WDS entities and gets registered with one of those entities to facilitate secured context transfer. WLCCP Wireless LAN Context Control Protocol. Used to establish and manage the network topology and securely manage the 'operational context' for mobile stations in a campus network. WSA Wireless Switch Architecture. A layer II switch which is capable of manage directly and indirectly attached 802.11 stations within a subnet. AAA Authentication, Authorization, Accounting The method by which users are authenticated, authorized and tracked to gain access and move about inside a network. A node will request network access through an appropriate protocol to an authentication server that provides protocols and services for providing authentication, authorization and session accounting. Service Set Identifier ( SSID ) 802.11 Service Set Identifier. An SSID identifies a set of mobile nodes grouped into a logical 'service set' and the APs that provide access for the service set. Wireless services at subnet level ================================= +========+ | | | WDS | ( Subnet level - Broadcast | | domain ) +========+ / \\ / \\ / \\ / \\ / \\ \\/ \\/ +~-~-~+ +~-~-~+ + + + + + AP + + AP + + + + + +~-~-~+ +~-~-~+ . . . . . . . . . . . . . . . . . . \\/ \\/ \\/ +......+ +-.-.-.+ +~-~-~-+ + + + + + + + MN + + WGB + + AP + + + + + + + +......+ +-.-.-.+ +~-~-~-+ The above diagram depicts how wireless services are being offered in a network rooted at the device implementing WDS. In such a network, the WDS entity provides authentication services to both the infrastructure and mobile nodes. An 802.11 station in this hierarchy mentioned above performs the following. 1) Provides proxy authentication and registration services to the MNs, WGBs and repeater-APs. The station forwards all the authentication and registration requests of its clients to its parent node offering WDS and acting as the IN Authenticator to enable the authentication and registration of its clients. 2) Participates in the election process to elect the node that will provide WDS for a particular broadcast domain.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Cdot11CsModuleIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary value which uniquely identifies the physical module. The value should be a small positive integer; index values for different physical modules are not necessarily contiguous."


# MIB Managed Objects in the order of their OIDs

_CiscoDot11CsMgrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDot11CsMgrMIBObjects = _CiscoDot11CsMgrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1)
)
_CiscoDot11CsMgrClientConfig_ObjectIdentity = ObjectIdentity
ciscoDot11CsMgrClientConfig = _CiscoDot11CsMgrClientConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1)
)
_CDot11CsMgrClientTable_Object = MibTable
cDot11CsMgrClientTable = _CDot11CsMgrClientTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cDot11CsMgrClientTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClientTable.setDescription("This table contains the list of 802.11 client stations currently managed by this device on the device interfaces. This manager device may or may not be one of the WDS entities in the network. This table is not applicable on any 802.11 wireless station that implements and supports the CISCO-CONTEXT-SERVICES-CLIENT-MIB. Rows are created internally by the agent when 802.11 stations are attached to it.")
_CDot11CsMgrClientEntry_Object = MibTableRow
cDot11CsMgrClientEntry = _CDot11CsMgrClientEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1, 1)
)
cDot11CsMgrClientEntry.setIndexNames(
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB", "cDot11CsMgrClntModuleIndex"),
)
if mibBuilder.loadTexts:
    cDot11CsMgrClientEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClientEntry.setDescription("An entry represents a 802.11 station entity currently attached and managed by this manager device. It includes information about the WDS currently associated with the station.")
_CDot11CsMgrClntModuleIndex_Type = Cdot11CsModuleIndex
_CDot11CsMgrClntModuleIndex_Object = MibTableColumn
cDot11CsMgrClntModuleIndex = _CDot11CsMgrClntModuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1, 1, 1),
    _CDot11CsMgrClntModuleIndex_Type()
)
cDot11CsMgrClntModuleIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11CsMgrClntModuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClntModuleIndex.setDescription("This is the 802.11 wireless station module ID assigned by this context services manager device.")
_CDot11CsMgrClntAddressType_Type = InetAddressType
_CDot11CsMgrClntAddressType_Object = MibTableColumn
cDot11CsMgrClntAddressType = _CDot11CsMgrClntAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1, 1, 2),
    _CDot11CsMgrClntAddressType_Type()
)
cDot11CsMgrClntAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11CsMgrClntAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClntAddressType.setReference("CISCO-DOT11-CONTEXT-SERVICES-CLIENT-MIB, object cDot11CscAddressType")
if mibBuilder.loadTexts:
    cDot11CsMgrClntAddressType.setDescription("Represents the type of addresses stored in the objects cDot11CsMgrClntParentWdsAddr, cDot11CsMgrClntRootNodeAddr and cDot11CsMgrClntMnAuthenAddr.")
_CDot11CsMgrClntParentWdsAddr_Type = InetAddress
_CDot11CsMgrClntParentWdsAddr_Object = MibTableColumn
cDot11CsMgrClntParentWdsAddr = _CDot11CsMgrClntParentWdsAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1, 1, 3),
    _CDot11CsMgrClntParentWdsAddr_Type()
)
cDot11CsMgrClntParentWdsAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11CsMgrClntParentWdsAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClntParentWdsAddr.setReference("CISCO-DOT11-CONTEXT-SERVICES-CLIENT-MIB, object cDot11CscParentWdsAddress")
if mibBuilder.loadTexts:
    cDot11CsMgrClntParentWdsAddr.setDescription("The address of the parent WDS entity the 802.11 station is currently registered with. The type of InetAddress supported by this object is determined by the cDot11CsMgrClntAddressType object. If cDot11CsMgrClntOperMode equals 'distributed', the value returned is 0.0.0.0 to indicate that either the client node is not registered with a WDS entity or that no parent WDS entity existed when the query was made.")
_CDot11CsMgrClntRootNodeAddr_Type = InetAddress
_CDot11CsMgrClntRootNodeAddr_Object = MibTableColumn
cDot11CsMgrClntRootNodeAddr = _CDot11CsMgrClntRootNodeAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1, 1, 4),
    _CDot11CsMgrClntRootNodeAddr_Type()
)
cDot11CsMgrClntRootNodeAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11CsMgrClntRootNodeAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClntRootNodeAddr.setReference("CISCO-DOT11-CONTEXT-SERVICES-CLIENT-MIB, object cDot11CscRootNodeAddress")
if mibBuilder.loadTexts:
    cDot11CsMgrClntRootNodeAddr.setDescription("The address of the root node the 802.11 station gets authenticated with. The type of InetAddress supported by this object is determined by the cDot11CsMgrClntAddressType object. If the parent WDS entity acts as the root node, this object returns the address of the parent WDS entity. If the hierarchy contains a campus level WNS entity, this object returns the address of that WNS entity.")
_CDot11CsMgrClntMnAuthenAddr_Type = InetAddress
_CDot11CsMgrClntMnAuthenAddr_Object = MibTableColumn
cDot11CsMgrClntMnAuthenAddr = _CDot11CsMgrClntMnAuthenAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1, 1, 5),
    _CDot11CsMgrClntMnAuthenAddr_Type()
)
cDot11CsMgrClntMnAuthenAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11CsMgrClntMnAuthenAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClntMnAuthenAddr.setReference("CISCO-DOT11-CONTEXT-SERVICES-CLIENT-MIB, object cDot11CscMnAuthenticatorAddress")
if mibBuilder.loadTexts:
    cDot11CsMgrClntMnAuthenAddr.setDescription("The address of the Mobile Node Authenticator to which the 802.11 station forwards authentication requests of the mobile nodes attempting to associate with it. The type of InetAddress supported by this object is determined by the cDot11CsMgrClntAddressType object. If the parent WDS entity acts as the root node, so that no WNS entity is present in the network hierarchy, this object returns the address of the parent WDS entity. If the parent WDS entity has the root WNS entity as its immediate parent, this object returns the address of the root WNS entity. If the WDS entity has a WNS entity, that is not the root node, as its immediate parent, this object returns the address of that WNS entity.")


class _CDot11CsMgrClntOperMode_Type(Integer32):
    """Custom type cDot11CsMgrClntOperMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("infrastructure", 1),
          ("distributed", 2))
    )


_CDot11CsMgrClntOperMode_Type.__name__ = "Integer32"
_CDot11CsMgrClntOperMode_Object = MibTableColumn
cDot11CsMgrClntOperMode = _CDot11CsMgrClntOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1, 1, 6),
    _CDot11CsMgrClntOperMode_Type()
)
cDot11CsMgrClntOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11CsMgrClntOperMode.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClntOperMode.setReference("CISCO-DOT11-CONTEXT-SERVICES-CLIENT-MIB, object cDot11CscOperMode")
if mibBuilder.loadTexts:
    cDot11CsMgrClntOperMode.setDescription("The current mode of operation of the 802.11 station. The semantics for this object are as follows. infrastructure - An 802.11 station operates in the 'infrastructure' mode if it discovers a WDS entity through advertisement messages and registers with it. distributed - If the 802.11 station couldn't discover a WDS entity or has lost contact with the its parent WDS entity, then the station operates in the 'distributed' mode. However, the station listens for the advertisement messages from the WDS entity in the background to get back to the 'infrastructure' mode.")
_CDot11CsMgrClntRegistLifeTime_Type = TimeInterval
_CDot11CsMgrClntRegistLifeTime_Object = MibTableColumn
cDot11CsMgrClntRegistLifeTime = _CDot11CsMgrClntRegistLifeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1, 1, 7),
    _CDot11CsMgrClntRegistLifeTime_Type()
)
cDot11CsMgrClntRegistLifeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11CsMgrClntRegistLifeTime.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClntRegistLifeTime.setReference("CISCO-DOT11-CONTEXT-SERVICES-CLIENT-MIB, object cDot11CscRegistrationLifeTime")
if mibBuilder.loadTexts:
    cDot11CsMgrClntRegistLifeTime.setDescription("The maximum time after which the registration of the 802.11 station with its parent WDS entity expires.")
_CDot11CsMgrClntStateTransitions_Type = Counter32
_CDot11CsMgrClntStateTransitions_Object = MibTableColumn
cDot11CsMgrClntStateTransitions = _CDot11CsMgrClntStateTransitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 1, 1, 1, 1, 8),
    _CDot11CsMgrClntStateTransitions_Type()
)
cDot11CsMgrClntStateTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11CsMgrClntStateTransitions.setStatus("current")
if mibBuilder.loadTexts:
    cDot11CsMgrClntStateTransitions.setReference("CISCO-DOT11-CONTEXT-SERVICES-CLIENT-MIB, object cDot11CscStateTransitions")
if mibBuilder.loadTexts:
    cDot11CsMgrClntStateTransitions.setDescription("This object counts the number of times the 802.11 station has transitioned between the infrastructure and distributed modes since the last reboot.")
_CiscoDot11CsMgrMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDot11CsMgrMIBConformance = _CiscoDot11CsMgrMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 2)
)
_CiscoDot11CsMgrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDot11CsMgrMIBCompliances = _CiscoDot11CsMgrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 2, 1)
)
_CiscoDot11CsMgrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDot11CsMgrMIBGroups = _CiscoDot11CsMgrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 2, 2)
)

# Managed Objects groups

ciscoDot11CsMgrClientGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 2, 2, 1)
)
ciscoDot11CsMgrClientGroup.setObjects(
      *(("CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB", "cDot11CsMgrClntAddressType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB", "cDot11CsMgrClntParentWdsAddr"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB", "cDot11CsMgrClntRootNodeAddr"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB", "cDot11CsMgrClntMnAuthenAddr"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB", "cDot11CsMgrClntOperMode"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB", "cDot11CsMgrClntRegistLifeTime"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB", "cDot11CsMgrClntStateTransitions"))
)
if mibBuilder.loadTexts:
    ciscoDot11CsMgrClientGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDot11CsMgrClientGroup.setDescription("This collection of objects provide information about individual 802.11 station's parent WDS, its mode of operation, the address of the IN/MN authenticators, its registration life time and the number of times the station has switched between the two modes.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDot11CsMgrMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 3228, 2, 1, 1)
)
ciscoDot11CsMgrMIBCompliance.setObjects(
    ("CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB", "ciscoDot11CsMgrClientGroup")
)
if mibBuilder.loadTexts:
    ciscoDot11CsMgrMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDot11CsMgrMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoDot11CsMgrMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DOT11-CONTEXT-SERVICES-MANAGER-MIB",
    **{"Cdot11CsModuleIndex": Cdot11CsModuleIndex,
       "ciscoDot11CsMgrMIB": ciscoDot11CsMgrMIB,
       "ciscoDot11CsMgrMIBObjects": ciscoDot11CsMgrMIBObjects,
       "ciscoDot11CsMgrClientConfig": ciscoDot11CsMgrClientConfig,
       "cDot11CsMgrClientTable": cDot11CsMgrClientTable,
       "cDot11CsMgrClientEntry": cDot11CsMgrClientEntry,
       "cDot11CsMgrClntModuleIndex": cDot11CsMgrClntModuleIndex,
       "cDot11CsMgrClntAddressType": cDot11CsMgrClntAddressType,
       "cDot11CsMgrClntParentWdsAddr": cDot11CsMgrClntParentWdsAddr,
       "cDot11CsMgrClntRootNodeAddr": cDot11CsMgrClntRootNodeAddr,
       "cDot11CsMgrClntMnAuthenAddr": cDot11CsMgrClntMnAuthenAddr,
       "cDot11CsMgrClntOperMode": cDot11CsMgrClntOperMode,
       "cDot11CsMgrClntRegistLifeTime": cDot11CsMgrClntRegistLifeTime,
       "cDot11CsMgrClntStateTransitions": cDot11CsMgrClntStateTransitions,
       "ciscoDot11CsMgrMIBConformance": ciscoDot11CsMgrMIBConformance,
       "ciscoDot11CsMgrMIBCompliances": ciscoDot11CsMgrMIBCompliances,
       "ciscoDot11CsMgrMIBCompliance": ciscoDot11CsMgrMIBCompliance,
       "ciscoDot11CsMgrMIBGroups": ciscoDot11CsMgrMIBGroups,
       "ciscoDot11CsMgrClientGroup": ciscoDot11CsMgrClientGroup}
)
