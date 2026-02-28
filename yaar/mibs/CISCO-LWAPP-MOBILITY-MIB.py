# SNMP MIB module (CISCO-LWAPP-MOBILITY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-MOBILITY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:46:43 2026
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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoLwappMobilityMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576)
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIB.setRevisions(
        ("2020-10-05 00:00",
         "2019-11-11 00:00",
         "2019-04-25 00:00",
         "2018-05-28 00:00",
         "2018-04-24 00:00",
         "2017-04-27 00:00",
         "2014-04-01 00:00",
         "2010-08-23 00:00",
         "2006-07-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIB.setLastUpdated("202010050000Z")
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol tunnel from Light-weight LWAPP Access Points. This MIB provides configuration and status information about the 802.11 WLAN mobility. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected. Basic Service Set Identifier (BSSID) The identifier for the service set comprising of all the 802.11 stations under the control of one coordinating Access Point. This identifier happens to be the MAC address of the dot11 radio interface of the Access Point. The wireless clients that associate with the Access Point get the wired uplink through this particular dot11 interface. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the Central Controller. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Mobility Concept by which a Mobile Node can roam from one Access Point to another Access Point, across multiple Central Controllers, without need for repeated authentication. Mobility Group A set of Central Controllers which exchange Mobile Node's authentication information, so that the Mobile Node upon roaming need not re-authenticate. Mobility Anchor When a Central Controller in the Mobility Group is designated as Mobility Anchor, then all the Mobile Node's traffic is tunneled to it by other Controllers in the Mobility Group. Guest Tunneling (GT) The concept of designating a Central Controller in the Mobility Group as Mobility Anchor, so that all the Mobile Node's traffic is tunneled to it by other Controllers in the Mobility Group. Station Management (SMT) This term refers to the internal management of the 802.11 protocol operations by the AP to work cooperatively with the other APs and 802.11 devices in the network. Ethernet over Internet Protocol (EoIP) Ethernet over IP (EoIP) is a protocol that creates an Ethernet tunnel between two routers on top of an IP connection. The EoIP interface appears as an Ethernet interface. Reverse path filtering (RPF) Reverse path filtering (RPF) is a feature provided by most modern Internet Protocol routers, which may be used to reduce the risk of customers attacking other internet hosts. One of the problems network service providers face today is hackers generating packets with fake source IP addresses, a technique known as spoofing. This is often done in order to initiate a denial-of-service attack against another internet host or network. Since the source IP addresses of the incoming packets change, often randomly, and for every packet, the target of such an attack can't easily filter out the attacking packets. However, the source of the attack, i.e. the network service provider of the attacking host, has a simple way to stop such packets from ever leaving its network. A router always knows which networks are reachable via any of its interfaces. By checking the source IP address of all packets coming in via an interface against the networks known to be behind that interface, the router can simply drop packets that aren't supposed to come from there. Hence, reverse path filtering filters packets according to the 'reverse path' to their source address. If the path back to the source address does not match the path the packet is coming from, it is dropped. REFERENCE [1] Part 11 Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications. [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappMobilityMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappMobilityMIBNotifs = _CiscoLwappMobilityMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 0)
)
_CiscoLwappMobilityMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappMobilityMIBObjects = _CiscoLwappMobilityMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1)
)
_CLMobilityAnchorTable_Object = MibTable
cLMobilityAnchorTable = _CLMobilityAnchorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 1)
)
if mibBuilder.loadTexts:
    cLMobilityAnchorTable.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorTable.setDescription("This table represents the information about the 802.11 LWAPP Mobility Anchors on individual WLANs. +...............+ + + + ROUTER + + 10.16.1.1 + +...............+ .. . . . . . . . . . . 10.16.109.112 10.16.105.39 +......+ <<-------->> +......+ + + [3]CC2 tunnels + + + CC1 + MN1's traffic + CC2 + + + to Anchor CC1 + + +......+ using EoIP +......+ . . . Anchor Foreign . . . +......+ +......+ + + + + + AP1 + + AP2 + + + + + +......+ +......+ 'typhoon' . ^'typhoon' . | . [2] associates | . with AP2/CC2 | . | +......+ [1] +......+ + + moves to region + + + MN1 + ---------->>> + MN1 + + + serviced by AP2 + + +......+ +......+ 10.16.109.199 10.16.109.199 In the above diagram, Central Controllers CC1 and CC2 have been configured in a Mobility Group. Currently the Mobile Node 'MN1' obtains its IP from the Central Controller 'CC1' with which it first associates via WLAN 'typhoon' through Access Point 'AP1'. 'CC1' obtains DHCP address, say 10.16.109.199 for client 'MN1'. Now the client 'MN1' is identified by 10.16.109.199 for further communication with the network and the communication happens via 'CC1'. Since, 'CC1' and 'CC2' are in same mobility group, 'CC1' sends the authentication block of 'MN1' to 'CC2'. Central Controller 'CC2' has an associated Access Point 'AP2' which beams WLAN 'typhoon' and uses 10.16.105.0 / 255.255.255.0 subnet instead. Next, the Mobile Node 'MN1' moves out of range of 'AP1' and gets in to proximity with 'AP2' and continues to use WLAN 'typhoon'. 'CC2' locally authenticates 'MN1' against authentication block shared from 'CC1'. 'CC2' forwards all traffic from 'MN1' to router. This is called WLAN mobility. But hold on, 'CC2' uses 10.16.105.0 / 255.255.255.0 subnet for WLAN 'typhoon'. So we have two problems here : a> Traffic of 10.16.109.0 / 255.255.255.0 subnet has to be accessible from 10.16.105.0 / 255.255.255.0 subnet. b> Unnecessary overloading of 10.16.105.0 / 255.255.255.0 subnet by traffic from 10.16.109.0 / 255.255.255.0 subnet. How do we address these issues ?? If an EoIP tunnel can be established between 'CC1' and 'CC2' and 'CC1' sends all traffic bound to 'MN1', 10.16.109.199, on this tunnel to 'CC2', which in turn forwards it to 'MN1', then, above two subnet-problems are resolved. This is called Mobility Anchoring. 'CC1' is the Mobility Anchor and 'CC2' is the 'Foreign' for WLAN 'typhoon'. As per the configuration, user creates a MobilityAnchor entry in 'CC2' for WLAN 'typhoon' with IP address as 'CC1', i.e. 10.16.109.112. So, when 'MN1' connects to WLAN 'typhoon' via 'AP2', then 'CC2' establishes EoIP tunnel with 10.16.109.112 and forwards the packets to 'MN1'. Given the above example, the cLMobilityAnchorEntry on 'CC2' looks like : --------------------------------------------------------------- | MIB - ATTRIBUTES | ROW#1 | ROW#2 | --------------------------------------------------------------- | cLMobilityAnchorWlanProfileName | typhoon | | --------------------------------------------------------------- | cLMobilityAnchorSwitchIPAddress | 10.16.109.112 | | --------------------------------------------------------------- | cLMobilityAnchorStatus | up(4) | | --------------------------------------------------------------- | cLMobilityAnchorRowStatus | active(1) | | --------------------------------------------------------------- This feature has advantages for both security and load balancing. It can be used to restrict a WLAN to a single subnet, regardless of the MN's entry point into the network. A 'public' or guest WLAN can thus be accessed throughout an enterprise, but still is restricted to a specific subnet. It can also be used to provide some geographic load balancing, since the WLANs can represent a particular section of a building (i.e., engineering, marketing). Those groups can be 'anchored' on a particular subnet/switch rather than on the CC of first occurrence (i.e., the switch controlling the APs by the front door).")
_CLMobilityAnchorEntry_Object = MibTableRow
cLMobilityAnchorEntry = _CLMobilityAnchorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 1, 1)
)
cLMobilityAnchorEntry.setIndexNames(
    (0, "CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorWlanProfileName"),
    (0, "CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorSwitchIPAddress"),
)
if mibBuilder.loadTexts:
    cLMobilityAnchorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorEntry.setDescription("Each entry in this table provides information about one 802.11 LWAPP mobility anchor configured on a WLAN on this controller.")


