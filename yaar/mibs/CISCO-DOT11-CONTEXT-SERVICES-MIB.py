# SNMP MIB module (CISCO-DOT11-CONTEXT-SERVICES-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DOT11-CONTEXT-SERVICES-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:12:51 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(CiscoInetAddressMask,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoInetAddressMask")

(InterfaceIndex,
 ifPhysAddress) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifPhysAddress")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoDot11ContextServicesMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 110)
)
if mibBuilder.loadTexts:
    ciscoDot11ContextServicesMIB.setRevisions(
        ("2003-09-15 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDot11ContextServicesMIB.setLastUpdated("200309150000Z")
if mibBuilder.loadTexts:
    ciscoDot11ContextServicesMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoDot11ContextServicesMIB.setContactInfo(" Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoDot11ContextServicesMIB.setDescription("This MIB supports managing the devices offering WDS and WNS services. The hierarchy of the devices offering the wireless domain and network services looks like the following. += = = = + | | | WNS | (Campus level) | | += = = = + / \\ / \\ / \\ / \\ \\/ \\/ += = =+ += = =+ | | | | | WNS | | WNS | | | | | += = =+ += = =+ / \\ \\ / \\ \\ / \\ \\ / \\ \\ \\/ \\/ \\/ +=====+ +=====+ +=====+ | | | | | | | WDS | | WDS | | WDS | ( Subnet | | | | | | level- +=====+ +=====+ +=====+ Single / \\ \\ \\ broadcast / \\ \\ \\ domain ) / \\ \\ \\ / \\ \\ \\ / \\ \\ \\ \\/ \\/ \\/ \\/ +~-~-~+ +~-~-~+ +~-~-~+ +~-~-~+ + + + + + + + + + AP + + AP + + AP + + AP + + + + + + + + + +~-~-~+ +~-~-~+ +~-~-~+ +~-~-~+ .. . . . . . . . . . . . . . . . . . . . . . . . \\/ \\/ \\/ \\/ \\/ +.....+ +.....+ +-.-.-.+ +~-~-~+ +......+ + + + + + + + + + + + MN + + MN + + WGB + + AP + + MN + + + + + + + + + + + +.....+ +.....+ +-.-.-.+ +~-~-~+ +......+ . . . . . . . . . . . . \\/ \\/ \\/ ++++++++ +......+ +......+ + + + + + + + EN + + MN + + MN + + + + + + + ++++++++ +......+ +......+ The diagram above depicts the overall campus network hierarchy and the services being offered at various levels in the hierarchy. Here, Infrastructure Node Authentication services are offered by the device providing WNS at the root (Campus) level. WNS at this level thus span an enterprise campus that resides in a geographic location. WNS are offered at various levels as shown in the hierarchy to achieve scalability. WNS at the subsequent levels other than the root level include authentication services for MNs and are typically confined to a single building. At the broadcast domain level, the WDS include authentication and registration services for the APs. An AP provides Proxy Authentication and registration services for the MNs. The APs that connect to parent APs through the wireless interface ( as shown by the dotted lines ) are Repeater-APs. The WGBs are managed in the same manner as the MNs. However, the Ethernet Nodes ( EN ) that are connected to the WGB won't be served as part of the WDS. GLOSSARY Access Point ( AP ) Any entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. Wireless Bridge An 802.11 entity that provides wireless connectivity between two wired LAN segments and is used in point- to-point or point-multipoint configurations. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. WorkGroup Bridge ( WGB ) A work-group bridge is a non-STP AP with an 802.11 primary port and a secondary Ethernet port that provides access to a non-STP secondary Ethernet LAN segment. STP refers to the IEEE 802.1D Spanning Tree Protocol. An 'STP AP' executes the 802.1D STP and the 802.1D STP is operated on an 'STP link'. A 'non-STP AP' does not execute the 802.1D STP. Repeater-AP A repeater is a 'wireless AP' that is attached to a parent AP on an 802.11 primary port. The Ethernet port is disabled in a Repeater-AP. Infrastructure Node ( IN ) This term refers to Access Points, Wireless Bridges and those devices that implement and offer WNS and WDS as shown in the network hierarchy. Ethernet Node ( EN ) The node that gets the uplink to the Wireless AP via the WGB. This node connects to the WGB through its primary Ethernet port. Context The mobility context for an MN includes its current mobility bindings with the APs, IP/802 address bindings, cached configuration parameters, QoS state, IP group membership, authentication state, accounting statistics, and other dynamically derived protocol state information. Wireless Domain Services The set of services being offered at a particular broadcast domain that may be an IP subnet or a particular VLAN. The services include the following. 1. MN security credential caching to provide seamless, secure intra-subnet roaming. 2. Authenticated context transfer for roaming client within the subnet. Since, by definition, the WDS are bound to one subnet ( broadcast domain ), if implemented in a device spanning multiple subnets, the implementation should take care to provide separate set of services for each of the subnets. Wireless Network Services The set of services that can be visualized as being offered at various levels other than the lowest (subnet) level of a hierarchical campus network. At the root level, Infrastructure Authentication services for all the devices in the network that provide WNS and WDS are offered. In case if WNS are not distributed at several levels as shown in the hierarchy above and is confined to be offered only at a single root level, the services offered also include authentication services for the MNs. WNS Entity The logical entity that resides in an infrastructure node and offers WNS to the descendants of that infrastructure node in the wireless services hierarchy. WDS Entity The logical entity that resides in an infrastructure node and offers WDS to the descendants of that infrastructure node in the wireless services hierarchy. WS Entity Refers to one of WNS / WDS Entities. Parent Node The node that immediately precedes an infrastructure node in the hierarchy. For mobile nodes, the parent APs provide proxy wireless services by talking to their immediate parent nodes that offer WDS. Root Node The infrastructure node that is at the highest level in the services hierarchy and that offers WNS. The WNS entity acts as the IN Authenticator for the rest of the infrastructure nodes. In case if WNS are not distributed, the root node also acts as the Mobile Node Authenticator ( See description below ). Descendant A node that is in the sub-tree of the campus hierarchy tree rooted at the node providing WNS. Infrastructure Node ( IN ) Authenticator The logical entity that communicates with the AAA server and provides authentication Services for the infrastructure nodes. Details of the IN Authenticator have to be configured in the device providing WDS manually. The AP learns about the IN Authenticator automatically upon registering with its immediate parent. The WDS also includes MN authentication services if the entity providing WDS is at the root level in the hierarchy. Mobile Node ( MN ) Authenticator The logical entity that communicates with the AAA server and provides authentication Services for mobile nodes. An infrastructure node learns the whereabouts of the MN Authenticator from the root node. Wireless Network Manager ( WNM ) The network management system that manages the entire hierarchy of devices providing WNS and WDS. Advertisement The process by which the Access Points identify their parent nodes providing WDS. APs listen to the advertisements of the WDS entities and gets registered with one of those entities to facilitate secured context transfer. WLCCP Wireless LAN Context Control Protocol. Used to establish and manage the network topology and securely manage the 'operational context' for mobile stations in a campus network. AAA Authentication, Authorization, Accounting A node will request network access by executing a protocol to an authentication server that provides protocols and services for providing authentication, authorization and session accounting. Service Set Identifier ( SSID ) 802.11 Service Set Identifier. An SSID identifies a set of mobile nodes grouped into a logical 'service set' and the APs that provide access for the service set. Wired Equivalent Privacy (WEP) This protocol uses a pseudo random generator and RC4 stream cipher and is specified by the 802.11 standard as the algorithm for encryption and authentication over the wireless segment of the LAN. Temporal Key Integrity Protocol ( TKIP ) This protocol provides initialization vector hashing and a Message Integrity Check ( MIC ) to ensure data integrity. TKIP includes use of dynamic keys to defeat capture of passive keys. TKIP uses the RC4 cipher as WEP but the difference is that TKIP changes temporal keys every 10,000 packets thereby providing a dynamic distribution network that enhances the security of the network. Cisco Key Integrity Protocol ( CKIP ) A proprietary implementation similar to TKIP. CKIP implements key permutation for protecting the CKIP key against attacks. Other features of CKIP include expansion of encryption key to 16 bytes of length for key protection and MIC to ensure data integrity. Wireless services at subnet level ================================= +========+ | | | WDS | ( Subnet level - Broadcast | | domain ) +========+ / \\ / \\ / \\ / \\ / \\ \\/ \\/ +~-~-~+ +~-~-~+ + + + + + AP + + AP + + + + + +~-~-~+ +~-~-~+ . . . . . . . . . . . . . . . . . . \\/ \\/ \\/ +......+ +-.-.-.+ +~-~-~-+ + + + + + + + MN + + WGB + + AP + + + + + + + +......+ +-.-.-.+ +~-~-~-+ The above diagram depicts how wireless services are being offered in an infrastructure node implementing WDS. In such a network, the WDS entity provides authentication services to both the infrastructure and mobile nodes. The other entities in the diagram are the Mobile Node ( MN ), the Workgroup Bridge (WGB) and another AP-in-repeater mode. The Repeater-APs first perform initial authentication with the AAA server ( through WDS ) and then perform infrastructure authentication and registration with the WDS entity. The WGBs go through the same procedure as the MNs for authentication and registration with the WDS entity. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CDot11csNodeIndex(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8

    if mibBuilder.loadTexts:
        description = "This textual convention defines an identifier that is used to uniquely identify a WS Entity in the wireless services hierarchy. "


# MIB Managed Objects in the order of their OIDs

_CiscoDot11csMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoDot11csMIBNotifications = _CiscoDot11csMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 0)
)
_CiscoDot11csMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDot11csMIBObjects = _CiscoDot11csMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1)
)
_CDot11csConfigGlobal_ObjectIdentity = ObjectIdentity
cDot11csConfigGlobal = _CDot11csConfigGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1)
)


