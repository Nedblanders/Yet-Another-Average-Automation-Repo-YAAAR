# SNMP MIB module (CISCO-DOT11-LBS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DOT11-LBS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:04 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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

ciscoDot11LbsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 454)
)
if mibBuilder.loadTexts:
    ciscoDot11LbsMIB.setRevisions(
        ("2004-11-17 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDot11LbsMIB.setLastUpdated("200411170000Z")
if mibBuilder.loadTexts:
    ciscoDot11LbsMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoDot11LbsMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoDot11LbsMIB.setDescription("This MIB module supports network management for Location Based Services on IEEE 802.11 wireless LAN devices. Location Based Services allows third party applications and positioning servers to work with Access Points to track positions of wireless clients in the network. GLOSSARY and ACRONYMS AP Access point, a transmitter/receiver device that commonly connects and transports data between a wireless network and a wired network. LBS Location Based Services MAC Medium Access Control. Layer 2 in the network model. PS Positioning Server. An application server provides IEEE 802.11 wireless client location information and services. RSSI Received Signal Strength Indication.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Cdot11LbsTrackMethodType(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        ("rssi", 0)
    )
    if mibBuilder.loadTexts:
        description = "These are the supported methods for wireless client location tracking: rssi(0) - RSSI detection."


class Cdot11LbsPsPacketType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("extended", 1),
          ("short", 2))
    )

    if mibBuilder.loadTexts:
        description = "These are the types of packets sending to the positioning server. There are two packet types: extended(1) - all data field from LBS message Tag and header are included, short(2) - only the LBS message header will be included in the PS packets."


# MIB Managed Objects in the order of their OIDs

_CiscoDot11LbsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDot11LbsMIBNotifs = _CiscoDot11LbsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 0)
)
_CiscoDot11LbsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDot11LbsMIBObjects = _CiscoDot11LbsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1)
)
_CiscoDot11LbsConfigInfo_ObjectIdentity = ObjectIdentity
ciscoDot11LbsConfigInfo = _CiscoDot11LbsConfigInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1)
)
_Cdot11LbsProfileTable_Object = MibTable
cdot11LbsProfileTable = _Cdot11LbsProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cdot11LbsProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsProfileTable.setDescription("This table contains the set of attributes for configuration of connection to remote LBS positioning servers and tracking methods supported on the servers. A positioning server may support LBS application at multiple UDP ports. This wireless station serves as a LBS agent to track the wireless client device. It receives multicast wireless packet sending by the client devices on specific multicast addresses and forward the information to the positioning server.")
_Cdot11LbsProfileEntry_Object = MibTableRow
cdot11LbsProfileEntry = _Cdot11LbsProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1)
)
cdot11LbsProfileEntry.setIndexNames(
    (0, "CISCO-DOT11-LBS-MIB", "cdot11LbsProfileName"),
)
if mibBuilder.loadTexts:
    cdot11LbsProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsProfileEntry.setDescription("Each entry contains parameters to configure a LBS positioning server profile for this wireless station.")