class _CLMobilityAnchorWlanProfileName_Type(OctetString):
    """Custom type cLMobilityAnchorWlanProfileName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLMobilityAnchorWlanProfileName_Type.__name__ = "OctetString"
_CLMobilityAnchorWlanProfileName_Object = MibTableColumn
cLMobilityAnchorWlanProfileName = _CLMobilityAnchorWlanProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 1, 1, 1),
    _CLMobilityAnchorWlanProfileName_Type()
)
cLMobilityAnchorWlanProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLMobilityAnchorWlanProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorWlanProfileName.setDescription("This object represenst local WLAN-profile name to connect to guest/anchor switch.")
_CLMobilityAnchorSwitchIPAddress_Type = IpAddress
_CLMobilityAnchorSwitchIPAddress_Object = MibTableColumn
cLMobilityAnchorSwitchIPAddress = _CLMobilityAnchorSwitchIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 1, 1, 2),
    _CLMobilityAnchorSwitchIPAddress_Type()
)
cLMobilityAnchorSwitchIPAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLMobilityAnchorSwitchIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorSwitchIPAddress.setDescription("This object represents the guest/anchor switch IP address.")


class _CLMobilityAnchorStatus_Type(Bits):
    """Custom type cLMobilityAnchorStatus based on Bits"""
    namedValues = NamedValues(
        *(("controlpath", 0),
          ("datapath", 1))
    )

_CLMobilityAnchorStatus_Type.__name__ = "Bits"
_CLMobilityAnchorStatus_Object = MibTableColumn
cLMobilityAnchorStatus = _CLMobilityAnchorStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 1, 1, 3),
    _CLMobilityAnchorStatus_Type()
)
cLMobilityAnchorStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityAnchorStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorStatus.setDescription("This object represents operational and connectivity status of the mobility anchor. controlpath: When bit is set to '0', this means successive ICMP pings to the anchor have failed. When bit is set to '1', this means anchor is reachable and responding to ICMP pings. datapath: When bit is set to '0', this means successive EoIP pings to the anchor have failed. When bit is set to '1', this means anchor is reachable and responding to EoIP pings.")
_CLMobilityAnchorRowStatus_Type = RowStatus
_CLMobilityAnchorRowStatus_Object = MibTableColumn
cLMobilityAnchorRowStatus = _CLMobilityAnchorRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 1, 1, 4),
    _CLMobilityAnchorRowStatus_Type()
)
cLMobilityAnchorRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityAnchorRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLMobilityAnchorGlobalDot11Config_ObjectIdentity = ObjectIdentity
cLMobilityAnchorGlobalDot11Config = _CLMobilityAnchorGlobalDot11Config_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 2)
)


class _CLMobilityAnchorGroupKeepAliveNumber_Type(Integer32):
    """Custom type cLMobilityAnchorGroupKeepAliveNumber based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 20),
    )


_CLMobilityAnchorGroupKeepAliveNumber_Type.__name__ = "Integer32"
_CLMobilityAnchorGroupKeepAliveNumber_Object = MibScalar
cLMobilityAnchorGroupKeepAliveNumber = _CLMobilityAnchorGroupKeepAliveNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 2, 1),
    _CLMobilityAnchorGroupKeepAliveNumber_Type()
)
cLMobilityAnchorGroupKeepAliveNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityAnchorGroupKeepAliveNumber.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorGroupKeepAliveNumber.setDescription("This object specifies how many successive ping attempts to the anchor should fail before the anchor is declared DOWN.")


class _CLMobilityAnchorGroupKeepAliveInterval_Type(Integer32):
    """Custom type cLMobilityAnchorGroupKeepAliveInterval based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_CLMobilityAnchorGroupKeepAliveInterval_Type.__name__ = "Integer32"
_CLMobilityAnchorGroupKeepAliveInterval_Object = MibScalar
cLMobilityAnchorGroupKeepAliveInterval = _CLMobilityAnchorGroupKeepAliveInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 2, 2),
    _CLMobilityAnchorGroupKeepAliveInterval_Type()
)
cLMobilityAnchorGroupKeepAliveInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityAnchorGroupKeepAliveInterval.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorGroupKeepAliveInterval.setDescription("This object specifies the time interval (in seconds) between two consecutive ping attempts to an anchor.")
_CLMobilityAnchorSmtStatus_Type = TruthValue
_CLMobilityAnchorSmtStatus_Object = MibScalar
cLMobilityAnchorSmtStatus = _CLMobilityAnchorSmtStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 2, 3),
    _CLMobilityAnchorSmtStatus_Type()
)
cLMobilityAnchorSmtStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityAnchorSmtStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorSmtStatus.setDescription("This object specifies whether it allows user to enable or disable symmetric mobility tunneling for the controller. The controller provides inter-subnet mobility for clients roaming from one AP to another within a wireless LAN. This mobility is asymmetric in nature where the client traffic to the wired network is routed out directly via the 'foreign' controller. See the diagram above. This mechanism breaks when an upstream router has RPF enabled. In this case the client traffic will be dropped at the router because the RPF check ensures that the path back to the source address matches the path the packet is coming from. This attribute is aimed at addressing this issue. It will allow enabling 'Symmetric Mobility Tunneling' or 'Bi-directional Tunneling' for mobile clients such that all the client traffic is sent to the 'anchor' controller and go successfully through RPF check. When set to 'true', Symmetric Mobility Tunneling will be enabled on the Controller on next reset. When set to 'false', Symmetric Mobility Tunneling will be disabled on the Controller on next reset. After setting this attribute to the desired value, user should reset the Controller for the change to take effect.")
_CLMobilityAnchorCurrentSmt_Type = TruthValue
_CLMobilityAnchorCurrentSmt_Object = MibScalar
cLMobilityAnchorCurrentSmt = _CLMobilityAnchorCurrentSmt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 2, 4),
    _CLMobilityAnchorCurrentSmt_Type()
)
cLMobilityAnchorCurrentSmt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityAnchorCurrentSmt.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorCurrentSmt.setDescription("This object represents whether the Symmetric Mobility Tunneling is enabled or disabled on the controller. A value of 'true' indicates that Symmetric Mobility Tunneling is currently enabled on the controller. A value of 'false' indicates that Symmetric Mobility Tunneling is currently disabled on the controller.")


class _CLMobilityAnchorDscpValue_Type(Integer32):
    """Custom type cLMobilityAnchorDscpValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_CLMobilityAnchorDscpValue_Type.__name__ = "Integer32"
_CLMobilityAnchorDscpValue_Object = MibScalar
cLMobilityAnchorDscpValue = _CLMobilityAnchorDscpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 2, 5),
    _CLMobilityAnchorDscpValue_Type()
)
cLMobilityAnchorDscpValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityAnchorDscpValue.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorDscpValue.setDescription("This object specifies the intercontroller DSCP value.")
_CLMobilityTrapVariables_ObjectIdentity = ObjectIdentity
cLMobilityTrapVariables = _CLMobilityTrapVariables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 3)
)


