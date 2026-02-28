# SNMP MIB module (ALTIGA-LBSSF-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-LBSSF-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:54 2026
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

(alLBSSFMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alLBSSFMibModule")

(alLBSSFGroup,
 alStatsLBSSF) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alLBSSFGroup",
    "alStatsLBSSF")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

altigaLBSSFStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 41, 2)
)
if mibBuilder.loadTexts:
    altigaLBSSFStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaLBSSFStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaLBSSFStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaLBSSFStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaLBSSFStatsMibModule.setDescription("The Altiga Load Balancing and Secure Session Failover Statistics MIB models counters and objects that are of management interest for LBSSF. Acronyms The following acronyms are used in this document: LBSSF: Load Balancing and Secure Session Failover MIB: Management Information Base ")


# Types definitions


# TEXTUAL-CONVENTIONS



class DeviceType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("vpn3005", 3),
          ("vpn3015", 4),
          ("vpn3030", 5),
          ("vpn3060", 6),
          ("vpn3080", 7),
          ("vpn3002", 8))
    )

    if mibBuilder.loadTexts:
        description = "LBSSF Device Type."


class DeviceRole(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("virtualMaster", 1),
          ("slave", 2))
    )

    if mibBuilder.loadTexts:
        description = "Load balancing device roles within a LBSSF cluster. virtualMaster: master of load balancing cluster slave : slave in load balancing cluster "


# MIB Managed Objects in the order of their OIDs

_AltigaLBSSFStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaLBSSFStatsMibConformance = _AltigaLBSSFStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 41, 2, 1)
)
_AltigaLBSSFStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaLBSSFStatsMibCompliances = _AltigaLBSSFStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 41, 2, 1, 1)
)
_AlStatsLBSSFGlobal_ObjectIdentity = ObjectIdentity
alStatsLBSSFGlobal = _AlStatsLBSSFGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 1)
)
_AlLBSSFRole_Type = DeviceRole
_AlLBSSFRole_Object = MibScalar
alLBSSFRole = _AlLBSSFRole_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 1, 1),
    _AlLBSSFRole_Type()
)
alLBSSFRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFRole.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFRole.setDescription("The role of this device.")
_AlLBSSFDeviceType_Type = DeviceType
_AlLBSSFDeviceType_Object = MibScalar
alLBSSFDeviceType = _AlLBSSFDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 1, 2),
    _AlLBSSFDeviceType_Type()
)
alLBSSFDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFDeviceType.setDescription("Device type of this device.")
_AlLBSSFActive_Type = TruthValue
_AlLBSSFActive_Object = MibScalar
alLBSSFActive = _AlLBSSFActive_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 1, 3),
    _AlLBSSFActive_Type()
)
alLBSSFActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFActive.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFActive.setDescription("Indicates if device is active or not.")


class _AlLBSSFNumberOfPeers_Type(Gauge32):
    """Custom type alLBSSFNumberOfPeers based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 25),
    )


_AlLBSSFNumberOfPeers_Type.__name__ = "Gauge32"
_AlLBSSFNumberOfPeers_Object = MibScalar
alLBSSFNumberOfPeers = _AlLBSSFNumberOfPeers_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 1, 4),
    _AlLBSSFNumberOfPeers_Type()
)
alLBSSFNumberOfPeers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFNumberOfPeers.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFNumberOfPeers.setDescription("The number of total current peers.")


class _AlLBSSFLoad_Type(Gauge32):
    """Custom type alLBSSFLoad based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_AlLBSSFLoad_Type.__name__ = "Gauge32"
_AlLBSSFLoad_Object = MibScalar
alLBSSFLoad = _AlLBSSFLoad_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 1, 5),
    _AlLBSSFLoad_Type()
)
alLBSSFLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFLoad.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFLoad.setDescription("The current calculated load of this device in percentage.")
_AlLBSSFPeerTable_Object = MibTable
alLBSSFPeerTable = _AlLBSSFPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2)
)
if mibBuilder.loadTexts:
    alLBSSFPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerTable.setDescription("List of LBSSF peers within a LBSSF cluster.")
_AlLBSSFPeerEntry_Object = MibTableRow
alLBSSFPeerEntry = _AlLBSSFPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1)
)
alLBSSFPeerEntry.setIndexNames(
    (0, "ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerPrivIpAddress"),
)
if mibBuilder.loadTexts:
    alLBSSFPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerEntry.setDescription("An entry in the alLBSSFStatsPeerTable.")