class _CDot11csServiceType_Type(Integer32):
    """Custom type cDot11csServiceType based on Integer32"""
    defaultValue = 1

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
          ("wds", 2),
          ("wns", 3),
          ("rootWns", 4))
    )


_CDot11csServiceType_Type.__name__ = "Integer32"
_CDot11csServiceType_Object = MibScalar
cDot11csServiceType = _CDot11csServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 1),
    _CDot11csServiceType_Type()
)
cDot11csServiceType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11csServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csServiceType.setDescription("This object identifies the type of service this infrastructure node will offer. none(1) - This infrastructure node is not configured to offer any services. wds(2) - This infrastructure node is configured to offer Wireless Domain Services. To configure this infrastructure node to offer Wireless Domain Services, cDot11csServiceType should be set to 'wds' and an entry should be added to cDot11csWdsInstanceTable to specify the configuration for the WDS. wns(3) - This infrastructure node is configured to offer Wireless Network Services. To configure this infrastructure node to offer Wireless Network Services, cDot11csServiceType should be set to 'wns' and cDot11csPrimaryRootNodeAddr should be set to the IP address of the root infrastructure node that offers WNS. rootWns(4) - This infrastructure node is configured to offer Wireless Network Services at the root level in the wireless services hierarchy. To configure an infrastructure node as the root node, cDot11csServiceType should be set to 'rootWns' and cDot11csPrimaryRootNodeAddr should be set to 0.0.0.0 to imply that this infrastructure node is the root node in the wireless services hierarchy. ")
_CDot11csParentNodeIpAddressType_Type = InetAddressType
_CDot11csParentNodeIpAddressType_Object = MibScalar
cDot11csParentNodeIpAddressType = _CDot11csParentNodeIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 2),
    _CDot11csParentNodeIpAddressType_Type()
)
cDot11csParentNodeIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csParentNodeIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csParentNodeIpAddressType.setDescription("Represents the type of Internet address stored in cDot11csParentNodeIpAddress. ")
_CDot11csParentNodeIpAddress_Type = InetAddress
_CDot11csParentNodeIpAddress_Object = MibScalar
cDot11csParentNodeIpAddress = _CDot11csParentNodeIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 3),
    _CDot11csParentNodeIpAddress_Type()
)
cDot11csParentNodeIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csParentNodeIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csParentNodeIpAddress.setDescription("The IP address of the immediate parent node of this infrastructure node in the wireless services hierarchy. The semantics for this object are defined as follows. If the value of cDot11csServiceType is 'rootWns' and the value of this object is 0.0.0.0, then this node is the root node offering WNS. If the value of cDot11csServiceType is 'wns', the value of this object is the IP address of the root infrastructure node offering WNS. If the values of cDot11csServiceType, cDot11csIsRootNode and this object are 'wds', 'true' and 0.0.0.0 respectively, then this node is the root node in the wireless services hierarchy. If the values of cDot11csServiceType and cDot11csIsRootNode are 'wds' and 'false' respectively, the value of this object is the IP address of the immediate parent infrastructure node. ")
_CDot11csPrimaryRootNodeAddrType_Type = InetAddressType
_CDot11csPrimaryRootNodeAddrType_Object = MibScalar
cDot11csPrimaryRootNodeAddrType = _CDot11csPrimaryRootNodeAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 4),
    _CDot11csPrimaryRootNodeAddrType_Type()
)
cDot11csPrimaryRootNodeAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csPrimaryRootNodeAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csPrimaryRootNodeAddrType.setDescription("Represents the type of Internet address stored in cDot11csPrimaryRootNodeAddr. ")
_CDot11csPrimaryRootNodeAddr_Type = InetAddress
_CDot11csPrimaryRootNodeAddr_Object = MibScalar
cDot11csPrimaryRootNodeAddr = _CDot11csPrimaryRootNodeAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 5),
    _CDot11csPrimaryRootNodeAddr_Type()
)
cDot11csPrimaryRootNodeAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11csPrimaryRootNodeAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csPrimaryRootNodeAddr.setDescription("The IP address of the infrastructure node to be configured as the primary root node. The primary root node performs infrastructure authentication for all the infrastructure nodes in the wireless services network. The semantics for this object are defined as follows. If the value of cDot11csServiceType is 'wds' and this infrastructure node is the root node in the wireless services hierarchy, the value configured is 0.0.0.0 to indicate that this node is the root node in the wireless services hierarchy. If the value of cDot11csServiceType is 'wds' and this infrastructure node is not the root node in the wireless services hierarchy, the value configured is the IP address of the infrastructure node for which the value of cDot11csServiceType is 'rootWns'. If the value of cDot11csServiceType is 'wns', the value configured is the IP address of the infrastructure node for which the value of cDot11csServiceType is 'rootWns'. If the value of cDot11csServiceType is 'rootWns', the value 0.0.0.0 is configured to indicate that this infrastructure node is the root node in the wireless services hierarchy. ")
_CDot11csSecondaryRootNodeAddrType_Type = InetAddressType
_CDot11csSecondaryRootNodeAddrType_Object = MibScalar
cDot11csSecondaryRootNodeAddrType = _CDot11csSecondaryRootNodeAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 6),
    _CDot11csSecondaryRootNodeAddrType_Type()
)
cDot11csSecondaryRootNodeAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csSecondaryRootNodeAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csSecondaryRootNodeAddrType.setDescription("Represents the type of Internet address stored in cWSSecondaryRootNodeAddr. ")
_CDot11csSecondaryRootNodeAddr_Type = InetAddress
_CDot11csSecondaryRootNodeAddr_Object = MibScalar
cDot11csSecondaryRootNodeAddr = _CDot11csSecondaryRootNodeAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 7),
    _CDot11csSecondaryRootNodeAddr_Type()
)
cDot11csSecondaryRootNodeAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11csSecondaryRootNodeAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csSecondaryRootNodeAddr.setDescription("The IP address of the Secondary root node acting as a standby for the primary root node. The semantics for this object are defined as follows. If the values of cDot11wsServiceType, cDot11wsIsRootNode and this object are 'wds', 'true' and 0.0.0.0 respectively, then there is no secondary root node in the wireless hierarchy. If the values of cDot11wsServiceType and cDot11wsIsRootNode are 'wds' and 'false' respectively, then the value of this object is the IP address of an infrastructure node that acts as a backup for the current root node. If the value of cDot11wsServiceType is 'wns', the value of this object is the IP address of an infrastructure node that acts as a backup for the current root node. If value of cDot11wsServiceType is 'rootWns', the value of this object is the IP address of an infrastructure node that acts as a backup for the current root node. ")
_CDot11csCurrentRootNodeAddrType_Type = InetAddressType
_CDot11csCurrentRootNodeAddrType_Object = MibScalar
cDot11csCurrentRootNodeAddrType = _CDot11csCurrentRootNodeAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 8),
    _CDot11csCurrentRootNodeAddrType_Type()
)
cDot11csCurrentRootNodeAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csCurrentRootNodeAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csCurrentRootNodeAddrType.setDescription("Represents the type of Internet address stored in cDot11csCurrentRootNodeAddr. ")
_CDot11csCurrentRootNodeAddr_Type = InetAddress
_CDot11csCurrentRootNodeAddr_Object = MibScalar
cDot11csCurrentRootNodeAddr = _CDot11csCurrentRootNodeAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 9),
    _CDot11csCurrentRootNodeAddr_Type()
)
cDot11csCurrentRootNodeAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csCurrentRootNodeAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csCurrentRootNodeAddr.setDescription("The IP address of the infrastructure node that is currently the root node. This object's value is 0.0.0.0 if this infrastructure node is the root node. Else, this object's value is the IP address of the root node. Thus, the object's value is 0.0.0.0 if either one of the following is true. 1) this infrastructure node offers WDS and is the root node. 2) this infrastructure node offers WNS with the value of cDot11csServiceType equal to 'rootWns'. The object's value is the IP address of the root node if the value of cDot11csServiceType is 'wns' for this node. ")