class _CLMobilityAnchorWlanId_Type(Integer32):
    """Custom type cLMobilityAnchorWlanId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_CLMobilityAnchorWlanId_Type.__name__ = "Integer32"
_CLMobilityAnchorWlanId_Object = MibScalar
cLMobilityAnchorWlanId = _CLMobilityAnchorWlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 3, 1),
    _CLMobilityAnchorWlanId_Type()
)
cLMobilityAnchorWlanId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cLMobilityAnchorWlanId.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorWlanId.setDescription("This object represents index of the WLAN in the controller.")
_CLMobilityAnchorAddressType_Type = InetAddressType
_CLMobilityAnchorAddressType_Object = MibScalar
cLMobilityAnchorAddressType = _CLMobilityAnchorAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 3, 2),
    _CLMobilityAnchorAddressType_Type()
)
cLMobilityAnchorAddressType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cLMobilityAnchorAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorAddressType.setDescription("This object represents the guest/anchor switch address type.")
_CLMobilityAnchorAddress_Type = InetAddress
_CLMobilityAnchorAddress_Object = MibScalar
cLMobilityAnchorAddress = _CLMobilityAnchorAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 3, 3),
    _CLMobilityAnchorAddress_Type()
)
cLMobilityAnchorAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cLMobilityAnchorAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityAnchorAddress.setDescription("This object represents the guest/anchor switch address. The IP address is limited to IPv4 and IPv6.")
_CLMobilityMulticastGroupConfig_ObjectIdentity = ObjectIdentity
cLMobilityMulticastGroupConfig = _CLMobilityMulticastGroupConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 4)
)
_CLMobilityMulticastMessagingEnable_Type = TruthValue
_CLMobilityMulticastMessagingEnable_Object = MibScalar
cLMobilityMulticastMessagingEnable = _CLMobilityMulticastMessagingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 4, 1),
    _CLMobilityMulticastMessagingEnable_Type()
)
cLMobilityMulticastMessagingEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMulticastMessagingEnable.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMulticastMessagingEnable.setDescription("This object specifies whether the mobility multicast messaging feature is enabled or disabled on the controller. A value of 'true' indicates that multicast messaging among the mobility group members is enabled. A value of 'false' indicates that multicast messaging among the mobility group members is disabled.")
_CLMobilityMulticastGroupTable_Object = MibTable
cLMobilityMulticastGroupTable = _CLMobilityMulticastGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cLMobilityMulticastGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMulticastGroupTable.setDescription("This table is used to configure multicast group IP address per mobility group. Entries are added to the table when configuring multicast group IP address per mobility group.")
_CLMobilityMulticastGroupEntry_Object = MibTableRow
cLMobilityMulticastGroupEntry = _CLMobilityMulticastGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 4, 2, 1)
)
cLMobilityMulticastGroupEntry.setIndexNames(
    (0, "CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMacAddress"),
)
if mibBuilder.loadTexts:
    cLMobilityMulticastGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMulticastGroupEntry.setDescription("Each entry in this table provides information about multicast group IP address per mobility group.")
_CLMobilityGroupMacAddress_Type = MacAddress
_CLMobilityGroupMacAddress_Object = MibTableColumn
cLMobilityGroupMacAddress = _CLMobilityGroupMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 4, 2, 1, 1),
    _CLMobilityGroupMacAddress_Type()
)
cLMobilityGroupMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLMobilityGroupMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMacAddress.setDescription("This object represents the mobility group MAC address present on the controller.")
_CLMobilityMulticastGroupIPAddressType_Type = InetAddressType
_CLMobilityMulticastGroupIPAddressType_Object = MibTableColumn
cLMobilityMulticastGroupIPAddressType = _CLMobilityMulticastGroupIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 4, 2, 1, 2),
    _CLMobilityMulticastGroupIPAddressType_Type()
)
cLMobilityMulticastGroupIPAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMulticastGroupIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMulticastGroupIPAddressType.setDescription("This object specifies the multicast group IP address type. The IP address is limited to IPv4 and IPv6.")
_CLMobilityMulticastGroupIPAddress_Type = InetAddress
_CLMobilityMulticastGroupIPAddress_Object = MibTableColumn
cLMobilityMulticastGroupIPAddress = _CLMobilityMulticastGroupIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 4, 2, 1, 3),
    _CLMobilityMulticastGroupIPAddress_Type()
)
cLMobilityMulticastGroupIPAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMulticastGroupIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMulticastGroupIPAddress.setDescription("This object specifies the multicast group IP address per group. The IP address is limited to IPv4 and IPv6. The IP address should be reset only after disabling the mobility multicast mode (cLMobilityMulticastMessagingEnable).")
_CLMobilityGroupMembersTable_Object = MibTable
cLMobilityGroupMembersTable = _CLMobilityGroupMembersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5)
)
if mibBuilder.loadTexts:
    cLMobilityGroupMembersTable.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersTable.setDescription("This table represents the MWAR List (statically configured members of the mobility group). Entries are added to the table when configuring mobility group members.")
_CLMobilityGroupMembersEntry_Object = MibTableRow
cLMobilityGroupMembersEntry = _CLMobilityGroupMembersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1)
)
cLMobilityGroupMembersEntry.setIndexNames(
    (0, "CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMacAddress"),
)
if mibBuilder.loadTexts:
    cLMobilityGroupMembersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersEntry.setDescription("This object represents an entry (conceptual row) in the cLMobilityGroupMembers table.")
_CLMobilityGroupMemberIPAddressType_Type = InetAddressType
_CLMobilityGroupMemberIPAddressType_Object = MibTableColumn
cLMobilityGroupMemberIPAddressType = _CLMobilityGroupMemberIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 1),
    _CLMobilityGroupMemberIPAddressType_Type()
)
cLMobilityGroupMemberIPAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberIPAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberIPAddressType.setDescription("This object represents the IP address type of the mobility member IP address represented by cLMobilityGroupMemberIPAddress. The IP address is limited to IPv4 and IPv6. For clarity, this object is being deprecated in favor of the new read-write object 'cLMobilityGroupMemberAddressType.")
_CLMobilityGroupMemberIPAddress_Type = InetAddress
_CLMobilityGroupMemberIPAddress_Object = MibTableColumn
cLMobilityGroupMemberIPAddress = _CLMobilityGroupMemberIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 2),
    _CLMobilityGroupMemberIPAddress_Type()
)
cLMobilityGroupMemberIPAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberIPAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberIPAddress.setDescription("This object represents the IP address of the mobility member corresponding to cLMobilityGroupMacAddress. The IP address is limited to IPv4 and IPv6. For clarity, this object is being deprecated in favor of the new read-write object 'cLMobilityGroupMemberAddress.")


class _CLMobilityGroupMemberControlPathStatusUp_Type(TruthValue):
    """Custom type cLMobilityGroupMemberControlPathStatusUp based on TruthValue"""
    defaultValue = 2


_CLMobilityGroupMemberControlPathStatusUp_Type.__name__ = "TruthValue"
_CLMobilityGroupMemberControlPathStatusUp_Object = MibTableColumn
cLMobilityGroupMemberControlPathStatusUp = _CLMobilityGroupMemberControlPathStatusUp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 3),
    _CLMobilityGroupMemberControlPathStatusUp_Type()
)
cLMobilityGroupMemberControlPathStatusUp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberControlPathStatusUp.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberControlPathStatusUp.setDescription("This object represents the control path status of the mobility member corresponding to cLMobilityGroupMacAddress. A value of 'true' indicates that control path is up. A value of 'false' indicates that control path is down.")


class _CLMobilityGroupMemberDataPathStatusUp_Type(TruthValue):
    """Custom type cLMobilityGroupMemberDataPathStatusUp based on TruthValue"""
    defaultValue = 2


_CLMobilityGroupMemberDataPathStatusUp_Type.__name__ = "TruthValue"
_CLMobilityGroupMemberDataPathStatusUp_Object = MibTableColumn
cLMobilityGroupMemberDataPathStatusUp = _CLMobilityGroupMemberDataPathStatusUp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 4),
    _CLMobilityGroupMemberDataPathStatusUp_Type()
)
cLMobilityGroupMemberDataPathStatusUp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberDataPathStatusUp.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberDataPathStatusUp.setDescription("This object represents the data path status of the mobility member corresponding to cLMobilityGroupMacAddress. A value of 'true' indicates that data path is up. A value of 'false' indicates that data path is down.")


class _CLMobilityGroupMemberHashKey_Type(OctetString):
    """Custom type cLMobilityGroupMemberHashKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 40),
    )


_CLMobilityGroupMemberHashKey_Type.__name__ = "OctetString"
_CLMobilityGroupMemberHashKey_Object = MibTableColumn
cLMobilityGroupMemberHashKey = _CLMobilityGroupMemberHashKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 5),
    _CLMobilityGroupMemberHashKey_Type()
)
cLMobilityGroupMemberHashKey.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberHashKey.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberHashKey.setDescription("This object indicates the Hash key of the peer mobility member. It is a 40 hex digit value or 'none' to clear the previously configured hash key")
_CLMobilityGroupMemberAddressType_Type = InetAddressType
_CLMobilityGroupMemberAddressType_Object = MibTableColumn
cLMobilityGroupMemberAddressType = _CLMobilityGroupMemberAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 6),
    _CLMobilityGroupMemberAddressType_Type()
)
cLMobilityGroupMemberAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberAddressType.setDescription("This object specifies the IP address type of the mobility member IP address represented by cLMobilityGroupMemberIPAddress. The IP address is limited to IPv4 and IPv6.")
_CLMobilityGroupMemberAddress_Type = InetAddress
_CLMobilityGroupMemberAddress_Object = MibTableColumn
cLMobilityGroupMemberAddress = _CLMobilityGroupMemberAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 7),
    _CLMobilityGroupMemberAddress_Type()
)
cLMobilityGroupMemberAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberAddress.setDescription("This object specifies the IP address of the mobility member corresponding to cLMobilityGroupMacAddress. The IP address is limited to IPv4 and IPv6.")
_CLMobilityGroupMemberGroupName_Type = SnmpAdminString
_CLMobilityGroupMemberGroupName_Object = MibTableColumn
cLMobilityGroupMemberGroupName = _CLMobilityGroupMemberGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 8),
    _CLMobilityGroupMemberGroupName_Type()
)
cLMobilityGroupMemberGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberGroupName.setDescription("This object specifies member's group name. If left empty while adding a new group member, this assumes the default mobility group name of the switch.")
_CLMobilityGroupMemberRowStatus_Type = RowStatus
_CLMobilityGroupMemberRowStatus_Object = MibTableColumn
cLMobilityGroupMemberRowStatus = _CLMobilityGroupMemberRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 9),
    _CLMobilityGroupMemberRowStatus_Type()
)
cLMobilityGroupMemberRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")


