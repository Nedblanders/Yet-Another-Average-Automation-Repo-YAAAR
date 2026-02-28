# SNMP MIB module (CISCO-WDS-IDS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WDS-IDS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:21:25 2026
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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoWdsIdsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 457)
)
if mibBuilder.loadTexts:
    ciscoWdsIdsMIB.setRevisions(
        ("2004-10-17 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWdsIdsMIB.setLastUpdated("200410170000Z")
if mibBuilder.loadTexts:
    ciscoWdsIdsMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoWdsIdsMIB.setContactInfo(" Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoWdsIdsMIB.setDescription("This MIB is intended to be implemented on all IOS based network entities that provide Wireless Domain Services, for the purpose of providing network management stations information about the various attempts to compromise the security in the 802.11-based wireless networks. Entities that can be configured to provide Wireless Domain Services could be an 802.11 Access Point, a Switch or any other IOS network device, that allows the WDS configuration. The MIB reports the information about the MAC spoofing attempts made by wireless clients to compromise the security of the network. MAC Spoofing is detected by the WDS when clients attempt to authenticate with the WDS using the MAC address of another client while roaming from one AP to another. Upon detecting this, the WDS provides the information about the client and the username to the NMS as MIB objects. The hierarchy of the WDS, AP and MNs is as follows. +=====+ +=====+ +=====+ | | | | | | | WDS | | WDS | | WDS | | | | | | | +=====+ +=====+ +=====+ / \\ \\ \\ / \\ \\ \\ / \\ \\ \\ / \\ \\ \\ / \\ \\ \\ \\/ \\/ \\/ \\/ +~-~-~+ +~-~-~+ +~-~-~+ +~-~-~+ + + + + + + + + + AP + + AP + + AP + + AP + + + + + + + + + +~-~-~+ +~-~-~+ +~-~-~+ +~-~-~+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . \\/ \\/ \\/ \\/ \\/ +.....+ +.....+ +-.-.-.+ +~-~-~+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +.....+ +.....+ +-.-.-.+ +~-~-~+ +......+ The WDS include authentication and registration services for the APs. An AP provides Proxy Authentication and registration services for the MNs. The wireless connections are represented as dotted lines in the above diagram. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Wireless Domain Services (WDS) The set of services being offered at a particular broadcast domain that may be an IP subnet or a particular VLAN, or across the L3 cloud. The services include the following. 1. MN security credential caching to provide seamless, secure intra-subnet roaming. 2. Authenticated context transfer for roaming client within the subnet. Context The mobility context for an MN includes its current mobility bindings with the APs, IP/802 address bindings, cached configuration parameters, QoS state, IP group membership, authentication state, accounting statistics, and other dynamically derived protocol state information. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWdsIdsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWdsIdsMIBObjects = _CiscoWdsIdsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1)
)
_CiscoWdsIdsMacSpoofing_ObjectIdentity = ObjectIdentity
ciscoWdsIdsMacSpoofing = _CiscoWdsIdsMacSpoofing_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1)
)


class _CiscoWdsIdsMaxMacAddresses_Type(Integer32):
    """Custom type ciscoWdsIdsMaxMacAddresses based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CiscoWdsIdsMaxMacAddresses_Type.__name__ = "Integer32"
_CiscoWdsIdsMaxMacAddresses_Object = MibScalar
ciscoWdsIdsMaxMacAddresses = _CiscoWdsIdsMaxMacAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1, 1),
    _CiscoWdsIdsMaxMacAddresses_Type()
)
ciscoWdsIdsMaxMacAddresses.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoWdsIdsMaxMacAddresses.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMaxMacAddresses.setDescription("This object indicates the maximum number of different MAC addresses for which spoofing events are held in this table. ")


class _CiscoWdsIdsMaxEntriesPerMac_Type(Integer32):
    """Custom type ciscoWdsIdsMaxEntriesPerMac based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CiscoWdsIdsMaxEntriesPerMac_Type.__name__ = "Integer32"