class _CDot11csWnsEntityName_Type(SnmpAdminString):
    """Custom type cDot11csWnsEntityName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CDot11csWnsEntityName_Type.__name__ = "SnmpAdminString"
_CDot11csWnsEntityName_Object = MibScalar
cDot11csWnsEntityName = _CDot11csWnsEntityName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 10),
    _CDot11csWnsEntityName_Type()
)
cDot11csWnsEntityName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11csWnsEntityName.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnsEntityName.setDescription("The name associated with the WNS being offered by this infrastructure node. This name is unique across the wireless services network at the campus level. This is applicable only if the infrastructure node offers WNS. This object is not applicable for read-write operations, if this is an infrastructure node offering WDS. ")
_CDot11csMnaIpAddressType_Type = InetAddressType
_CDot11csMnaIpAddressType_Object = MibScalar
cDot11csMnaIpAddressType = _CDot11csMnaIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 11),
    _CDot11csMnaIpAddressType_Type()
)
cDot11csMnaIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnaIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnaIpAddressType.setDescription("Represents the type of Internet address stored in cDot11csMnaIpAddress. ")
_CDot11csMnaIpAddress_Type = InetAddress
_CDot11csMnaIpAddress_Object = MibScalar
cDot11csMnaIpAddress = _CDot11csMnaIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 12),
    _CDot11csMnaIpAddress_Type()
)
cDot11csMnaIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnaIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnaIpAddress.setDescription("The IP address of the Mobile Node Authenticator. The semantics for this object are defined as follows. If the value of cDot11csServiceType, cDot11csIsRootNode and this object are 'wds', 'true' and 0.0.0.0 respectively, this node is the MN Authenticator. If the values of cDot11csServiceType is 'wds' and the value of cDot11csIsRootNode is 'false' indicating that there is at least one node up in the wireless services hierarchy that offers Wireless Network Services, the value of this object is the IP address of the immediate parent node for which the value of cDot11csServiceType is 'wns'. If the values of cDot11csServiceType and this object are 'wns' and 0.0.0.0 respectively, this infrastructure node is the MN Authenticator. This object is not applicable to a root node offering WNS which is identified by a value of 'rootWns' for cDot11csServiceType. ")
_CDot11csIsRootNode_Type = TruthValue
_CDot11csIsRootNode_Object = MibScalar
cDot11csIsRootNode = _CDot11csIsRootNode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 13),
    _CDot11csIsRootNode_Type()
)
cDot11csIsRootNode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csIsRootNode.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csIsRootNode.setDescription("This object indicates if this infrastructure node is the root node. If the value of this object is 'true', this node is the root node. ")


class _CDot11csNodeOperationMode_Type(Integer32):
    """Custom type cDot11csNodeOperationMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("adminStandAlone", 1),
          ("infrastructure", 2),
          ("fallbackStandAlone", 3))
    )


_CDot11csNodeOperationMode_Type.__name__ = "Integer32"
_CDot11csNodeOperationMode_Object = MibScalar
cDot11csNodeOperationMode = _CDot11csNodeOperationMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 14),
    _CDot11csNodeOperationMode_Type()
)
cDot11csNodeOperationMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csNodeOperationMode.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csNodeOperationMode.setDescription("This object indicates the mode which this infrastructure node is currently operating in. The semantics are described as follows. adminStandAlone - An infrastructure node in this mode has been configured to be the highest level node in the wireless services hierarchy and acts as both the Infrastructure and Mobile Node Authenticator. For an infrastructure node for which cDot11csServiceType is configured as 'rootWns', the mode of operation is always 'adminStandAlone' as it is the highest level node in the wireless services hierarchy. An infrastructure node whose cDot11csServiceType is 'wds' can be in 'adminStandAlone' mode if there is no node offering Wireless Network Services and is the root node in the wireless services hierarchy. An infrastructure node for which the value of cDot11csServiceType is 'wns' can't be in 'adminStandAlone' mode since it always has another infrastructure node as its parent for which the value of cDot11csServiceType is 'rootWns' and won't be the root node in the wireless services hierarchy. infrastructure - An infrastructure node in this mode has been configured with an external IN Authenticator. The external IN Authenticator in this case is the infrastructure node whose value of cDot11csServiceType is 'rootWns'. The immediate parent of this infrastructure node is given by the object cDot11csParentNodeAddress. fallbackStandAlone - This infrastructure node has been configured to function in the 'infrastructure' mode but the node has dropped back to 'fallbackStandAlone' mode due to loss of communication with its parent node. From an operational point of view, 'fallbackStandAlone' mode is same as 'adminStandAlone' mode. However, in the 'fallbackStandAlone' mode, an infrastructure node continuously attempts to get back to the 'infrastructure' mode. ")
_CDot11csWnsTable_Object = MibTable
cDot11csWnsTable = _CDot11csWnsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 15)
)
if mibBuilder.loadTexts:
    cDot11csWnsTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnsTable.setDescription("This table holds the information about the subnets that are bound to each WNS entity. This WNS-to-WDS mapping is configured in the root WNS entity. A WDS entity requests the root WNS entity for the parent WNS entity. This table is applicable only for a root node. A row is added to this table in the root WNS entity by the administrator through the WNM, each row holding information about one particular subnet that is being served by a WNS entity. The name of the WNS entity is given by the object cDot11csWnsEntityName. ")
_CDot11csWnsEntry_Object = MibTableRow
cDot11csWnsEntry = _CDot11csWnsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 15, 1)
)
cDot11csWnsEntry.setIndexNames(
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnsIndex"),
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnsAddrType"),
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnsSubnetAddr"),
)
if mibBuilder.loadTexts:
    cDot11csWnsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnsEntry.setDescription("An entry corresponds to one WDS-to-WNS mapping configured in the root WNS entity. ")


class _CDot11csWnsIndex_Type(SnmpAdminString):
    """Custom type cDot11csWnsIndex based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CDot11csWnsIndex_Type.__name__ = "SnmpAdminString"
_CDot11csWnsIndex_Object = MibTableColumn
cDot11csWnsIndex = _CDot11csWnsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 15, 1, 1),
    _CDot11csWnsIndex_Type()
)
cDot11csWnsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11csWnsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnsIndex.setDescription("The name of the WNS entity that serves a given set of subnets. This object holds the value configured in cDot11csWnsEntityName. ")
_CDot11csWnsAddrType_Type = InetAddressType
_CDot11csWnsAddrType_Object = MibTableColumn
cDot11csWnsAddrType = _CDot11csWnsAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 15, 1, 2),
    _CDot11csWnsAddrType_Type()
)
cDot11csWnsAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11csWnsAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnsAddrType.setDescription("Represents the type of Internet addresses stored in cDot11csWnsSubnetAddr and cDot11csWnsSubnetMask. ")
_CDot11csWnsSubnetAddr_Type = InetAddress
_CDot11csWnsSubnetAddr_Object = MibTableColumn
cDot11csWnsSubnetAddr = _CDot11csWnsSubnetAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 15, 1, 3),
    _CDot11csWnsSubnetAddr_Type()
)
cDot11csWnsSubnetAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11csWnsSubnetAddr.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnsSubnetAddr.setDescription("The address of the subnet configured to be served by the WNS entity identified by cDot11csWnsIndex. ")
_CDot11csWnsSubnetMask_Type = CiscoInetAddressMask
_CDot11csWnsSubnetMask_Object = MibTableColumn
cDot11csWnsSubnetMask = _CDot11csWnsSubnetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 15, 1, 4),
    _CDot11csWnsSubnetMask_Type()
)
cDot11csWnsSubnetMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cDot11csWnsSubnetMask.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnsSubnetMask.setDescription("The subnet mask associated with the subnet address given by cDot11csWnsSubnetAddr. ")
_CDot11csWnsRowStatus_Type = RowStatus
_CDot11csWnsRowStatus_Object = MibTableColumn
cDot11csWnsRowStatus = _CDot11csWnsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 15, 1, 5),
    _CDot11csWnsRowStatus_Type()
)
cDot11csWnsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cDot11csWnsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnsRowStatus.setDescription("The status column used for creating and deleting instances of the columnar objects in the cDot11csWnsTable. The following information must be provided by the WNM while creating a row. The subnet address (cDot11csWnsSubnetAddr), the subnet mask ( cDot11csWnsSubnetMask) and Row Status ( cDot11csWnsRowStatus) The type of the addresses stored by the subnet address and the subnet mask should also be specified. The row, when created with the row status value of 'createAndGo' is moved to the 'active' state automatically by the agent and remains in that state till the time the row is removed through the 'destroy' option. This is used to create an entry for a new subnet that is assigned to be serviced by a WNS entity. The 'destroy' option is used when the administrator decides to remove the row representing a particular subnet being served by a WNS entity. ")
_CDot11csWnmConfigTable_Object = MibTable
cDot11csWnmConfigTable = _CDot11csWnmConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 16)
)
if mibBuilder.loadTexts:
    cDot11csWnmConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnmConfigTable.setDescription("This table holds the list of IP addresses of those WNMs that have been identified as recipients of the notifications sent by a WS entity. In case of multiple WDS entities running in a single box, this table is common across all the WDS entities. Notifications are sent to those WNMs in this table whose cDot11csConfigWnmAuthenState value is 'authenticated'. A row is added to this table by the administrator through the WNM to specify a particular instance of WNM as a recipient of the notification sent by a infrastructure node configured to offer WDS/WNS. ")
_CDot11csWnmConfigEntry_Object = MibTableRow
cDot11csWnmConfigEntry = _CDot11csWnmConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 16, 1)
)
cDot11csWnmConfigEntry.setIndexNames(
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnmConfigIpAddressType"),
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnmConfigIpAddress"),
)
if mibBuilder.loadTexts:
    cDot11csWnmConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnmConfigEntry.setDescription("An entry corresponds to one WNM instance that is identified as a recipient of the notifications sent by an infrastructure node configured to provide wireless services. ")
_CDot11csWnmConfigIpAddressType_Type = InetAddressType
_CDot11csWnmConfigIpAddressType_Object = MibTableColumn
cDot11csWnmConfigIpAddressType = _CDot11csWnmConfigIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 16, 1, 1),
    _CDot11csWnmConfigIpAddressType_Type()
)
cDot11csWnmConfigIpAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11csWnmConfigIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnmConfigIpAddressType.setDescription("Represents the type of Internet address stored in cDot11csWnmConfigIpAddress. ")
_CDot11csWnmConfigIpAddress_Type = InetAddress
_CDot11csWnmConfigIpAddress_Object = MibTableColumn
cDot11csWnmConfigIpAddress = _CDot11csWnmConfigIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 16, 1, 2),
    _CDot11csWnmConfigIpAddress_Type()
)
cDot11csWnmConfigIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11csWnmConfigIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnmConfigIpAddress.setDescription("The IP address of this WNM. ")


class _CDot11csWnmConfigAuthenState_Type(Integer32):
    """Custom type cDot11csWnmConfigAuthenState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("unauthenticated", 1),
          ("authenticationInProgess", 2),
          ("authenticationFailed", 3),
          ("authenticated", 4),
          ("keysSetUpWithWds", 5))
    )