class _CLMobilityGroupMemberDataDtls_Type(TruthValue):
    """Custom type cLMobilityGroupMemberDataDtls based on TruthValue"""
    defaultValue = 1


_CLMobilityGroupMemberDataDtls_Type.__name__ = "TruthValue"
_CLMobilityGroupMemberDataDtls_Object = MibTableColumn
cLMobilityGroupMemberDataDtls = _CLMobilityGroupMemberDataDtls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 10),
    _CLMobilityGroupMemberDataDtls_Type()
)
cLMobilityGroupMemberDataDtls.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberDataDtls.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberDataDtls.setDescription("This object specifies the data dtls status with a mobility member.Data DTLS modification can be performed once mobility member is created. A value of 'true' indicates that data DTLS is enabled. A value of 'false' indicates that data DTLS is disabled.")
_CLMobilityGroupMemberIPAddressTypeRev1_Type = InetAddressType
_CLMobilityGroupMemberIPAddressTypeRev1_Object = MibTableColumn
cLMobilityGroupMemberIPAddressTypeRev1 = _CLMobilityGroupMemberIPAddressTypeRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 11),
    _CLMobilityGroupMemberIPAddressTypeRev1_Type()
)
cLMobilityGroupMemberIPAddressTypeRev1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberIPAddressTypeRev1.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberIPAddressTypeRev1.setDescription("This object represents the public IP Address type of the mobility tunnel. The Ip address is limited to ipv4 and ipv6.")
_CLMobilityGroupMemberIPAddressRev1_Type = InetAddress
_CLMobilityGroupMemberIPAddressRev1_Object = MibTableColumn
cLMobilityGroupMemberIPAddressRev1 = _CLMobilityGroupMemberIPAddressRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 5, 1, 12),
    _CLMobilityGroupMemberIPAddressRev1_Type()
)
cLMobilityGroupMemberIPAddressRev1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberIPAddressRev1.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberIPAddressRev1.setDescription("This object represents the IP address of the mobility tunnel corresponding to cLMobilityGroupMemberIPAddressTypeRev1. The IP address is limited to IPv4 and IPv6.")
_CLMobilityForeignWlcMapTable_Object = MibTable
cLMobilityForeignWlcMapTable = _CLMobilityForeignWlcMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 6)
)
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapTable.setDescription("This table is used to create mappings of the foreign controller with the interface/interface group to be used, when clients are directly connected to the foreign controller send the DHCP request to the anchor controller.")
_CLMobilityForeignWlcMapEntry_Object = MibTableRow
cLMobilityForeignWlcMapEntry = _CLMobilityForeignWlcMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 6, 1)
)
cLMobilityForeignWlcMapEntry.setIndexNames(
    (0, "CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorWlanProfileName"),
    (0, "CISCO-LWAPP-MOBILITY-MIB", "cLMobilityForeignWlcMapMacAddress"),
)
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapEntry.setDescription("Each entry in this table represents a row in the cLMobilityForeignWlcIfMappingTable .Entries are added and deleted by explicit user driven action.")
_CLMobilityForeignWlcMapMacAddress_Type = MacAddress
_CLMobilityForeignWlcMapMacAddress_Object = MibTableColumn
cLMobilityForeignWlcMapMacAddress = _CLMobilityForeignWlcMapMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 6, 1, 1),
    _CLMobilityForeignWlcMapMacAddress_Type()
)
cLMobilityForeignWlcMapMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapMacAddress.setDescription("This object represents the MAC address of the foreign controller, to which the interface mapping is to be configured.")