class _Cdot11LbsProfileName_Type(SnmpAdminString):
    """Custom type cdot11LbsProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_Cdot11LbsProfileName_Type.__name__ = "SnmpAdminString"
_Cdot11LbsProfileName_Object = MibTableColumn
cdot11LbsProfileName = _Cdot11LbsProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1, 1),
    _Cdot11LbsProfileName_Type()
)
cdot11LbsProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdot11LbsProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsProfileName.setDescription("This is the name of LBS profile for configuration of a connection to a LBS positioning server at a specific address and UDP port.")


class _Cdot11LbsServerAddressType_Type(InetAddressType):
    """Custom type cdot11LbsServerAddressType based on InetAddressType"""
    defaultValue = 1


_Cdot11LbsServerAddressType_Type.__name__ = "InetAddressType"
_Cdot11LbsServerAddressType_Object = MibTableColumn
cdot11LbsServerAddressType = _Cdot11LbsServerAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1, 2),
    _Cdot11LbsServerAddressType_Type()
)
cdot11LbsServerAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdot11LbsServerAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsServerAddressType.setDescription("This is the address type of the cdot11LbsServerAddress.")
_Cdot11LbsServerAddress_Type = InetAddress
_Cdot11LbsServerAddress_Object = MibTableColumn
cdot11LbsServerAddress = _Cdot11LbsServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1, 3),
    _Cdot11LbsServerAddress_Type()
)
cdot11LbsServerAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdot11LbsServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsServerAddress.setDescription("This is the address of the LBS positioning server. The cdot11LbsServerAddressType specifies the type of this address.")
_Cdot11LbsServerUdpPort_Type = InetPortNumber
_Cdot11LbsServerUdpPort_Object = MibTableColumn
cdot11LbsServerUdpPort = _Cdot11LbsServerUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1, 4),
    _Cdot11LbsServerUdpPort_Type()
)
cdot11LbsServerUdpPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdot11LbsServerUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsServerUdpPort.setDescription("This is the UDP port of the LBS positioning server used to receive LBS packets from this wireless station.")


class _Cdot11LbsTrackMethod_Type(Cdot11LbsTrackMethodType):
    """Custom type cdot11LbsTrackMethod based on Cdot11LbsTrackMethodType"""
    defaultBinValue = "1"


_Cdot11LbsTrackMethod_Type.__name__ = "Cdot11LbsTrackMethodType"
_Cdot11LbsTrackMethod_Object = MibTableColumn
cdot11LbsTrackMethod = _Cdot11LbsTrackMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1, 5),
    _Cdot11LbsTrackMethod_Type()
)
cdot11LbsTrackMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdot11LbsTrackMethod.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsTrackMethod.setDescription("This specifies the method used to detect the location of the wireless client relative to the position of this wireless station. RSSI method uses the strength of the received signals from the wireless client devices to determine their positions.")


class _Cdot11LbsPsPacketType_Type(Cdot11LbsPsPacketType):
    """Custom type cdot11LbsPsPacketType based on Cdot11LbsPsPacketType"""
    defaultValue = 1


_Cdot11LbsPsPacketType_Type.__name__ = "Cdot11LbsPsPacketType"
_Cdot11LbsPsPacketType_Object = MibTableColumn
cdot11LbsPsPacketType = _Cdot11LbsPsPacketType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1, 6),
    _Cdot11LbsPsPacketType_Type()
)
cdot11LbsPsPacketType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdot11LbsPsPacketType.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsPsPacketType.setDescription("This specifies the type of LBS packets sent to the LBS position server from this wireless station.")


class _Cdot11LbsTrackMulticast_Type(MacAddress):
    """Custom type cdot11LbsTrackMulticast based on MacAddress"""
    defaultHexValue = "014096000010"


_Cdot11LbsTrackMulticast_Type.__name__ = "MacAddress"
_Cdot11LbsTrackMulticast_Object = MibTableColumn
cdot11LbsTrackMulticast = _Cdot11LbsTrackMulticast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1, 7),
    _Cdot11LbsTrackMulticast_Type()
)
cdot11LbsTrackMulticast.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdot11LbsTrackMulticast.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsTrackMulticast.setDescription("This is the multicast MAC destination address of the LBS frames sending from the wireless clients to this wireless station.")


class _Cdot11LbsMatchChannel_Type(TruthValue):
    """Custom type cdot11LbsMatchChannel based on TruthValue"""
    defaultValue = 1


_Cdot11LbsMatchChannel_Type.__name__ = "TruthValue"
_Cdot11LbsMatchChannel_Object = MibTableColumn
cdot11LbsMatchChannel = _Cdot11LbsMatchChannel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1, 8),
    _Cdot11LbsMatchChannel_Type()
)
cdot11LbsMatchChannel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdot11LbsMatchChannel.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsMatchChannel.setDescription("This object determines if this wireless station will include LBS frames received in channels other than the sender's channel in the RSSI measurement. If the value is 'true', this station will include only LBS frames matching the sender's channel in the RSSI measurement. If the value is 'false', all received LBS frames will be included in the measurement.")
_Cdot11LbsProfileRowStatus_Type = RowStatus
_Cdot11LbsProfileRowStatus_Object = MibTableColumn
cdot11LbsProfileRowStatus = _Cdot11LbsProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 1, 1, 9),
    _Cdot11LbsProfileRowStatus_Type()
)
cdot11LbsProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdot11LbsProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsProfileRowStatus.setDescription("This configures a new LBS positioning server for this wireless station and modifies or deletes an existing positioning server configuration. Creation of rows must be done via 'createAndGo' and with the cdot11LbsServerAddress and cdot11LbsServerUdpPort set to the address and UDP of the LBS positioning server. This object will become 'notInService' if the NMS successfully performs a multivarbind set for all required objects including this object while this profile is not attached to any wireless interface or a connection cannot be established to the LBS positioning server. This object will become 'active' when this profile is attached to at least one wireless interface via cdot11LbsProfInterfaceTable and a connection to the LBS positioning server is successfully established. Modification and deletion (via 'destroy') of rows can be done when this object is 'active', or 'notInService'. Deletion of a row will remove the corresponding entries for the same profile from the cdot11LbsProfInterfaceTable.")
_Cdot11LbsProfInterfaceTable_Object = MibTable
cdot11LbsProfInterfaceTable = _Cdot11LbsProfInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cdot11LbsProfInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsProfInterfaceTable.setDescription("This table configures the Location Based Services settings on the IEEE 802.11 radio interfaces of this device. This table has an expansion dependent relationship on the cdot11LbsProfileTable. This table uses the ifIndex of interfaces of ifType ieee80211(71) as the expansion index.")
_Cdot11LbsProfInterfaceEntry_Object = MibTableRow
cdot11LbsProfInterfaceEntry = _Cdot11LbsProfInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 2, 1)
)
cdot11LbsProfInterfaceEntry.setIndexNames(
    (0, "CISCO-DOT11-LBS-MIB", "cdot11LbsProfileName"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cdot11LbsProfInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsProfInterfaceEntry.setDescription("Each entry indicates if the LBS client location tracking by a particular location positioning server profile is enabled on an IEEE 802.11 interface.")
_Cdot11LbsProfInterfaceRowStatus_Type = RowStatus
_Cdot11LbsProfInterfaceRowStatus_Object = MibTableColumn
cdot11LbsProfInterfaceRowStatus = _Cdot11LbsProfInterfaceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 1, 2, 1, 1),
    _Cdot11LbsProfInterfaceRowStatus_Type()
)
cdot11LbsProfInterfaceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdot11LbsProfInterfaceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdot11LbsProfInterfaceRowStatus.setDescription("This configures and attaches a LBS profile to an IEEE 802.11 wireless LAN network interface or remove a configured interface from the profile. Creation of rows must be done via 'createAndGo' and specifying the cdot11LbsProfileName of an existing profile and the ifIndex of an IEEE 802.11 interface. This object will become 'active' when the profile is attached to a network interface and a connection to the LBS positioning server is successfully established. Otherwise, if this object will become 'notInService'. Modification and deletion (via 'destroy') of rows can be done when this object is 'active' or 'notInService'. If all interfaces are removed from an 'active' profile, the profile cdot11LbsProfileRowStatus will become 'notInService'.")
_CiscoDot11LbsStatistics_ObjectIdentity = ObjectIdentity
ciscoDot11LbsStatistics = _CiscoDot11LbsStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 1, 2)
)
_CiscoDot11LbsMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDot11LbsMIBConformance = _CiscoDot11LbsMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 2)
)
_CiscoDot11LbsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDot11LbsMIBCompliances = _CiscoDot11LbsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 2, 1)
)
_CiscoDot11LbsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDot11LbsMIBGroups = _CiscoDot11LbsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 2, 2)
)

# Managed Objects groups

ciscoDot11LbsConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 2, 2, 1)
)
ciscoDot11LbsConfigGroup.setObjects(
      *(("CISCO-DOT11-LBS-MIB", "cdot11LbsServerAddressType"),
        ("CISCO-DOT11-LBS-MIB", "cdot11LbsServerAddress"),
        ("CISCO-DOT11-LBS-MIB", "cdot11LbsServerUdpPort"),
        ("CISCO-DOT11-LBS-MIB", "cdot11LbsTrackMethod"),
        ("CISCO-DOT11-LBS-MIB", "cdot11LbsPsPacketType"),
        ("CISCO-DOT11-LBS-MIB", "cdot11LbsTrackMulticast"),
        ("CISCO-DOT11-LBS-MIB", "cdot11LbsMatchChannel"),
        ("CISCO-DOT11-LBS-MIB", "cdot11LbsProfileRowStatus"),
        ("CISCO-DOT11-LBS-MIB", "cdot11LbsProfInterfaceRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoDot11LbsConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDot11LbsConfigGroup.setDescription("Configurations for IEEE 802.11 Location Based Services.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDot11LbsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 454, 2, 1, 1)
)
ciscoDot11LbsMIBCompliance.setObjects(
    ("CISCO-DOT11-LBS-MIB", "ciscoDot11LbsConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoDot11LbsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDot11LbsMIBCompliance.setDescription("The compliance statement for the ciscoDot11LbsMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DOT11-LBS-MIB",
    **{"Cdot11LbsTrackMethodType": Cdot11LbsTrackMethodType,
       "Cdot11LbsPsPacketType": Cdot11LbsPsPacketType,
       "ciscoDot11LbsMIB": ciscoDot11LbsMIB,
       "ciscoDot11LbsMIBNotifs": ciscoDot11LbsMIBNotifs,
       "ciscoDot11LbsMIBObjects": ciscoDot11LbsMIBObjects,
       "ciscoDot11LbsConfigInfo": ciscoDot11LbsConfigInfo,
       "cdot11LbsProfileTable": cdot11LbsProfileTable,
       "cdot11LbsProfileEntry": cdot11LbsProfileEntry,
       "cdot11LbsProfileName": cdot11LbsProfileName,
       "cdot11LbsServerAddressType": cdot11LbsServerAddressType,
       "cdot11LbsServerAddress": cdot11LbsServerAddress,
       "cdot11LbsServerUdpPort": cdot11LbsServerUdpPort,
       "cdot11LbsTrackMethod": cdot11LbsTrackMethod,
       "cdot11LbsPsPacketType": cdot11LbsPsPacketType,
       "cdot11LbsTrackMulticast": cdot11LbsTrackMulticast,
       "cdot11LbsMatchChannel": cdot11LbsMatchChannel,
       "cdot11LbsProfileRowStatus": cdot11LbsProfileRowStatus,
       "cdot11LbsProfInterfaceTable": cdot11LbsProfInterfaceTable,
       "cdot11LbsProfInterfaceEntry": cdot11LbsProfInterfaceEntry,
       "cdot11LbsProfInterfaceRowStatus": cdot11LbsProfInterfaceRowStatus,
       "ciscoDot11LbsStatistics": ciscoDot11LbsStatistics,
       "ciscoDot11LbsMIBConformance": ciscoDot11LbsMIBConformance,
       "ciscoDot11LbsMIBCompliances": ciscoDot11LbsMIBCompliances,
       "ciscoDot11LbsMIBCompliance": ciscoDot11LbsMIBCompliance,
       "ciscoDot11LbsMIBGroups": ciscoDot11LbsMIBGroups,
       "ciscoDot11LbsConfigGroup": ciscoDot11LbsConfigGroup}
)