_CDot11csWnmConfigAuthenState_Type.__name__ = "Integer32"
_CDot11csWnmConfigAuthenState_Object = MibTableColumn
cDot11csWnmConfigAuthenState = _CDot11csWnmConfigAuthenState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 16, 1, 3),
    _CDot11csWnmConfigAuthenState_Type()
)
cDot11csWnmConfigAuthenState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csWnmConfigAuthenState.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnmConfigAuthenState.setDescription("The semantics for this object are defined as follows. unauthenticated - The WNM hasn't initiated the authentication process yet. authenticationInProgress - The WNM has initiated the the authentication process to get authenticated with the WS entity and the process is currently underway. authenticationFailed - The WNM has failed to get authenticate successfully with the WS Entity. authenticated - The WNM has got authenticated with the WS entity and established a mutual trust relationship with the same. keysSetUpWithScm - The WNM has got authenticated with the WS Entity and set secret keys for securing the communication with the WS Entity. The WNM initiates authentication process only with an 'active' WDS entity. (The state of the WDS entity is given by the object cDot11csWdsInstanceState). Hence, all the authentication states other than 'unauthenticated' are valid only for an 'active' WDS entity. Also, the 'active' WDS entity ( the entity for which the the value of cDot11csWdsInstanceState is 'active ) has to be configured with the address of the WNM before the WNM initiates the authentication process. The value is always 'unauthenticated' for a WDS entity in 'backup' state. ")
_CDot11csWnmConfigRowStatus_Type = RowStatus
_CDot11csWnmConfigRowStatus_Object = MibTableColumn
cDot11csWnmConfigRowStatus = _CDot11csWnmConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 16, 1, 4),
    _CDot11csWnmConfigRowStatus_Type()
)
cDot11csWnmConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cDot11csWnmConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWnmConfigRowStatus.setDescription("The status column used for creating and deleting instances of the columnar objects in cDot11csWnmConfigTable. The administrator must specify the following information while creating a row. The IP address type (cDot11csWnmConfigIpAddressType) The IP address of the WNM (cDot11csWnmConfigIpAddress) The Row status ( cDot11csWnmConfigRowStatus ) The row, when created, is automatically set to active by the agent as indicated by 'createAndGo' and remains in that state till the time the row is removed through the 'destroy' option. The administrator should manually remove a row from this table to remove a WNM instance from the list of notification recipients. The 'createAndGo' option is used to create an entry to configure a particular WNM as one of the recipients of the notifications sent by a WS entity configured in an infrastructure node. The 'destroy' option is used when the administrator decides to remove this WNM from the list of notification recipients for a WS entity. ")
_CDot11csWdsInstanceTable_Object = MibTable
cDot11csWdsInstanceTable = _CDot11csWdsInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 17)
)
if mibBuilder.loadTexts:
    cDot11csWdsInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceTable.setDescription("This table contains the list of WDS entities currently configured in this device on each of the logical interfaces/VLANs. This table is applicable only if the value of cDot11csServiceType is 'wds'. Before adding a row to this table, the object cDot11csServiceType should have been set to 'wds'. The table is indexed by cDot11csWdsInstanceIndex. The object cDot11csWdsInstanceNodeIndex is an internally generated unique value and so it can't be specified at the time of creating of row. Hence it has been made a read-only object. A row is added to this table to associate a WDS entity with one of the logical interfaces/VLANs configured in this device. ")
_CDot11csWdsInstanceEntry_Object = MibTableRow
cDot11csWdsInstanceEntry = _CDot11csWdsInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 17, 1)
)
cDot11csWdsInstanceEntry.setIndexNames(
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWdsInstanceIndex"),
)
if mibBuilder.loadTexts:
    cDot11csWdsInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceEntry.setDescription("An entry represents a WDS entity currently associated with one of the logical interfaces/VLANs configured in this device. ")


class _CDot11csWdsInstanceIndex_Type(Unsigned32):
    """Custom type cDot11csWdsInstanceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 512),
    )


_CDot11csWdsInstanceIndex_Type.__name__ = "Unsigned32"
_CDot11csWdsInstanceIndex_Object = MibTableColumn
cDot11csWdsInstanceIndex = _CDot11csWdsInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 17, 1, 1),
    _CDot11csWdsInstanceIndex_Type()
)
cDot11csWdsInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceIndex.setDescription("This object identifies this entry corresponding to a particular WDS entity in the infrastructure node. ")
_CDot11csWdsInstanceNodeIndex_Type = CDot11csNodeIndex
_CDot11csWdsInstanceNodeIndex_Object = MibTableColumn
cDot11csWdsInstanceNodeIndex = _CDot11csWdsInstanceNodeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 17, 1, 2),
    _CDot11csWdsInstanceNodeIndex_Type()
)
cDot11csWdsInstanceNodeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceNodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceNodeIndex.setDescription("This object represents the node identifier of this WDS entity. ")
_CDot11csWdsInstanceInterfaceIndex_Type = InterfaceIndex
_CDot11csWdsInstanceInterfaceIndex_Object = MibTableColumn
cDot11csWdsInstanceInterfaceIndex = _CDot11csWdsInstanceInterfaceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 17, 1, 3),
    _CDot11csWdsInstanceInterfaceIndex_Type()
)
cDot11csWdsInstanceInterfaceIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceInterfaceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceInterfaceIndex.setDescription("This object specifies the ifIndex corresponding to the interface / VLAN which this WDS entity is bound to. ")


class _CDot11csWdsInstancePriority_Type(Unsigned32):
    """Custom type cDot11csWdsInstancePriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CDot11csWdsInstancePriority_Type.__name__ = "Unsigned32"
_CDot11csWdsInstancePriority_Object = MibTableColumn
cDot11csWdsInstancePriority = _CDot11csWdsInstancePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 17, 1, 4),
    _CDot11csWdsInstancePriority_Type()
)
cDot11csWdsInstancePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cDot11csWdsInstancePriority.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWdsInstancePriority.setDescription("This object specifies the priority value being configured by the administrator for this WDS entity. Based on the priority value, a WDS entity candidate gets elected as the active WDS. 1-127 are typically used for backup WDS candidates and 128 to 255 are typically used for primary WDS candidates. ")