class _CLMobilityForeignWlcMapIf_Type(SnmpAdminString):
    """Custom type cLMobilityForeignWlcMapIf based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CLMobilityForeignWlcMapIf_Type.__name__ = "SnmpAdminString"
_CLMobilityForeignWlcMapIf_Object = MibTableColumn
cLMobilityForeignWlcMapIf = _CLMobilityForeignWlcMapIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 6, 1, 2),
    _CLMobilityForeignWlcMapIf_Type()
)
cLMobilityForeignWlcMapIf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapIf.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapIf.setDescription("This object specifies name of the interface/interface group which would be used for the communication with the clients connected to the foreign controller, represented by cLMobilityForeignWlcMapMacAddress.")
_CLMobilityForeignWlcMapRowStatus_Type = RowStatus
_CLMobilityForeignWlcMapRowStatus_Object = MibTableColumn
cLMobilityForeignWlcMapRowStatus = _CLMobilityForeignWlcMapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 6, 1, 3),
    _CLMobilityForeignWlcMapRowStatus_Type()
)
cLMobilityForeignWlcMapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityForeignWlcMapRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLMobilityStats_ObjectIdentity = ObjectIdentity
cLMobilityStats = _CLMobilityStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 7)
)
_CLMobilityIncomingCount_Type = Counter32
_CLMobilityIncomingCount_Object = MibScalar
cLMobilityIncomingCount = _CLMobilityIncomingCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 7, 1),
    _CLMobilityIncomingCount_Type()
)
cLMobilityIncomingCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityIncomingCount.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityIncomingCount.setDescription("This object represents the number of successfully incoming inter-WLC roaming count for this WLC. If a client roams in from other WLC with the same SSID and successfully re-associated, the count should be increased.")
_CLMobilityOutgoingCount_Type = Counter32
_CLMobilityOutgoingCount_Object = MibScalar
cLMobilityOutgoingCount = _CLMobilityOutgoingCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 7, 2),
    _CLMobilityOutgoingCount_Type()
)
cLMobilityOutgoingCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityOutgoingCount.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityOutgoingCount.setDescription("This object represents the number of successfully outgoing inter-WLC roaming count for this WLC. If a client roams out to other WLC with the same SSID successfully, the count should be increased.")
_CiscoLwappMobilityMCGlobalObjects_ObjectIdentity = ObjectIdentity
ciscoLwappMobilityMCGlobalObjects = _CiscoLwappMobilityMCGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8)
)


class _CLMobilityMCMOEnableStatus_Type(TruthValue):
    """Custom type cLMobilityMCMOEnableStatus based on TruthValue"""
    defaultValue = 2


_CLMobilityMCMOEnableStatus_Type.__name__ = "TruthValue"
_CLMobilityMCMOEnableStatus_Object = MibScalar
cLMobilityMCMOEnableStatus = _CLMobilityMCMOEnableStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 1),
    _CLMobilityMCMOEnableStatus_Type()
)
cLMobilityMCMOEnableStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityMCMOEnableStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCMOEnableStatus.setDescription("This object represents the current status of the Mobility Oracle (MO). A value of 'true' indicates Mobility Oracle is enabled. A value of 'false' indicates Mobility Oracle (MO) is disabled.")


class _CLMobilityMCMOAdminEnableStatus_Type(TruthValue):
    """Custom type cLMobilityMCMOAdminEnableStatus based on TruthValue"""
    defaultValue = 2


_CLMobilityMCMOAdminEnableStatus_Type.__name__ = "TruthValue"
_CLMobilityMCMOAdminEnableStatus_Object = MibScalar
cLMobilityMCMOAdminEnableStatus = _CLMobilityMCMOAdminEnableStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 2),
    _CLMobilityMCMOAdminEnableStatus_Type()
)
cLMobilityMCMOAdminEnableStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCMOAdminEnableStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCMOAdminEnableStatus.setDescription("This object allows the user to enable or disable MO mode. A value of 'true' indicates both Mobility Oracle (MO) is enabled. A value of 'false' indicates Mobility Oracle (MO) is disabled. Please note that cLMobilityMOEnableStatus (operational value) can be false even if cLMobilityMOAdminEnableStatus is true.")


class _CLMobilityMCEnableStatus_Type(TruthValue):
    """Custom type cLMobilityMCEnableStatus based on TruthValue"""
    defaultValue = 2


_CLMobilityMCEnableStatus_Type.__name__ = "TruthValue"
_CLMobilityMCEnableStatus_Object = MibScalar
cLMobilityMCEnableStatus = _CLMobilityMCEnableStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 3),
    _CLMobilityMCEnableStatus_Type()
)
cLMobilityMCEnableStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityMCEnableStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCEnableStatus.setDescription("This object represents the current status of Mobility Controller (MC). The controller can operate either in MC/MA or MA only mode. A value of 'true' indicates both Mobility Controller (MC) is enabled. A value of 'false' indicates Mobility Controller (MC) is disabled.")


class _CLMobilityMCAdminEnableStatus_Type(TruthValue):
    """Custom type cLMobilityMCAdminEnableStatus based on TruthValue"""
    defaultValue = 2


_CLMobilityMCAdminEnableStatus_Type.__name__ = "TruthValue"
_CLMobilityMCAdminEnableStatus_Object = MibScalar
cLMobilityMCAdminEnableStatus = _CLMobilityMCAdminEnableStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 4),
    _CLMobilityMCAdminEnableStatus_Type()
)
cLMobilityMCAdminEnableStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCAdminEnableStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCAdminEnableStatus.setDescription("This object allows the user to enable or disable MC mode. The controller can operate either in MC/MA or MA only mode. A value of 'true' indicates both Mobility Controller (MC) is enabled. A value of 'false' indicates Mobility Controller (MC) is disabled. Please note that cLMobilityMCEnableStatus (operational value) can be false even if cLMobilityMCAdminEnableStatus is true.")


class _CLMobilityMCMulticastMode_Type(TruthValue):
    """Custom type cLMobilityMCMulticastMode based on TruthValue"""
    defaultValue = 2


_CLMobilityMCMulticastMode_Type.__name__ = "TruthValue"
_CLMobilityMCMulticastMode_Object = MibScalar
cLMobilityMCMulticastMode = _CLMobilityMCMulticastMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 5),
    _CLMobilityMCMulticastMode_Type()
)
cLMobilityMCMulticastMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCMulticastMode.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCMulticastMode.setDescription("This object allows the user to enable or disable multicast mode. A value of 'true' indicates Multicast mode is enabled. A value of 'false' indicates Multicast mode is disabled.")


class _CLMobilityMCKeepAliveCount_Type(Unsigned32):
    """Custom type cLMobilityMCKeepAliveCount based on Unsigned32"""
    defaultValue = 3


_CLMobilityMCKeepAliveCount_Type.__name__ = "Unsigned32"
_CLMobilityMCKeepAliveCount_Object = MibScalar
cLMobilityMCKeepAliveCount = _CLMobilityMCKeepAliveCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 6),
    _CLMobilityMCKeepAliveCount_Type()
)
cLMobilityMCKeepAliveCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCKeepAliveCount.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCKeepAliveCount.setDescription("This object represents the keep alive count. If keep alive response is not received consecutively for N (keep alive count) times, the mobility link is declared as down. Valid value ranges from 3 to 20.")


class _CLMobilityMCKeepAliveInterval_Type(Unsigned32):
    """Custom type cLMobilityMCKeepAliveInterval based on Unsigned32"""
    defaultValue = 10


_CLMobilityMCKeepAliveInterval_Type.__name__ = "Unsigned32"
_CLMobilityMCKeepAliveInterval_Object = MibScalar
cLMobilityMCKeepAliveInterval = _CLMobilityMCKeepAliveInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 7),
    _CLMobilityMCKeepAliveInterval_Type()
)
cLMobilityMCKeepAliveInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCKeepAliveInterval.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCKeepAliveInterval.setDescription("Each MC sends periodically keep alive packet to other mobility devices (MA or MC). This object represents the keep alive interval. This object is valid for MC, not MA. Valid value ranges from 1 to 30.")


class _CLMobilityMCDscpValue_Type(Unsigned32):
    """Custom type cLMobilityMCDscpValue based on Unsigned32"""
    defaultValue = 0


_CLMobilityMCDscpValue_Type.__name__ = "Unsigned32"
_CLMobilityMCDscpValue_Object = MibScalar
cLMobilityMCDscpValue = _CLMobilityMCDscpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 8),
    _CLMobilityMCDscpValue_Type()
)
cLMobilityMCDscpValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCDscpValue.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCDscpValue.setDescription("This object represents the Differentiated Services Code Point (DSCP) value. Here it is used for classifying and managing mobility control packets and providing quality of service (QoS) on IP networks. Valid value ranges from 0 to 63.")
_CLMobilityMCMOPublicAddressType_Type = InetAddressType
_CLMobilityMCMOPublicAddressType_Object = MibScalar
cLMobilityMCMOPublicAddressType = _CLMobilityMCMOPublicAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 9),
    _CLMobilityMCMOPublicAddressType_Type()
)
cLMobilityMCMOPublicAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCMOPublicAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCMOPublicAddressType.setDescription("This object represents the MO's public IP address type.")
_CLMobilityMCMOPublicAddress_Type = InetAddress
_CLMobilityMCMOPublicAddress_Object = MibScalar
cLMobilityMCMOPublicAddress = _CLMobilityMCMOPublicAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 10),
    _CLMobilityMCMOPublicAddress_Type()
)
cLMobilityMCMOPublicAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCMOPublicAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCMOPublicAddress.setDescription("This object represents the MO's public IP address.")
_CLMobilityMCApCountLicensesInUse_Type = Unsigned32
_CLMobilityMCApCountLicensesInUse_Object = MibScalar
cLMobilityMCApCountLicensesInUse = _CLMobilityMCApCountLicensesInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 11),
    _CLMobilityMCApCountLicensesInUse_Type()
)
cLMobilityMCApCountLicensesInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityMCApCountLicensesInUse.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCApCountLicensesInUse.setDescription("This object represents the total APs directly associated with this MC and its MAs.")
_CLMobilityMCOwnGroupMulticastAddressType_Type = InetAddressType
_CLMobilityMCOwnGroupMulticastAddressType_Object = MibScalar
cLMobilityMCOwnGroupMulticastAddressType = _CLMobilityMCOwnGroupMulticastAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 12),
    _CLMobilityMCOwnGroupMulticastAddressType_Type()
)
cLMobilityMCOwnGroupMulticastAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCOwnGroupMulticastAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCOwnGroupMulticastAddressType.setDescription("This object represents the multicast IP address type of its own mobility group.")
_CLMobilityMCOwnGroupMulticastAddress_Type = InetAddress
_CLMobilityMCOwnGroupMulticastAddress_Object = MibScalar
cLMobilityMCOwnGroupMulticastAddress = _CLMobilityMCOwnGroupMulticastAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 13),
    _CLMobilityMCOwnGroupMulticastAddress_Type()
)
cLMobilityMCOwnGroupMulticastAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCOwnGroupMulticastAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCOwnGroupMulticastAddress.setDescription("This object represents the multicast IPv4 address of its own mobility group.")
_CLMobilityMCMobilityGroupName_Type = SnmpAdminString
_CLMobilityMCMobilityGroupName_Object = MibScalar
cLMobilityMCMobilityGroupName = _CLMobilityMCMobilityGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 14),
    _CLMobilityMCMobilityGroupName_Type()
)
cLMobilityMCMobilityGroupName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCMobilityGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCMobilityGroupName.setDescription("This object represents the name for this mobility group.")
_CLMobilityMCMONumberOfClients_Type = Unsigned32
_CLMobilityMCMONumberOfClients_Object = MibScalar
cLMobilityMCMONumberOfClients = _CLMobilityMCMONumberOfClients_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 15),
    _CLMobilityMCMONumberOfClients_Type()
)
cLMobilityMCMONumberOfClients.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityMCMONumberOfClients.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCMONumberOfClients.setDescription("This object represents the total number of clients reported by MO.")
_CLMobilityMCNumberOfMCs_Type = Unsigned32
_CLMobilityMCNumberOfMCs_Object = MibScalar
cLMobilityMCNumberOfMCs = _CLMobilityMCNumberOfMCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 16),
    _CLMobilityMCNumberOfMCs_Type()
)
cLMobilityMCNumberOfMCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityMCNumberOfMCs.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCNumberOfMCs.setDescription("This object represents the total number of MCs.")
_CLMobilityMCTotalNumberOfReportedAPs_Type = Unsigned32
_CLMobilityMCTotalNumberOfReportedAPs_Object = MibScalar
cLMobilityMCTotalNumberOfReportedAPs = _CLMobilityMCTotalNumberOfReportedAPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 17),
    _CLMobilityMCTotalNumberOfReportedAPs_Type()
)
cLMobilityMCTotalNumberOfReportedAPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityMCTotalNumberOfReportedAPs.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCTotalNumberOfReportedAPs.setDescription("This object represents the total number of APs reported by this MC, its peer MCs and its MAs.")
_CLMobilityMCNumberOfReportedAPsInSubDomain_Type = Unsigned32
_CLMobilityMCNumberOfReportedAPsInSubDomain_Object = MibScalar
cLMobilityMCNumberOfReportedAPsInSubDomain = _CLMobilityMCNumberOfReportedAPsInSubDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 18),
    _CLMobilityMCNumberOfReportedAPsInSubDomain_Type()
)
cLMobilityMCNumberOfReportedAPsInSubDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityMCNumberOfReportedAPsInSubDomain.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCNumberOfReportedAPsInSubDomain.setDescription("This object represents the total number of APs reported by this MC and its MAs.")
_CLMobilityMCMacAddress_Type = MacAddress
_CLMobilityMCMacAddress_Object = MibScalar
cLMobilityMCMacAddress = _CLMobilityMCMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 8, 19),
    _CLMobilityMCMacAddress_Type()
)
cLMobilityMCMacAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLMobilityMCMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityMCMacAddress.setDescription("This object represents the mac address of its own mobility group.")
_CLMobilityGroupMembersOperTable_Object = MibTable
cLMobilityGroupMembersOperTable = _CLMobilityGroupMembersOperTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 9)
)
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperTable.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperTable.setDescription("This object represents the MWAR List (statically configured members of the mobility group).Entries are created to the table when configuring mobility group members.")
_CLMobilityGroupMembersOperEntry_Object = MibTableRow
cLMobilityGroupMembersOperEntry = _CLMobilityGroupMembersOperEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 9, 1)
)
cLMobilityGroupMembersOperEntry.setIndexNames(
    (0, "CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMembersOperNodeAddressType"),
    (0, "CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMembersOperNodeAddress"),
)
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperEntry.setDescription("This object represents an Entry (conceptual row) in the cLMobilityGroupMembersOper table.")
_CLMobilityGroupMembersOperNodeAddressType_Type = InetAddressType
_CLMobilityGroupMembersOperNodeAddressType_Object = MibTableColumn
cLMobilityGroupMembersOperNodeAddressType = _CLMobilityGroupMembersOperNodeAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 9, 1, 1),
    _CLMobilityGroupMembersOperNodeAddressType_Type()
)
cLMobilityGroupMembersOperNodeAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperNodeAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperNodeAddressType.setDescription("This object represents the IP Address type of the mobility member")


class _CLMobilityGroupMembersOperNodeAddress_Type(InetAddress):
    """Custom type cLMobilityGroupMembersOperNodeAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_CLMobilityGroupMembersOperNodeAddress_Type.__name__ = "InetAddress"