_AlLBSSFPeerRowStatus_Type = RowStatus
_AlLBSSFPeerRowStatus_Object = MibTableColumn
alLBSSFPeerRowStatus = _AlLBSSFPeerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 1),
    _AlLBSSFPeerRowStatus_Type()
)
alLBSSFPeerRowStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerRowStatus.setDescription("The status of this row.")
_AlLBSSFPeerPrivIpAddress_Type = IpAddress
_AlLBSSFPeerPrivIpAddress_Object = MibTableColumn
alLBSSFPeerPrivIpAddress = _AlLBSSFPeerPrivIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 2),
    _AlLBSSFPeerPrivIpAddress_Type()
)
alLBSSFPeerPrivIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerPrivIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerPrivIpAddress.setDescription("Private LAN Ip address of this peer entry.")
_AlLBSSFPeerPubIpAddress_Type = IpAddress
_AlLBSSFPeerPubIpAddress_Object = MibTableColumn
alLBSSFPeerPubIpAddress = _AlLBSSFPeerPubIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 3),
    _AlLBSSFPeerPubIpAddress_Type()
)
alLBSSFPeerPubIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerPubIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerPubIpAddress.setDescription("Public LAN Ip address of this peer entry.")
_AlLBSSFPeerMappedPubIpAddress_Type = IpAddress
_AlLBSSFPeerMappedPubIpAddress_Object = MibTableColumn
alLBSSFPeerMappedPubIpAddress = _AlLBSSFPeerMappedPubIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 4),
    _AlLBSSFPeerMappedPubIpAddress_Type()
)
alLBSSFPeerMappedPubIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerMappedPubIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerMappedPubIpAddress.setDescription("The NAT'ed Public Ip address of this peer entry.")
_AlLBSSFPeerActive_Type = TruthValue
_AlLBSSFPeerActive_Object = MibTableColumn
alLBSSFPeerActive = _AlLBSSFPeerActive_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 5),
    _AlLBSSFPeerActive_Type()
)
alLBSSFPeerActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerActive.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerActive.setDescription("Indicates if this peer is active or not.")


class _AlLBSSFPeerFaultZone_Type(Integer32):
    """Custom type alLBSSFPeerFaultZone based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 25),
    )


_AlLBSSFPeerFaultZone_Type.__name__ = "Integer32"
_AlLBSSFPeerFaultZone_Object = MibTableColumn
alLBSSFPeerFaultZone = _AlLBSSFPeerFaultZone_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 6),
    _AlLBSSFPeerFaultZone_Type()
)
alLBSSFPeerFaultZone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerFaultZone.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerFaultZone.setDescription("Indicates which fault zone this peer belongs.")
_AlLBSSFPeerRole_Type = DeviceRole
_AlLBSSFPeerRole_Object = MibTableColumn
alLBSSFPeerRole = _AlLBSSFPeerRole_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 7),
    _AlLBSSFPeerRole_Type()
)
alLBSSFPeerRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerRole.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerRole.setDescription("Role of current peer")
_AlLBSSFPeerDeviceType_Type = DeviceType
_AlLBSSFPeerDeviceType_Object = MibTableColumn
alLBSSFPeerDeviceType = _AlLBSSFPeerDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 8),
    _AlLBSSFPeerDeviceType_Type()
)
alLBSSFPeerDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerDeviceType.setDescription("Device type of this peer.")


class _AlLBSSFPeerLoad_Type(Gauge32):
    """Custom type alLBSSFPeerLoad based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_AlLBSSFPeerLoad_Type.__name__ = "Gauge32"
_AlLBSSFPeerLoad_Object = MibTableColumn
alLBSSFPeerLoad = _AlLBSSFPeerLoad_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 9),
    _AlLBSSFPeerLoad_Type()
)
alLBSSFPeerLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerLoad.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerLoad.setDescription("Current load of the peer in percentage.")


class _AlLBSSFPeerPriority_Type(Integer32):
    """Custom type alLBSSFPeerPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_AlLBSSFPeerPriority_Type.__name__ = "Integer32"
_AlLBSSFPeerPriority_Object = MibTableColumn
alLBSSFPeerPriority = _AlLBSSFPeerPriority_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 10),
    _AlLBSSFPeerPriority_Type()
)
alLBSSFPeerPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerPriority.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerPriority.setDescription("Priority of the peer.")


class _AlLBSSFPeerActiveSessions_Type(Gauge32):
    """Custom type alLBSSFPeerActiveSessions based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )


_AlLBSSFPeerActiveSessions_Type.__name__ = "Gauge32"
_AlLBSSFPeerActiveSessions_Object = MibTableColumn
alLBSSFPeerActiveSessions = _AlLBSSFPeerActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 11),
    _AlLBSSFPeerActiveSessions_Type()
)
alLBSSFPeerActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerActiveSessions.setDescription("Number of current active sessions on this peer")
_AlLBSSFPeerJoinTime_Type = TimeTicks
_AlLBSSFPeerJoinTime_Object = MibTableColumn
alLBSSFPeerJoinTime = _AlLBSSFPeerJoinTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 36, 2, 1, 12),
    _AlLBSSFPeerJoinTime_Type()
)
alLBSSFPeerJoinTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alLBSSFPeerJoinTime.setStatus("current")
if mibBuilder.loadTexts:
    alLBSSFPeerJoinTime.setDescription("Time in time-ticks when this peer join the virtual cluster")

# Managed Objects groups

altigaStatsLBSSFGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 36, 3)
)
altigaStatsLBSSFGroup.setObjects(
      *(("ALTIGA-LBSSF-STATS-MIB", "alLBSSFRole"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFDeviceType"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFActive"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFNumberOfPeers"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFLoad"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerRowStatus"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerPrivIpAddress"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerPubIpAddress"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerMappedPubIpAddress"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerActive"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerFaultZone"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerRole"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerDeviceType"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerLoad"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerPriority"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerActiveSessions"),
        ("ALTIGA-LBSSF-STATS-MIB", "alLBSSFPeerJoinTime"))
)
if mibBuilder.loadTexts:
    altigaStatsLBSSFGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaStatsLBSSFGroup.setDescription("The objects for the LBSSF statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaLBSSFStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 41, 2, 1, 1, 1)
)
altigaLBSSFStatsMibCompliance.setObjects(
    ("ALTIGA-LBSSF-STATS-MIB", "altigaStatsLBSSFGroup")
)
if mibBuilder.loadTexts:
    altigaLBSSFStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaLBSSFStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga Load Balancing and Secure Session Failover Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-LBSSF-STATS-MIB",
    **{"DeviceType": DeviceType,
       "DeviceRole": DeviceRole,
       "altigaLBSSFStatsMibModule": altigaLBSSFStatsMibModule,
       "altigaLBSSFStatsMibConformance": altigaLBSSFStatsMibConformance,
       "altigaLBSSFStatsMibCompliances": altigaLBSSFStatsMibCompliances,
       "altigaLBSSFStatsMibCompliance": altigaLBSSFStatsMibCompliance,
       "altigaStatsLBSSFGroup": altigaStatsLBSSFGroup,
       "alStatsLBSSFGlobal": alStatsLBSSFGlobal,
       "alLBSSFRole": alLBSSFRole,
       "alLBSSFDeviceType": alLBSSFDeviceType,
       "alLBSSFActive": alLBSSFActive,
       "alLBSSFNumberOfPeers": alLBSSFNumberOfPeers,
       "alLBSSFLoad": alLBSSFLoad,
       "alLBSSFPeerTable": alLBSSFPeerTable,
       "alLBSSFPeerEntry": alLBSSFPeerEntry,
       "alLBSSFPeerRowStatus": alLBSSFPeerRowStatus,
       "alLBSSFPeerPrivIpAddress": alLBSSFPeerPrivIpAddress,
       "alLBSSFPeerPubIpAddress": alLBSSFPeerPubIpAddress,
       "alLBSSFPeerMappedPubIpAddress": alLBSSFPeerMappedPubIpAddress,
       "alLBSSFPeerActive": alLBSSFPeerActive,
       "alLBSSFPeerFaultZone": alLBSSFPeerFaultZone,
       "alLBSSFPeerRole": alLBSSFPeerRole,
       "alLBSSFPeerDeviceType": alLBSSFPeerDeviceType,
       "alLBSSFPeerLoad": alLBSSFPeerLoad,
       "alLBSSFPeerPriority": alLBSSFPeerPriority,
       "alLBSSFPeerActiveSessions": alLBSSFPeerActiveSessions,
       "alLBSSFPeerJoinTime": alLBSSFPeerJoinTime}
)