_CiscoWdsIdsMaxEntriesPerMac_Object = MibScalar
ciscoWdsIdsMaxEntriesPerMac = _CiscoWdsIdsMaxEntriesPerMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1, 2),
    _CiscoWdsIdsMaxEntriesPerMac_Type()
)
ciscoWdsIdsMaxEntriesPerMac.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoWdsIdsMaxEntriesPerMac.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMaxEntriesPerMac.setDescription("This object indicates the maximum number of entries that can be held for a particular MAC address indicated by the object ciscoWdsIdsMacSpoofStaMacAddress. ")
_CiscoWdsIdsMacSpoofTable_Object = MibTable
ciscoWdsIdsMacSpoofTable = _CiscoWdsIdsMacSpoofTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofTable.setDescription("This table gives the information about the MAC spoofing attacks detected by the network entity offering WDS. An entry in this table is created by the agent when the WDS detects a MAC spoofing attack. The agent at anytime will retain only the most recent and maximum number of entries possible for a particular MAC. The older entries are purged automatically when the number of entries for a particular MAC reaches its maximum. Thus, there can be a maximum of those many different MAC addresses indicated by ciscoWdsIdsMaxMacAddresses and for each MAC address, the maximum number of entries is indicated by the value of the MIB object ciscoWdsIdsMaxEntriesPerMac. MAC spoofing is detected only by the network entity serving as the active WDS and hence this table is populated only by the active WDS as indicated by the values 'wds' and 'active' for the MIB objects cDot11csServiceType and cDot11csWdsInstanceState respectively. If cDot11csServiceType equals 'none' indicating that WDS is not configured in this station, or cDot11csWdsInstanceState not equals 'active' indicating that this entity is not the currently active WDS, a 'noSuchInstance' error is returned for the queries to the objects of this table. ")
_CiscoWdsIdsMacSpoofEntry_Object = MibTableRow
ciscoWdsIdsMacSpoofEntry = _CiscoWdsIdsMacSpoofEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1, 3, 1)
)
ciscoWdsIdsMacSpoofEntry.setIndexNames(
    (0, "CISCO-WDS-IDS-MIB", "ciscoWdsIdsMacSpoofStaMacAddress"),
    (0, "CISCO-WDS-IDS-MIB", "ciscoWdsIdsMacSpoofIndex"),
)
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofEntry.setDescription("An entry holds the information about one instance of MAC spoofing attack detected on the radio interface of the AP identified by ciscoWdsIdsMacSpoofStaMacAddress. ")
_CiscoWdsIdsMacSpoofStaMacAddress_Type = MacAddress
_CiscoWdsIdsMacSpoofStaMacAddress_Object = MibTableColumn
ciscoWdsIdsMacSpoofStaMacAddress = _CiscoWdsIdsMacSpoofStaMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1, 3, 1, 1),
    _CiscoWdsIdsMacSpoofStaMacAddress_Type()
)
ciscoWdsIdsMacSpoofStaMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofStaMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofStaMacAddress.setDescription("This object identifies the radio interface of the 802.11 station, that has forwarded the authentication request of the client with the spoofed MAC address indicated by ciscoWdsIdsMacSpoofClient, to the WDS. ")
_CiscoWdsIdsMacSpoofIndex_Type = Unsigned32
_CiscoWdsIdsMacSpoofIndex_Object = MibTableColumn
ciscoWdsIdsMacSpoofIndex = _CiscoWdsIdsMacSpoofIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1, 3, 1, 2),
    _CiscoWdsIdsMacSpoofIndex_Type()
)
ciscoWdsIdsMacSpoofIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofIndex.setDescription("This object identifies the set of information about one instance of a MAC spoofing attack detected by the WDS. The radio interface of the 802.11 station that has forwarded the authentication request is identified by ciscoWdsIdsMacSpoofStaMacAddress. ")
_CiscoWdsIdsMacSpoofClient_Type = MacAddress
_CiscoWdsIdsMacSpoofClient_Object = MibTableColumn
ciscoWdsIdsMacSpoofClient = _CiscoWdsIdsMacSpoofClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1, 3, 1, 3),
    _CiscoWdsIdsMacSpoofClient_Type()
)
ciscoWdsIdsMacSpoofClient.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofClient.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofClient.setDescription("This object indicates the MAC address that has been spoofed. ")