class _CDot11csWdsInstanceState_Type(Integer32):
    """Custom type cDot11csWdsInstanceState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("backup", 2),
          ("candidate", 3))
    )


_CDot11csWdsInstanceState_Type.__name__ = "Integer32"
_CDot11csWdsInstanceState_Object = MibTableColumn
cDot11csWdsInstanceState = _CDot11csWdsInstanceState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 17, 1, 5),
    _CDot11csWdsInstanceState_Type()
)
cDot11csWdsInstanceState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceState.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceState.setDescription("This object indicates the current state of this WDS entity. A value of 'active' indicates that this is an active WDS entity that sends periodic WDS advertisement messages for APs to pick those messages and identify the WDS entity they can register with. An 'active' WDS entity moves to the 'backup' state if it receives advertisement message from a WDS entity configured with a higher priority. A value of 'backup' indicates that this WDS entity is in standby mode. A 'backup' WDS entity moves to the 'active' state when it receives advertisement message from a WDS entity configured with a higher priority. The 'candidate' state is the initial state of a WDS entity that participates in the election process. A WDS candidate entity moves either to the 'active' state if it doesn't receive an advertisement message from a higher priority WDS entity within the listen period or to the 'backup' state if it receives a higher priority advertisement message within the listen period. ")
_CDot11csWdsInstanceRowStatus_Type = RowStatus
_CDot11csWdsInstanceRowStatus_Object = MibTableColumn
cDot11csWdsInstanceRowStatus = _CDot11csWdsInstanceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 17, 1, 6),
    _CDot11csWdsInstanceRowStatus_Type()
)
cDot11csWdsInstanceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csWdsInstanceRowStatus.setDescription("The status column used for creating, modifying, and deleting instances of the columnar objects in the cDot11csWdsInstanceTable. The administrator must specify the following to create a row in this table and activate it. 1) The ifIndex of the interface / VLAN this WDS entity should bound to. 2) The Priority value of the WDS entity to be created through the object cDot11csWdsInstancePriority. 3) The Row status through the object cDot11csWdsInstanceRowStatus. The 'createAndGo' option is used to create a new instance of WDS entity and bind it to a particular broadcast domain which can either be an IP subnet or a VLAN. While creating a row, the ifIndex of the interface the particular IP subnet/VLAN is bound to and the priority of this WDS entity must be specified along with the row status. The 'destroy' option is used when the administrator decides to decommission a particular WDS entity and remove its bindings with a particular broadcast domain. A row in this table is destroyed when it is in the 'active' state. The ifIndex of the interface the particular IP subnet/VLAN is bound to must be specified along with the row status set to 'destroy' to remove a row from cDot11csWdsInstanceTable. ")
_CDot11csStatusTable_Object = MibTable
cDot11csStatusTable = _CDot11csStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18)
)
if mibBuilder.loadTexts:
    cDot11csStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusTable.setDescription("This table provides information about the status of wireless service entities currently being configured in this device. ")
_CDot11csStatusEntry_Object = MibTableRow
cDot11csStatusEntry = _CDot11csStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1)
)
cDot11csStatusEntry.setIndexNames(
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusNodeIndex"),
)
if mibBuilder.loadTexts:
    cDot11csStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusEntry.setDescription("An entry provides information about the entity currently offering wireless services and associated with one of the logical interfaces/VLANs configured in this device. For a WDS entity bound to a logical interface/VLAN, a row is added to this table whenever an entry for a WDS entity is added to cDot11csWdsInstanceTable with cDot11csWdsInstanceState set to 'active'. The administrator can't create rows in this table but he can select and temporarily bring the services being provided by one entity to its descendants down by setting the value of cDot11csStatusAdminStatus to 'down'. If the entity provides WNS, this table contains a single row. A row is deleted from this table automatically when one of the following occurs. 1) A WDS entity is decommissioned by destroying the row corresponding to the same in the cDot11csWdsInstance Table. 2) The wireless services are shut down internally. ")
_CDot11csStatusNodeIndex_Type = CDot11csNodeIndex
_CDot11csStatusNodeIndex_Object = MibTableColumn
cDot11csStatusNodeIndex = _CDot11csStatusNodeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1, 1),
    _CDot11csStatusNodeIndex_Type()
)
cDot11csStatusNodeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11csStatusNodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusNodeIndex.setDescription("This object uniquely identifies an active wireless service entity. For an active WDS entity, this object holds the same value as the object cDot11csWdsInstanceNodeIndex in cDot11csWdsInstanceTable. For a WNS entity, this will hold a value of type CDot11csNodeIndex. ")


class _CDot11csStatusAdminStatus_Type(Integer32):
    """Custom type cDot11csStatusAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CDot11csStatusAdminStatus_Type.__name__ = "Integer32"
_CDot11csStatusAdminStatus_Object = MibTableColumn
cDot11csStatusAdminStatus = _CDot11csStatusAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1, 2),
    _CDot11csStatusAdminStatus_Type()
)
cDot11csStatusAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11csStatusAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusAdminStatus.setDescription("The desired status of the services offered by this entity to its descendants. This has a default value of 'up' whenever a row is created by the agent in this table. Setting this to 'down' disables the services provided by this entity to its descendants. The agent sets this value to 'down' if the entity couldn't offer the services due to failures detected in the underlying interface this entity is bound to. ")