_CLMobilityGroupMembersOperNodeAddress_Object = MibTableColumn
cLMobilityGroupMembersOperNodeAddress = _CLMobilityGroupMembersOperNodeAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 9, 1, 2),
    _CLMobilityGroupMembersOperNodeAddress_Type()
)
cLMobilityGroupMembersOperNodeAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperNodeAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperNodeAddress.setDescription("This object represents the IP Address of the mobility member This object support for only IPv4 and IPv6 addresses and so the size can be either 4 or 16 bytes.")
_CLMobilityGroupMembersOperTunnelStatus_Type = Integer32
_CLMobilityGroupMembersOperTunnelStatus_Object = MibTableColumn
cLMobilityGroupMembersOperTunnelStatus = _CLMobilityGroupMembersOperTunnelStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 9, 1, 3),
    _CLMobilityGroupMembersOperTunnelStatus_Type()
)
cLMobilityGroupMembersOperTunnelStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperTunnelStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperTunnelStatus.setDescription("This object represents the tunnel status of the mobility member corresponding to cLMobilityGroupMembersOperNodeAddress.")
_CLMobilityGroupMembersOperDataPathStatus_Type = TruthValue
_CLMobilityGroupMembersOperDataPathStatus_Object = MibTableColumn
cLMobilityGroupMembersOperDataPathStatus = _CLMobilityGroupMembersOperDataPathStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 9, 1, 4),
    _CLMobilityGroupMembersOperDataPathStatus_Type()
)
cLMobilityGroupMembersOperDataPathStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperDataPathStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperDataPathStatus.setDescription("This object represents the data path status of the mobility member corresponding to cLMobilityGroupMembersOperNodeAddress.")
_CLMobilityGroupMembersOperControlPathStatus_Type = TruthValue
_CLMobilityGroupMembersOperControlPathStatus_Object = MibTableColumn
cLMobilityGroupMembersOperControlPathStatus = _CLMobilityGroupMembersOperControlPathStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 1, 9, 1, 5),
    _CLMobilityGroupMembersOperControlPathStatus_Type()
)
cLMobilityGroupMembersOperControlPathStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperControlPathStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMembersOperControlPathStatus.setDescription("This object represents the control path status of the mobility member corresponding to cLMobilityGroupMembersOperNodeAddress.")
_CiscoLwappMobilityMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappMobilityMIBConform = _CiscoLwappMobilityMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2)
)
_CiscoLwappMobilityMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappMobilityMIBCompliances = _CiscoLwappMobilityMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 1)
)
_CiscoLwappMobilityMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappMobilityMIBGroups = _CiscoLwappMobilityMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2)
)

# Managed Objects groups

cLNplus1RedundancyRev01ConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 1)
)
cLNplus1RedundancyRev01ConfigGroup.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorGroupKeepAliveNumber"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorGroupKeepAliveInterval"))
)
if mibBuilder.loadTexts:
    cLNplus1RedundancyRev01ConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLNplus1RedundancyRev01ConfigGroup.setDescription("This is a collection of objects which can configured to control functional parameters of guest tunneling N+1 redundancy feature.")

cLNplus1RedundancyRev01StatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 2)
)
cLNplus1RedundancyRev01StatusGroup.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorRowStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorWlanId"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddress"))
)
if mibBuilder.loadTexts:
    cLNplus1RedundancyRev01StatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLNplus1RedundancyRev01StatusGroup.setDescription("This collection of objects represents the information about the general status attributes of guest tunneling N+1 redundancy feature.")

cLSymmetricTunnelingRev01ConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 4)
)
cLSymmetricTunnelingRev01ConfigGroup.setObjects(
    ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorSmtStatus")
)
if mibBuilder.loadTexts:
    cLSymmetricTunnelingRev01ConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLSymmetricTunnelingRev01ConfigGroup.setDescription("This is a collection of objects which can be configured to control functional parameters of symmetric mobility tunneling feature.")

cLSymmetricTunnelingRev01StatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 5)
)
cLSymmetricTunnelingRev01StatusGroup.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorCurrentSmt"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorDscpValue"))
)
if mibBuilder.loadTexts:
    cLSymmetricTunnelingRev01StatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLSymmetricTunnelingRev01StatusGroup.setDescription("This collection of objects represents the information about the general status attributes of symmetric tunneling feature.")

cLMobilityGroupRev01ConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 6)
)
cLMobilityGroupRev01ConfigGroup.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMulticastMessagingEnable"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMulticastGroupIPAddress"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMulticastGroupIPAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberIPAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberIPAddress"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberControlPathStatusUp"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberDataPathStatusUp"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityForeignWlcMapIf"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityForeignWlcMapRowStatus"))
)
if mibBuilder.loadTexts:
    cLMobilityGroupRev01ConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cLMobilityGroupRev01ConfigGroup.setDescription("This collection of objects represents the information about the mobility groups and the interface mappings with foreign controllers.")

cLMobilityGroupMemberRev02StatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 7)
)
cLMobilityGroupMemberRev02StatusGroup.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMulticastGroupIPAddress"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMulticastGroupIPAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberControlPathStatusUp"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberDataPathStatusUp"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityIncomingCount"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityOutgoingCount"))
)
if mibBuilder.loadTexts:
    cLMobilityGroupMemberRev02StatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberRev02StatusGroup.setDescription("This collection of objects represents the information about the Global Mobility Group Configuration of WLC.")