class _CiscoWdsIdsMacSpoofUserId_Type(SnmpAdminString):
    """Custom type ciscoWdsIdsMacSpoofUserId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 253),
    )


_CiscoWdsIdsMacSpoofUserId_Type.__name__ = "SnmpAdminString"
_CiscoWdsIdsMacSpoofUserId_Object = MibTableColumn
ciscoWdsIdsMacSpoofUserId = _CiscoWdsIdsMacSpoofUserId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1, 3, 1, 4),
    _CiscoWdsIdsMacSpoofUserId_Type()
)
ciscoWdsIdsMacSpoofUserId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofUserId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofUserId.setDescription("This object indicates the userId used by the wireless client when attempting the MAC spoofing attack. ")
_CiscoWdsIdsMacSpoofDetectTime_Type = TimeStamp
_CiscoWdsIdsMacSpoofDetectTime_Object = MibTableColumn
ciscoWdsIdsMacSpoofDetectTime = _CiscoWdsIdsMacSpoofDetectTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 1, 1, 3, 1, 5),
    _CiscoWdsIdsMacSpoofDetectTime_Type()
)
ciscoWdsIdsMacSpoofDetectTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofDetectTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofDetectTime.setDescription("This object indicates the time at which this MAC spoofing attempt is detected by the WDS. ")
_CiscoWdsIdsMIBConform_ObjectIdentity = ObjectIdentity
ciscoWdsIdsMIBConform = _CiscoWdsIdsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 2)
)
_CiscoWdsIdsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWdsIdsMIBCompliances = _CiscoWdsIdsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 2, 1)
)
_CiscoWdsIdsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWdsIdsMIBGroups = _CiscoWdsIdsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 2, 2)
)

# Managed Objects groups

ciscoWdsIdsMacSpoofingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 2, 2, 1)
)
ciscoWdsIdsMacSpoofingGroup.setObjects(
      *(("CISCO-WDS-IDS-MIB", "ciscoWdsIdsMaxMacAddresses"),
        ("CISCO-WDS-IDS-MIB", "ciscoWdsIdsMaxEntriesPerMac"),
        ("CISCO-WDS-IDS-MIB", "ciscoWdsIdsMacSpoofClient"),
        ("CISCO-WDS-IDS-MIB", "ciscoWdsIdsMacSpoofUserId"),
        ("CISCO-WDS-IDS-MIB", "ciscoWdsIdsMacSpoofDetectTime"))
)
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWdsIdsMacSpoofingGroup.setDescription("This collection of objects provide the information about the various attempts to spoof the MAC addresses of valid wireless clients in the network. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWdsIdsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 457, 2, 1, 1)
)
ciscoWdsIdsMIBCompliance.setObjects(
    ("CISCO-WDS-IDS-MIB", "ciscoWdsIdsMacSpoofingGroup")
)
if mibBuilder.loadTexts:
    ciscoWdsIdsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWdsIdsMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoWdsIdsMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WDS-IDS-MIB",
    **{"ciscoWdsIdsMIB": ciscoWdsIdsMIB,
       "ciscoWdsIdsMIBObjects": ciscoWdsIdsMIBObjects,
       "ciscoWdsIdsMacSpoofing": ciscoWdsIdsMacSpoofing,
       "ciscoWdsIdsMaxMacAddresses": ciscoWdsIdsMaxMacAddresses,
       "ciscoWdsIdsMaxEntriesPerMac": ciscoWdsIdsMaxEntriesPerMac,
       "ciscoWdsIdsMacSpoofTable": ciscoWdsIdsMacSpoofTable,
       "ciscoWdsIdsMacSpoofEntry": ciscoWdsIdsMacSpoofEntry,
       "ciscoWdsIdsMacSpoofStaMacAddress": ciscoWdsIdsMacSpoofStaMacAddress,
       "ciscoWdsIdsMacSpoofIndex": ciscoWdsIdsMacSpoofIndex,
       "ciscoWdsIdsMacSpoofClient": ciscoWdsIdsMacSpoofClient,
       "ciscoWdsIdsMacSpoofUserId": ciscoWdsIdsMacSpoofUserId,
       "ciscoWdsIdsMacSpoofDetectTime": ciscoWdsIdsMacSpoofDetectTime,
       "ciscoWdsIdsMIBConform": ciscoWdsIdsMIBConform,
       "ciscoWdsIdsMIBCompliances": ciscoWdsIdsMIBCompliances,
       "ciscoWdsIdsMIBCompliance": ciscoWdsIdsMIBCompliance,
       "ciscoWdsIdsMIBGroups": ciscoWdsIdsMIBGroups,
       "ciscoWdsIdsMacSpoofingGroup": ciscoWdsIdsMacSpoofingGroup}
)