class _CDot11csStatusOperStatus_Type(Integer32):
    """Custom type cDot11csStatusOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CDot11csStatusOperStatus_Type.__name__ = "Integer32"
_CDot11csStatusOperStatus_Object = MibTableColumn
cDot11csStatusOperStatus = _CDot11csStatusOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1, 3),
    _CDot11csStatusOperStatus_Type()
)
cDot11csStatusOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csStatusOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusOperStatus.setDescription("The current operational status of the wireless services provided by this entity. The agent sets the value of this object whenever the administrative status value is modified either through explicit management action or by detecting failures in the functioning of the wireless service entity. ")
_CDot11csStatusChangeTimeStamp_Type = TimeStamp
_CDot11csStatusChangeTimeStamp_Object = MibTableColumn
cDot11csStatusChangeTimeStamp = _CDot11csStatusChangeTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1, 4),
    _CDot11csStatusChangeTimeStamp_Type()
)
cDot11csStatusChangeTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csStatusChangeTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusChangeTimeStamp.setDescription("The value of sysUpTime at the time a state transition occurs in cDot11csStatusOperStatus. ")
_CDot11csStatusAdvtInterval_Type = TimeInterval
_CDot11csStatusAdvtInterval_Object = MibTableColumn
cDot11csStatusAdvtInterval = _CDot11csStatusAdvtInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1, 5),
    _CDot11csStatusAdvtInterval_Type()
)
cDot11csStatusAdvtInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csStatusAdvtInterval.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusAdvtInterval.setDescription("This object indicates the time interval between transmission of advertisement messages. ")
_CDot11csStatusInRegistrations_Type = Counter32
_CDot11csStatusInRegistrations_Object = MibTableColumn
cDot11csStatusInRegistrations = _CDot11csStatusInRegistrations_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1, 6),
    _CDot11csStatusInRegistrations_Type()
)
cDot11csStatusInRegistrations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csStatusInRegistrations.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusInRegistrations.setDescription("The number of descendant infrastructure nodes registered with this entity since the last reboot of this device. ")
_CDot11csStatusInDeRegistrations_Type = Counter32
_CDot11csStatusInDeRegistrations_Object = MibTableColumn
cDot11csStatusInDeRegistrations = _CDot11csStatusInDeRegistrations_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1, 7),
    _CDot11csStatusInDeRegistrations_Type()
)
cDot11csStatusInDeRegistrations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csStatusInDeRegistrations.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusInDeRegistrations.setDescription("The number of descendant infrastructure nodes de-registered with this entity since the last reboot of this device. ")
_CDot11csStatusCurrentlyRegisteredIns_Type = Gauge32
_CDot11csStatusCurrentlyRegisteredIns_Object = MibTableColumn
cDot11csStatusCurrentlyRegisteredIns = _CDot11csStatusCurrentlyRegisteredIns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1, 8),
    _CDot11csStatusCurrentlyRegisteredIns_Type()
)
cDot11csStatusCurrentlyRegisteredIns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csStatusCurrentlyRegisteredIns.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusCurrentlyRegisteredIns.setDescription("The number of descendant infrastructure nodes currently registered with this entity since the operational status of this entity last changed to 'up'. ")
_CDot11csStatusSentAdvts_Type = Counter32
_CDot11csStatusSentAdvts_Object = MibTableColumn
cDot11csStatusSentAdvts = _CDot11csStatusSentAdvts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 18, 1, 9),
    _CDot11csStatusSentAdvts_Type()
)
cDot11csStatusSentAdvts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csStatusSentAdvts.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csStatusSentAdvts.setDescription("The number of advertisement messages sent by this entity since the last reboot of this device. ")


class _CDot11csElectedAsWdsEnable_Type(TruthValue):
    """Custom type cDot11csElectedAsWdsEnable based on TruthValue"""
    defaultValue = 2


_CDot11csElectedAsWdsEnable_Type.__name__ = "TruthValue"
_CDot11csElectedAsWdsEnable_Object = MibScalar
cDot11csElectedAsWdsEnable = _CDot11csElectedAsWdsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 19),
    _CDot11csElectedAsWdsEnable_Type()
)
cDot11csElectedAsWdsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11csElectedAsWdsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csElectedAsWdsEnable.setDescription("This object controls the generation of the cDot11csElectedAsWdsEnable notification. If the value of this object is set to 'true', the agent shall send the cDot11csElectedAsWds notification to the intended trap recipients. ")


class _CDot11csInRegisteredWithWsEnable_Type(TruthValue):
    """Custom type cDot11csInRegisteredWithWsEnable based on TruthValue"""
    defaultValue = 2


_CDot11csInRegisteredWithWsEnable_Type.__name__ = "TruthValue"
_CDot11csInRegisteredWithWsEnable_Object = MibScalar
cDot11csInRegisteredWithWsEnable = _CDot11csInRegisteredWithWsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 20),
    _CDot11csInRegisteredWithWsEnable_Type()
)
cDot11csInRegisteredWithWsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11csInRegisteredWithWsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csInRegisteredWithWsEnable.setDescription("This object controls the generation of the cDot11csInRegisteredWithWs notification. If the value of this object is set to 'true', the agent shall send the cDot11csInRegisteredWithWs notification to the intended trap recipients. ")


class _CDot11csInDeRegisteredWithWsEnable_Type(TruthValue):
    """Custom type cDot11csInDeRegisteredWithWsEnable based on TruthValue"""
    defaultValue = 2


_CDot11csInDeRegisteredWithWsEnable_Type.__name__ = "TruthValue"
_CDot11csInDeRegisteredWithWsEnable_Object = MibScalar
cDot11csInDeRegisteredWithWsEnable = _CDot11csInDeRegisteredWithWsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 1, 21),
    _CDot11csInDeRegisteredWithWsEnable_Type()
)
cDot11csInDeRegisteredWithWsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cDot11csInDeRegisteredWithWsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csInDeRegisteredWithWsEnable.setDescription("This object controls the generation of the cDot11csInDeRegisteredWithWs notification. If the value of this object is set to 'true', the agent shall send the cDot11csInDeRegisteredWithWs notification to the intended trap recipients. ")
_CDot11csDescendantIn_ObjectIdentity = ObjectIdentity
cDot11csDescendantIn = _CDot11csDescendantIn_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2)
)
_CDot11csDescendantInTable_Object = MibTable
cDot11csDescendantInTable = _CDot11csDescendantInTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cDot11csDescendantInTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInTable.setDescription("This table contains the list of the descendant nodes currently registered with this infrastructure node. This table has an expansion dependent relationship on the cDot11csStatusTable, relating one or more descendants with a wireless service entity and holds entries carrying information about the descendants of a particular wireless service entity identified by cDot11csStatusNodeIndex in cDot11csStatusTable. ")
_CDot11csDescendantInEntry_Object = MibTableRow
cDot11csDescendantInEntry = _CDot11csDescendantInEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2, 1, 1)
)
cDot11csDescendantInEntry.setIndexNames(
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusNodeIndex"),
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInId"),
)
if mibBuilder.loadTexts:
    cDot11csDescendantInEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInEntry.setDescription("An entry represents an descendant infrastructure node that is currently registered with the WS entity identified by cDot11csStatusNodeIndex. A row is added to the table by the agent when a descendant infrastructure node registers with the entity identified by the object cDot11csStatusNodeIndex. A row is deleted from this table by the agent when a descendant loses its registration with the wireless service entity identified by cDot11csStatusNodeIndex. Loss of registration occurs if the WS entity identified by cDot11csStatusNodeIndex loses contact with a particular descendant identified by cDot11csDescendantInId. Also, all the entries in this table are deleted if the entry for the wireless service entity is deleted from cDot11csStatusTable. ")
_CDot11csDescendantInId_Type = MacAddress
_CDot11csDescendantInId_Object = MibTableColumn
cDot11csDescendantInId = _CDot11csDescendantInId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2, 1, 1, 1),
    _CDot11csDescendantInId_Type()
)
cDot11csDescendantInId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11csDescendantInId.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInId.setDescription("The MAC address of this descendant IN. ")


class _CDot11csDescendantInType_Type(Integer32):
    """Custom type cDot11csDescendantInType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ap", 1),
          ("wds", 2),
          ("wns", 3))
    )


_CDot11csDescendantInType_Type.__name__ = "Integer32"
_CDot11csDescendantInType_Object = MibTableColumn
cDot11csDescendantInType = _CDot11csDescendantInType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2, 1, 1, 2),
    _CDot11csDescendantInType_Type()
)
cDot11csDescendantInType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csDescendantInType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInType.setDescription("This object specifies the type of the infrastructure node. 'ap' - Access Point. 'wds' - Wireless Domain Services Entity. 'wns' - Wireless Network Services Entity. ")
_CDot11csDescendantInIpAddressType_Type = InetAddressType
_CDot11csDescendantInIpAddressType_Object = MibTableColumn
cDot11csDescendantInIpAddressType = _CDot11csDescendantInIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2, 1, 1, 3),
    _CDot11csDescendantInIpAddressType_Type()
)
cDot11csDescendantInIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csDescendantInIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInIpAddressType.setDescription("Represents the type of Internet address stored in cDot11csDescendantInIpAddressType. ")
_CDot11csDescendantInIpAddress_Type = InetAddress
_CDot11csDescendantInIpAddress_Object = MibTableColumn
cDot11csDescendantInIpAddress = _CDot11csDescendantInIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2, 1, 1, 4),
    _CDot11csDescendantInIpAddress_Type()
)
cDot11csDescendantInIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csDescendantInIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInIpAddress.setDescription("The IP address of the descendant IN. ")
_CDot11csDescendantInRegistrationAge_Type = TimeInterval
_CDot11csDescendantInRegistrationAge_Object = MibTableColumn
cDot11csDescendantInRegistrationAge = _CDot11csDescendantInRegistrationAge_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2, 1, 1, 5),
    _CDot11csDescendantInRegistrationAge_Type()
)
cDot11csDescendantInRegistrationAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csDescendantInRegistrationAge.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInRegistrationAge.setDescription("The time elapsed since this infrastructure node has registered with the WS entity identified by cDot11csStatusNodeIndex. ")
_CDot11csDescendantInCtkRefreshes_Type = Counter32
_CDot11csDescendantInCtkRefreshes_Object = MibTableColumn
cDot11csDescendantInCtkRefreshes = _CDot11csDescendantInCtkRefreshes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2, 1, 1, 6),
    _CDot11csDescendantInCtkRefreshes_Type()
)
cDot11csDescendantInCtkRefreshes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csDescendantInCtkRefreshes.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInCtkRefreshes.setDescription("The number of context transfer key refreshes done by this infrastructure node with the WS entity identified by cDot11csStatusNodeIndex. ")
_CDot11csDescendantInNskExpiryTimeOut_Type = TimeInterval
_CDot11csDescendantInNskExpiryTimeOut_Object = MibTableColumn
cDot11csDescendantInNskExpiryTimeOut = _CDot11csDescendantInNskExpiryTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 2, 1, 1, 7),
    _CDot11csDescendantInNskExpiryTimeOut_Type()
)
cDot11csDescendantInNskExpiryTimeOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csDescendantInNskExpiryTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInNskExpiryTimeOut.setDescription("The network session key timeout value assigned by the AAA server to this infrastructure node. ")
_CDot11csMn_ObjectIdentity = ObjectIdentity
cDot11csMn = _CDot11csMn_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3)
)
_CDot11csMnContextTable_Object = MibTable
cDot11csMnContextTable = _CDot11csMnContextTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cDot11csMnContextTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnContextTable.setDescription("This table has an expansion dependent relationship on the cDot11csStatusTable, relating one or more mobile clients with a wireless service entity and holds entries carrying information about the mobile nodes registered with the entity identified by cDot11csStatusNodeIndex in cDot11csStatusTable. ")
_CDot11csMnContextEntry_Object = MibTableRow
cDot11csMnContextEntry = _CDot11csMnContextEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1)
)
cDot11csMnContextEntry.setIndexNames(
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusNodeIndex"),
    (0, "CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnContextId"),
)
if mibBuilder.loadTexts:
    cDot11csMnContextEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnContextEntry.setDescription("An entry represents a mobile node that is currently registered with the entity identified by cDot11csStatusNodeIndex. A row is added to the table by the agent when a mobile node registers with the entity identified by the object cDot11csStatusNodeIndex. A row is deleted from this table by the agent when a mobile node loses its registration with the entity identified by cDot11csStatusNodeIndex. Loss of registration occurs when the mobile node roams from one subnet to another. Also, all the entries in this table are deleted if the entry for the entity is deleted from cDot11csStatusTable. ")