cLMobilityGroupMemberRev02ConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 8)
)
cLMobilityGroupMemberRev02ConfigGroup.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMulticastMessagingEnable"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMulticastGroupIPAddress"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMulticastGroupIPAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberControlPathStatusUp"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberDataPathStatusUp"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberHashKey"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberAddress"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberGroupName"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberRowStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityForeignWlcMapIf"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityForeignWlcMapRowStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberDataDtls"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberIPAddressTypeRev1"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberIPAddressRev1"))
)
if mibBuilder.loadTexts:
    cLMobilityGroupMemberRev02ConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberRev02ConfigGroup.setDescription("This is a collection of objects which can configured to Global Mobility Group Configuration of WLC.")

cLMobilityGroupMemberGlobalParametersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 9)
)
cLMobilityGroupMemberGlobalParametersGroup.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCMOEnableStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCMOAdminEnableStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCEnableStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCAdminEnableStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCMulticastMode"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCKeepAliveCount"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCKeepAliveInterval"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCDscpValue"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCMOPublicAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCMOPublicAddress"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCApCountLicensesInUse"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCOwnGroupMulticastAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCOwnGroupMulticastAddress"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCMobilityGroupName"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCMONumberOfClients"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCNumberOfMCs"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCTotalNumberOfReportedAPs"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCNumberOfReportedAPsInSubDomain"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityMCMacAddress"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMembersOperControlPathStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMembersOperTunnelStatus"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMembersOperDataPathStatus"))
)
if mibBuilder.loadTexts:
    cLMobilityGroupMemberGlobalParametersGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLMobilityGroupMemberGlobalParametersGroup.setDescription("This is a collection of objects which can configured to Global Mobility Group Configuration of WLC.")


# Notification objects

ciscoLwappMobilityAnchorControlPathDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 0, 1)
)
ciscoLwappMobilityAnchorControlPathDown.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddress"))
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityAnchorControlPathDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityAnchorControlPathDown.setDescription("This trap will be generated by the controller when, successive ICMP ping attempts to the anchor fails and the anchor is conclusively down. Variable cLMobilityAnchorAddress denotes the IP address of the anchor.")

ciscoLwappMobilityAnchorControlPathUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 0, 2)
)
ciscoLwappMobilityAnchorControlPathUp.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddress"))
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityAnchorControlPathUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityAnchorControlPathUp.setDescription("This trap will be generated by the controller when, ICMP ping to the anchor is restored and anchor is conclusively up. Variable cLMobilityAnchorAddress denotes the IP address of the anchor.")

ciscoLwappMobilityAnchorDataPathDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 0, 3)
)
ciscoLwappMobilityAnchorDataPathDown.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddress"))
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityAnchorDataPathDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityAnchorDataPathDown.setDescription("This trap will be generated by the controller when, successive EoIP ping attempts to the anchor fails and the anchor is conclusively down. Variable cLMobilityAnchorAddress denotes the IP address of the anchor.")

ciscoLwappMobilityAnchorDataPathUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 0, 4)
)
ciscoLwappMobilityAnchorDataPathUp.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddressType"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorAddress"))
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityAnchorDataPathUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityAnchorDataPathUp.setDescription("This trap will be generated by the controller when, EoIP ping to the anchor is restored and anchor is conclusively up. Variable cLMobilityAnchorAddress denotes the IP address of the anchor.")

ciscoLwappMobilityAllAnchorsOnWlanDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 0, 5)
)
ciscoLwappMobilityAllAnchorsOnWlanDown.setObjects(
    ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorWlanId")
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityAllAnchorsOnWlanDown.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityAllAnchorsOnWlanDown.setDescription("This trap will be generated by the controller when, successive EoIP ping attempts to all the anchors on WLAN, denoted by cLMobilityAnchorWlanId, fails and all the anchors are conclusively down.")

ciscoLwappMobilityOneAnchorOnWlanUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 0, 6)
)
ciscoLwappMobilityOneAnchorOnWlanUp.setObjects(
    ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityAnchorWlanId")
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityOneAnchorOnWlanUp.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityOneAnchorOnWlanUp.setDescription("This trap will be generated by the controller when, successive EoIP and UDP ping to atleast one anchor on the WLAN, denoted by cLMobilityAnchorWlanId, is restored and anchor is conclusively up.")


# Notifications groups

cLNplus1RedundancyRev01NotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 3)
)
cLNplus1RedundancyRev01NotifsGroup.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityAnchorControlPathDown"),
        ("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityAnchorControlPathUp"),
        ("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityAnchorDataPathDown"),
        ("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityAnchorDataPathUp"),
        ("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityAllAnchorsOnWlanDown"),
        ("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityOneAnchorOnWlanUp"))
)
if mibBuilder.loadTexts:
    cLNplus1RedundancyRev01NotifsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cLNplus1RedundancyRev01NotifsGroup.setDescription("This is a collection of notifications about the general functional behavior of guest tunneling N+1 redundancy feature.")

cLNplus1RedundancyRev02NotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 2, 10)
)
cLNplus1RedundancyRev02NotifsGroup.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityAnchorControlPathDown"),
        ("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityAnchorControlPathUp"),
        ("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityAnchorDataPathDown"),
        ("CISCO-LWAPP-MOBILITY-MIB", "ciscoLwappMobilityAnchorDataPathUp"))
)
if mibBuilder.loadTexts:
    cLNplus1RedundancyRev02NotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cLNplus1RedundancyRev02NotifsGroup.setDescription("This is a collection of notifications about the general functional behavior of guest tunneling N+1 redundancy feature.")


# Agent capabilities


# Module compliance

ciscoLwappMobilityMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 1, 1)
)
ciscoLwappMobilityMIBCompliance.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01NotifsGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01StatusGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappMobilityMIB module.")

ciscoLwappMobilityMIBComplianceRev01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 1, 2)
)
ciscoLwappMobilityMIBComplianceRev01.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01NotifsGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupRev01ConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBComplianceRev01.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBComplianceRev01.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappMobilityMIB module.")

ciscoLwappMobilityMIBComplianceRev02 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 1, 3)
)
ciscoLwappMobilityMIBComplianceRev02.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01NotifsGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberRev02ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberRev02StatusGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBComplianceRev02.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBComplianceRev02.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappMobilityMIB module.")

ciscoLwappMobilityMIBComplianceRev03 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 1, 4)
)
ciscoLwappMobilityMIBComplianceRev03.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01NotifsGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberRev02ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberRev02StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberGlobalParametersGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBComplianceRev03.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBComplianceRev03.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappMobilityMIB module.")