_CDot11csMnContextId_Type = MacAddress
_CDot11csMnContextId_Object = MibTableColumn
cDot11csMnContextId = _CDot11csMnContextId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 1),
    _CDot11csMnContextId_Type()
)
cDot11csMnContextId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cDot11csMnContextId.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnContextId.setDescription("The MAC address of this mobile node. ")


class _CDot11csMnContextSsid_Type(OctetString):
    """Custom type cDot11csMnContextSsid based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CDot11csMnContextSsid_Type.__name__ = "OctetString"
_CDot11csMnContextSsid_Object = MibTableColumn
cDot11csMnContextSsid = _CDot11csMnContextSsid_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 2),
    _CDot11csMnContextSsid_Type()
)
cDot11csMnContextSsid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnContextSsid.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnContextSsid.setDescription("The Service Set Identifier of this mobile node. ")


class _CDot11csMnContextSystemName_Type(SnmpAdminString):
    """Custom type cDot11csMnContextSystemName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CDot11csMnContextSystemName_Type.__name__ = "SnmpAdminString"
_CDot11csMnContextSystemName_Object = MibTableColumn
cDot11csMnContextSystemName = _CDot11csMnContextSystemName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 3),
    _CDot11csMnContextSystemName_Type()
)
cDot11csMnContextSystemName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnContextSystemName.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnContextSystemName.setDescription("The hostname by which the mobile node is uniquely identified in the network. ")


class _CDot11csMnContextUserId_Type(SnmpAdminString):
    """Custom type cDot11csMnContextUserId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CDot11csMnContextUserId_Type.__name__ = "SnmpAdminString"
_CDot11csMnContextUserId_Object = MibTableColumn
cDot11csMnContextUserId = _CDot11csMnContextUserId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 4),
    _CDot11csMnContextUserId_Type()
)
cDot11csMnContextUserId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnContextUserId.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnContextUserId.setDescription("The name of this mobile node's user. ")
_CDot11csMnContextIpAddressType_Type = InetAddressType
_CDot11csMnContextIpAddressType_Object = MibTableColumn
cDot11csMnContextIpAddressType = _CDot11csMnContextIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 5),
    _CDot11csMnContextIpAddressType_Type()
)
cDot11csMnContextIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnContextIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnContextIpAddressType.setDescription("Represents the type of Internet addresses stored in cDot11csMnContextIpAddress and cDot11csMnParentInIpAddress. ")
_CDot11csMnContextIpAddress_Type = InetAddress
_CDot11csMnContextIpAddress_Object = MibTableColumn
cDot11csMnContextIpAddress = _CDot11csMnContextIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 6),
    _CDot11csMnContextIpAddress_Type()
)
cDot11csMnContextIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnContextIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnContextIpAddress.setDescription("The IP address of this mobile node. ")
_CDot11csMnParentInIpAddress_Type = InetAddress
_CDot11csMnParentInIpAddress_Object = MibTableColumn
cDot11csMnParentInIpAddress = _CDot11csMnParentInIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 7),
    _CDot11csMnParentInIpAddress_Type()
)
cDot11csMnParentInIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnParentInIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnParentInIpAddress.setDescription("The IP address of the parent infrastructure node of this mobile node. ")
_CDot11csMnRegistrationAge_Type = TimeInterval
_CDot11csMnRegistrationAge_Object = MibTableColumn
cDot11csMnRegistrationAge = _CDot11csMnRegistrationAge_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 8),
    _CDot11csMnRegistrationAge_Type()
)
cDot11csMnRegistrationAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnRegistrationAge.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnRegistrationAge.setDescription("The time elapsed since this mobile node has registered with the wireless service entity identified by cDot11csStatusNodeIndex in hundredths of a second. This object is not applicable if the entity identified by cDot11csStatusNodeIndex is not a MN Authenticator. ")
_CDot11csMnNskExpiryTimeOut_Type = TimeInterval
_CDot11csMnNskExpiryTimeOut_Object = MibTableColumn
cDot11csMnNskExpiryTimeOut = _CDot11csMnNskExpiryTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 9),
    _CDot11csMnNskExpiryTimeOut_Type()
)
cDot11csMnNskExpiryTimeOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnNskExpiryTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnNskExpiryTimeOut.setDescription("The network session timeout value assigned by the AAA server to this mobile node in hundredths of a of a second. This object is not applicable if the entity identified by cDot11csStatusNodeIndex is not a MN Authenticator. ")


class _CDot11csMnCipherNegotiated_Type(Integer32):
    """Custom type cDot11csMnCipherNegotiated based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("wep", 1),
          ("tkip", 2),
          ("ckip", 3),
          ("other", 4))
    )


_CDot11csMnCipherNegotiated_Type.__name__ = "Integer32"
_CDot11csMnCipherNegotiated_Object = MibTableColumn
cDot11csMnCipherNegotiated = _CDot11csMnCipherNegotiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 1, 3, 1, 1, 10),
    _CDot11csMnCipherNegotiated_Type()
)
cDot11csMnCipherNegotiated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11csMnCipherNegotiated.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnCipherNegotiated.setDescription("The type of the cipher negotiated for privacy and authenticity. The various types are described as follows. none - No protocol in use for privacy and authenticity. wep - Wired Equivalent Privacy. tkip - Temporal Key Integrity Protocol. ckip - A proprietary implementation similar to TKIP. other - vendor specific implementations. ")
_CiscoDot11csMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDot11csMIBConformance = _CiscoDot11csMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 2)
)
_CiscoDot11csMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDot11csMIBCompliances = _CiscoDot11csMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 2, 1)
)
_CiscoDot11csMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDot11csMIBGroups = _CiscoDot11csMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 2, 2)
)

# Managed Objects groups

cDot11csConfigGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 2, 2, 1)
)
cDot11csConfigGlobalGroup.setObjects(
      *(("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csServiceType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csParentNodeIpAddressType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csParentNodeIpAddress"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csPrimaryRootNodeAddrType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csPrimaryRootNodeAddr"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csSecondaryRootNodeAddrType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csSecondaryRootNodeAddr"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csCurrentRootNodeAddrType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csCurrentRootNodeAddr"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnsEntityName"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnaIpAddressType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnaIpAddress"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csIsRootNode"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csNodeOperationMode"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnsSubnetMask"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnsRowStatus"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnmConfigAuthenState"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWnmConfigRowStatus"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWdsInstanceNodeIndex"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWdsInstanceInterfaceIndex"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWdsInstancePriority"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWdsInstanceState"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csWdsInstanceRowStatus"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusAdminStatus"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusOperStatus"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusChangeTimeStamp"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusAdvtInterval"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusInRegistrations"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusInDeRegistrations"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusCurrentlyRegisteredIns"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csStatusSentAdvts"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csElectedAsWdsEnable"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csInRegisteredWithWsEnable"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csInDeRegisteredWithWsEnable"))
)
if mibBuilder.loadTexts:
    cDot11csConfigGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csConfigGlobalGroup.setDescription("This collection of objects provide information about the wireless services configured in a device and their current status. ")

cDot11csDescendantInGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 2, 2, 2)
)
cDot11csDescendantInGroup.setObjects(
      *(("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInIpAddressType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInIpAddress"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInRegistrationAge"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInCtkRefreshes"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInNskExpiryTimeOut"))
)
if mibBuilder.loadTexts:
    cDot11csDescendantInGroup.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csDescendantInGroup.setDescription("A collection of objects that contain information about all the descendant infrastructure nodes of a wireless service entity. ")

cDot11csMnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 2, 2, 3)
)
cDot11csMnGroup.setObjects(
      *(("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnContextSsid"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnContextSystemName"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnContextUserId"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnContextIpAddressType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnContextIpAddress"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnParentInIpAddress"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnRegistrationAge"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnNskExpiryTimeOut"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnCipherNegotiated"))
)
if mibBuilder.loadTexts:
    cDot11csMnGroup.setStatus("current")
if mibBuilder.loadTexts:
    cDot11csMnGroup.setDescription("The collection of objects that provide mobile node context information cached in a wireless service entity. ")


# Notification objects

cDot11csElectedAsWds = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 0, 1)
)
cDot11csElectedAsWds.setObjects(
    ("IF-MIB", "ifPhysAddress")
)
if mibBuilder.loadTexts:
    cDot11csElectedAsWds.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDot11csElectedAsWds.setDescription("This notification is sent by the WDS entity that has got elected to offer Wireless Domain Services.")

cDot11csInRegisteredWithWs = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 0, 2)
)
cDot11csInRegisteredWithWs.setObjects(
      *(("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInIpAddressType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInIpAddress"),
        ("IF-MIB", "ifPhysAddress"))
)
if mibBuilder.loadTexts:
    cDot11csInRegisteredWithWs.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDot11csInRegisteredWithWs.setDescription("This notification is sent by the wireless service entity upon an infrastructure node getting registered with that wireless service entity. The notification carries the MAC address of the wireless service entity. ")