ciscoLwappMobilityMIBComplianceRev04 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 576, 2, 1, 5)
)
ciscoLwappMobilityMIBComplianceRev04.setObjects(
      *(("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev01StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLNplus1RedundancyRev02NotifsGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLSymmetricTunnelingRev01StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberRev02ConfigGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberRev02StatusGroup"),
        ("CISCO-LWAPP-MOBILITY-MIB", "cLMobilityGroupMemberGlobalParametersGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBComplianceRev04.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappMobilityMIBComplianceRev04.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappMobilityMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-MOBILITY-MIB",
    **{"ciscoLwappMobilityMIB": ciscoLwappMobilityMIB,
       "ciscoLwappMobilityMIBNotifs": ciscoLwappMobilityMIBNotifs,
       "ciscoLwappMobilityAnchorControlPathDown": ciscoLwappMobilityAnchorControlPathDown,
       "ciscoLwappMobilityAnchorControlPathUp": ciscoLwappMobilityAnchorControlPathUp,
       "ciscoLwappMobilityAnchorDataPathDown": ciscoLwappMobilityAnchorDataPathDown,
       "ciscoLwappMobilityAnchorDataPathUp": ciscoLwappMobilityAnchorDataPathUp,
       "ciscoLwappMobilityAllAnchorsOnWlanDown": ciscoLwappMobilityAllAnchorsOnWlanDown,
       "ciscoLwappMobilityOneAnchorOnWlanUp": ciscoLwappMobilityOneAnchorOnWlanUp,
       "ciscoLwappMobilityMIBObjects": ciscoLwappMobilityMIBObjects,
       "cLMobilityAnchorTable": cLMobilityAnchorTable,
       "cLMobilityAnchorEntry": cLMobilityAnchorEntry,
       "cLMobilityAnchorWlanProfileName": cLMobilityAnchorWlanProfileName,
       "cLMobilityAnchorSwitchIPAddress": cLMobilityAnchorSwitchIPAddress,
       "cLMobilityAnchorStatus": cLMobilityAnchorStatus,
       "cLMobilityAnchorRowStatus": cLMobilityAnchorRowStatus,
       "cLMobilityAnchorGlobalDot11Config": cLMobilityAnchorGlobalDot11Config,
       "cLMobilityAnchorGroupKeepAliveNumber": cLMobilityAnchorGroupKeepAliveNumber,
       "cLMobilityAnchorGroupKeepAliveInterval": cLMobilityAnchorGroupKeepAliveInterval,
       "cLMobilityAnchorSmtStatus": cLMobilityAnchorSmtStatus,
       "cLMobilityAnchorCurrentSmt": cLMobilityAnchorCurrentSmt,
       "cLMobilityAnchorDscpValue": cLMobilityAnchorDscpValue,
       "cLMobilityTrapVariables": cLMobilityTrapVariables,
       "cLMobilityAnchorWlanId": cLMobilityAnchorWlanId,
       "cLMobilityAnchorAddressType": cLMobilityAnchorAddressType,
       "cLMobilityAnchorAddress": cLMobilityAnchorAddress,
       "cLMobilityMulticastGroupConfig": cLMobilityMulticastGroupConfig,
       "cLMobilityMulticastMessagingEnable": cLMobilityMulticastMessagingEnable,
       "cLMobilityMulticastGroupTable": cLMobilityMulticastGroupTable,
       "cLMobilityMulticastGroupEntry": cLMobilityMulticastGroupEntry,
       "cLMobilityGroupMacAddress": cLMobilityGroupMacAddress,
       "cLMobilityMulticastGroupIPAddressType": cLMobilityMulticastGroupIPAddressType,
       "cLMobilityMulticastGroupIPAddress": cLMobilityMulticastGroupIPAddress,
       "cLMobilityGroupMembersTable": cLMobilityGroupMembersTable,
       "cLMobilityGroupMembersEntry": cLMobilityGroupMembersEntry,
       "cLMobilityGroupMemberIPAddressType": cLMobilityGroupMemberIPAddressType,
       "cLMobilityGroupMemberIPAddress": cLMobilityGroupMemberIPAddress,
       "cLMobilityGroupMemberControlPathStatusUp": cLMobilityGroupMemberControlPathStatusUp,
       "cLMobilityGroupMemberDataPathStatusUp": cLMobilityGroupMemberDataPathStatusUp,
       "cLMobilityGroupMemberHashKey": cLMobilityGroupMemberHashKey,
       "cLMobilityGroupMemberAddressType": cLMobilityGroupMemberAddressType,
       "cLMobilityGroupMemberAddress": cLMobilityGroupMemberAddress,
       "cLMobilityGroupMemberGroupName": cLMobilityGroupMemberGroupName,
       "cLMobilityGroupMemberRowStatus": cLMobilityGroupMemberRowStatus,
       "cLMobilityGroupMemberDataDtls": cLMobilityGroupMemberDataDtls,
       "cLMobilityGroupMemberIPAddressTypeRev1": cLMobilityGroupMemberIPAddressTypeRev1,
       "cLMobilityGroupMemberIPAddressRev1": cLMobilityGroupMemberIPAddressRev1,
       "cLMobilityForeignWlcMapTable": cLMobilityForeignWlcMapTable,
       "cLMobilityForeignWlcMapEntry": cLMobilityForeignWlcMapEntry,
       "cLMobilityForeignWlcMapMacAddress": cLMobilityForeignWlcMapMacAddress,
       "cLMobilityForeignWlcMapIf": cLMobilityForeignWlcMapIf,
       "cLMobilityForeignWlcMapRowStatus": cLMobilityForeignWlcMapRowStatus,
       "cLMobilityStats": cLMobilityStats,
       "cLMobilityIncomingCount": cLMobilityIncomingCount,
       "cLMobilityOutgoingCount": cLMobilityOutgoingCount,
       "ciscoLwappMobilityMCGlobalObjects": ciscoLwappMobilityMCGlobalObjects,
       "cLMobilityMCMOEnableStatus": cLMobilityMCMOEnableStatus,
       "cLMobilityMCMOAdminEnableStatus": cLMobilityMCMOAdminEnableStatus,
       "cLMobilityMCEnableStatus": cLMobilityMCEnableStatus,
       "cLMobilityMCAdminEnableStatus": cLMobilityMCAdminEnableStatus,
       "cLMobilityMCMulticastMode": cLMobilityMCMulticastMode,
       "cLMobilityMCKeepAliveCount": cLMobilityMCKeepAliveCount,
       "cLMobilityMCKeepAliveInterval": cLMobilityMCKeepAliveInterval,
       "cLMobilityMCDscpValue": cLMobilityMCDscpValue,
       "cLMobilityMCMOPublicAddressType": cLMobilityMCMOPublicAddressType,
       "cLMobilityMCMOPublicAddress": cLMobilityMCMOPublicAddress,
       "cLMobilityMCApCountLicensesInUse": cLMobilityMCApCountLicensesInUse,
       "cLMobilityMCOwnGroupMulticastAddressType": cLMobilityMCOwnGroupMulticastAddressType,
       "cLMobilityMCOwnGroupMulticastAddress": cLMobilityMCOwnGroupMulticastAddress,
       "cLMobilityMCMobilityGroupName": cLMobilityMCMobilityGroupName,
       "cLMobilityMCMONumberOfClients": cLMobilityMCMONumberOfClients,
       "cLMobilityMCNumberOfMCs": cLMobilityMCNumberOfMCs,
       "cLMobilityMCTotalNumberOfReportedAPs": cLMobilityMCTotalNumberOfReportedAPs,
       "cLMobilityMCNumberOfReportedAPsInSubDomain": cLMobilityMCNumberOfReportedAPsInSubDomain,
       "cLMobilityMCMacAddress": cLMobilityMCMacAddress,
       "cLMobilityGroupMembersOperTable": cLMobilityGroupMembersOperTable,
       "cLMobilityGroupMembersOperEntry": cLMobilityGroupMembersOperEntry,
       "cLMobilityGroupMembersOperNodeAddressType": cLMobilityGroupMembersOperNodeAddressType,
       "cLMobilityGroupMembersOperNodeAddress": cLMobilityGroupMembersOperNodeAddress,
       "cLMobilityGroupMembersOperTunnelStatus": cLMobilityGroupMembersOperTunnelStatus,
       "cLMobilityGroupMembersOperDataPathStatus": cLMobilityGroupMembersOperDataPathStatus,
       "cLMobilityGroupMembersOperControlPathStatus": cLMobilityGroupMembersOperControlPathStatus,
       "ciscoLwappMobilityMIBConform": ciscoLwappMobilityMIBConform,
       "ciscoLwappMobilityMIBCompliances": ciscoLwappMobilityMIBCompliances,
       "ciscoLwappMobilityMIBCompliance": ciscoLwappMobilityMIBCompliance,
       "ciscoLwappMobilityMIBComplianceRev01": ciscoLwappMobilityMIBComplianceRev01,
       "ciscoLwappMobilityMIBComplianceRev02": ciscoLwappMobilityMIBComplianceRev02,
       "ciscoLwappMobilityMIBComplianceRev03": ciscoLwappMobilityMIBComplianceRev03,
       "ciscoLwappMobilityMIBComplianceRev04": ciscoLwappMobilityMIBComplianceRev04,
       "ciscoLwappMobilityMIBGroups": ciscoLwappMobilityMIBGroups,
       "cLNplus1RedundancyRev01ConfigGroup": cLNplus1RedundancyRev01ConfigGroup,
       "cLNplus1RedundancyRev01StatusGroup": cLNplus1RedundancyRev01StatusGroup,
       "cLNplus1RedundancyRev01NotifsGroup": cLNplus1RedundancyRev01NotifsGroup,
       "cLSymmetricTunnelingRev01ConfigGroup": cLSymmetricTunnelingRev01ConfigGroup,
       "cLSymmetricTunnelingRev01StatusGroup": cLSymmetricTunnelingRev01StatusGroup,
       "cLMobilityGroupRev01ConfigGroup": cLMobilityGroupRev01ConfigGroup,
       "cLMobilityGroupMemberRev02StatusGroup": cLMobilityGroupMemberRev02StatusGroup,
       "cLMobilityGroupMemberRev02ConfigGroup": cLMobilityGroupMemberRev02ConfigGroup,
       "cLMobilityGroupMemberGlobalParametersGroup": cLMobilityGroupMemberGlobalParametersGroup,
       "cLNplus1RedundancyRev02NotifsGroup": cLNplus1RedundancyRev02NotifsGroup}
)