cDot11csInDeRegisteredWithWs = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 0, 3)
)
cDot11csInDeRegisteredWithWs.setObjects(
      *(("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInIpAddressType"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInIpAddress"),
        ("IF-MIB", "ifPhysAddress"))
)
if mibBuilder.loadTexts:
    cDot11csInDeRegisteredWithWs.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDot11csInDeRegisteredWithWs.setDescription("This notification is sent by the wireless service entity upon an infrastructure node getting deregistered with that wireless service entity. The notification carries the MAC address of the wireless service entity. ")


# Notifications groups

cDot11csMIBNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 2, 2, 4)
)
cDot11csMIBNotifGroup.setObjects(
      *(("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csElectedAsWds"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csInRegisteredWithWs"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csInDeRegisteredWithWs"))
)
if mibBuilder.loadTexts:
    cDot11csMIBNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDot11csMIBNotifGroup.setDescription("A collection of objects providing notifications related to election of WDS, registration and deregistration of infrastructure nodes with entities offering wireless services. ")


# Agent capabilities


# Module compliance

ciscoDot11csCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 110, 2, 1, 1)
)
ciscoDot11csCompliance.setObjects(
      *(("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csConfigGlobalGroup"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csDescendantInGroup"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMnGroup"),
        ("CISCO-DOT11-CONTEXT-SERVICES-MIB", "cDot11csMIBNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoDot11csCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDot11csCompliance.setDescription("The compliance statement for the SNMP entities that implement Wireless Domain Services and Wireless Network Services. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DOT11-CONTEXT-SERVICES-MIB",
    **{"CDot11csNodeIndex": CDot11csNodeIndex,
       "ciscoDot11ContextServicesMIB": ciscoDot11ContextServicesMIB,
       "ciscoDot11csMIBNotifications": ciscoDot11csMIBNotifications,
       "cDot11csElectedAsWds": cDot11csElectedAsWds,
       "cDot11csInRegisteredWithWs": cDot11csInRegisteredWithWs,
       "cDot11csInDeRegisteredWithWs": cDot11csInDeRegisteredWithWs,
       "ciscoDot11csMIBObjects": ciscoDot11csMIBObjects,
       "cDot11csConfigGlobal": cDot11csConfigGlobal,
       "cDot11csServiceType": cDot11csServiceType,
       "cDot11csParentNodeIpAddressType": cDot11csParentNodeIpAddressType,
       "cDot11csParentNodeIpAddress": cDot11csParentNodeIpAddress,
       "cDot11csPrimaryRootNodeAddrType": cDot11csPrimaryRootNodeAddrType,
       "cDot11csPrimaryRootNodeAddr": cDot11csPrimaryRootNodeAddr,
       "cDot11csSecondaryRootNodeAddrType": cDot11csSecondaryRootNodeAddrType,
       "cDot11csSecondaryRootNodeAddr": cDot11csSecondaryRootNodeAddr,
       "cDot11csCurrentRootNodeAddrType": cDot11csCurrentRootNodeAddrType,
       "cDot11csCurrentRootNodeAddr": cDot11csCurrentRootNodeAddr,
       "cDot11csWnsEntityName": cDot11csWnsEntityName,
       "cDot11csMnaIpAddressType": cDot11csMnaIpAddressType,
       "cDot11csMnaIpAddress": cDot11csMnaIpAddress,
       "cDot11csIsRootNode": cDot11csIsRootNode,
       "cDot11csNodeOperationMode": cDot11csNodeOperationMode,
       "cDot11csWnsTable": cDot11csWnsTable,
       "cDot11csWnsEntry": cDot11csWnsEntry,
       "cDot11csWnsIndex": cDot11csWnsIndex,
       "cDot11csWnsAddrType": cDot11csWnsAddrType,
       "cDot11csWnsSubnetAddr": cDot11csWnsSubnetAddr,
       "cDot11csWnsSubnetMask": cDot11csWnsSubnetMask,
       "cDot11csWnsRowStatus": cDot11csWnsRowStatus,
       "cDot11csWnmConfigTable": cDot11csWnmConfigTable,
       "cDot11csWnmConfigEntry": cDot11csWnmConfigEntry,
       "cDot11csWnmConfigIpAddressType": cDot11csWnmConfigIpAddressType,
       "cDot11csWnmConfigIpAddress": cDot11csWnmConfigIpAddress,
       "cDot11csWnmConfigAuthenState": cDot11csWnmConfigAuthenState,
       "cDot11csWnmConfigRowStatus": cDot11csWnmConfigRowStatus,
       "cDot11csWdsInstanceTable": cDot11csWdsInstanceTable,
       "cDot11csWdsInstanceEntry": cDot11csWdsInstanceEntry,
       "cDot11csWdsInstanceIndex": cDot11csWdsInstanceIndex,
       "cDot11csWdsInstanceNodeIndex": cDot11csWdsInstanceNodeIndex,
       "cDot11csWdsInstanceInterfaceIndex": cDot11csWdsInstanceInterfaceIndex,
       "cDot11csWdsInstancePriority": cDot11csWdsInstancePriority,
       "cDot11csWdsInstanceState": cDot11csWdsInstanceState,
       "cDot11csWdsInstanceRowStatus": cDot11csWdsInstanceRowStatus,
       "cDot11csStatusTable": cDot11csStatusTable,
       "cDot11csStatusEntry": cDot11csStatusEntry,
       "cDot11csStatusNodeIndex": cDot11csStatusNodeIndex,
       "cDot11csStatusAdminStatus": cDot11csStatusAdminStatus,
       "cDot11csStatusOperStatus": cDot11csStatusOperStatus,
       "cDot11csStatusChangeTimeStamp": cDot11csStatusChangeTimeStamp,
       "cDot11csStatusAdvtInterval": cDot11csStatusAdvtInterval,
       "cDot11csStatusInRegistrations": cDot11csStatusInRegistrations,
       "cDot11csStatusInDeRegistrations": cDot11csStatusInDeRegistrations,
       "cDot11csStatusCurrentlyRegisteredIns": cDot11csStatusCurrentlyRegisteredIns,
       "cDot11csStatusSentAdvts": cDot11csStatusSentAdvts,
       "cDot11csElectedAsWdsEnable": cDot11csElectedAsWdsEnable,
       "cDot11csInRegisteredWithWsEnable": cDot11csInRegisteredWithWsEnable,
       "cDot11csInDeRegisteredWithWsEnable": cDot11csInDeRegisteredWithWsEnable,
       "cDot11csDescendantIn": cDot11csDescendantIn,
       "cDot11csDescendantInTable": cDot11csDescendantInTable,
       "cDot11csDescendantInEntry": cDot11csDescendantInEntry,
       "cDot11csDescendantInId": cDot11csDescendantInId,
       "cDot11csDescendantInType": cDot11csDescendantInType,
       "cDot11csDescendantInIpAddressType": cDot11csDescendantInIpAddressType,
       "cDot11csDescendantInIpAddress": cDot11csDescendantInIpAddress,
       "cDot11csDescendantInRegistrationAge": cDot11csDescendantInRegistrationAge,
       "cDot11csDescendantInCtkRefreshes": cDot11csDescendantInCtkRefreshes,
       "cDot11csDescendantInNskExpiryTimeOut": cDot11csDescendantInNskExpiryTimeOut,
       "cDot11csMn": cDot11csMn,
       "cDot11csMnContextTable": cDot11csMnContextTable,
       "cDot11csMnContextEntry": cDot11csMnContextEntry,
       "cDot11csMnContextId": cDot11csMnContextId,
       "cDot11csMnContextSsid": cDot11csMnContextSsid,
       "cDot11csMnContextSystemName": cDot11csMnContextSystemName,
       "cDot11csMnContextUserId": cDot11csMnContextUserId,
       "cDot11csMnContextIpAddressType": cDot11csMnContextIpAddressType,
       "cDot11csMnContextIpAddress": cDot11csMnContextIpAddress,
       "cDot11csMnParentInIpAddress": cDot11csMnParentInIpAddress,
       "cDot11csMnRegistrationAge": cDot11csMnRegistrationAge,
       "cDot11csMnNskExpiryTimeOut": cDot11csMnNskExpiryTimeOut,
       "cDot11csMnCipherNegotiated": cDot11csMnCipherNegotiated,
       "ciscoDot11csMIBConformance": ciscoDot11csMIBConformance,
       "ciscoDot11csMIBCompliances": ciscoDot11csMIBCompliances,
       "ciscoDot11csCompliance": ciscoDot11csCompliance,
       "ciscoDot11csMIBGroups": ciscoDot11csMIBGroups,
       "cDot11csConfigGlobalGroup": cDot11csConfigGlobalGroup,
       "cDot11csDescendantInGroup": cDot11csDescendantInGroup,
       "cDot11csMnGroup": cDot11csMnGroup,
       "cDot11csMIBNotifGroup": cDot11csMIBNotifGroup}
)
