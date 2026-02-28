# SNMP MIB module (CISCO-WAN-SRCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-SRCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:43 2026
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

(mgcRedundancyGrpNum,) = mibBuilder.importSymbols(
    "CISCO-WAN-MGC-REDUN-MIB",
    "mgcRedundancyGrpNum")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWanSrcpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 11)
)
if mibBuilder.loadTexts:
    ciscoWanSrcpMIB.setRevisions(
        ("2004-01-30 00:00",
         "2000-12-26 00:00",
         "2000-08-31 00:00",
         "2000-07-21 00:00",
         "2000-05-28 00:00",
         "2000-05-24 00:00",
         "1999-11-23 00:00",
         "1999-11-01 00:00",
         "1999-10-21 00:00",
         "1999-06-23 00:00",
         "1999-06-07 00:00",
         "1999-04-29 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanSrcpMIB.setLastUpdated("200401300000Z")
if mibBuilder.loadTexts:
    ciscoWanSrcpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanSrcpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanSrcpMIB.setDescription("The MIB module for managing SRCP(Simple Resource Coordination Protocol) implementations. SRCP is a resource coordination protocol used between a MGC(Media Gateway Controller) and a MG(Media Gateway). SRCP MIB is applicable to both controllers (SRCP clients) and gateways (SRCP servers). MGMIB: This is the short name used for CISCO-WAN-MG-MIB in this MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_SrcpObjects_ObjectIdentity = ObjectIdentity
srcpObjects = _SrcpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1)
)
_SrcpAdminObjects_ObjectIdentity = ObjectIdentity
srcpAdminObjects = _SrcpAdminObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1)
)


class _SrcpVersion_Type(DisplayString):
    """Custom type srcpVersion based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_SrcpVersion_Type.__name__ = "DisplayString"
_SrcpVersion_Object = MibScalar
srcpVersion = _SrcpVersion_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 1),
    _SrcpVersion_Type()
)
srcpVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srcpVersion.setStatus("current")
if mibBuilder.loadTexts:
    srcpVersion.setDescription("The name of the SRCP protocol version for exmaple SRCP 1.0.2. If MGMIB is supported, this name corresponds to mgProtocolName (defined in CISCO-WAN-MG-MIB MIB) in an entry to mgSupportedProtocolTable. ")


class _SrcpPortNumber_Type(Integer32):
    """Custom type srcpPortNumber based on Integer32"""
    defaultValue = 2428

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1025, 65535),
    )


_SrcpPortNumber_Type.__name__ = "Integer32"
_SrcpPortNumber_Object = MibScalar
srcpPortNumber = _SrcpPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 2),
    _SrcpPortNumber_Type()
)
srcpPortNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srcpPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    srcpPortNumber.setDescription("This object is used to configure the UDP port used for SRCP on the system (local UDP port). It is configurable only if the system is in a locked or disabled state (i.e If MGMIB Is supported, mgAdministrativeState(defined in CISCO-WAN-MG-MIB MIB) should be 'locked' before the UDP port can be configured). ")
_SrcpPeerTable_Object = MibTable
srcpPeerTable = _SrcpPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 3)
)
if mibBuilder.loadTexts:
    srcpPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerTable.setDescription("This is a table which is used to provision peer-specific SRCP configuration and administration information. Each table entry corresponds to an SRCP peer as identified by its domain name(srcpPeerName). ")
_SrcpPeerEntry_Object = MibTableRow
srcpPeerEntry = _SrcpPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 3, 1)
)
srcpPeerEntry.setIndexNames(
    (0, "CISCO-WAN-SRCP-MIB", "srcpPeerId"),
)
if mibBuilder.loadTexts:
    srcpPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerEntry.setDescription("Represents an individual table entry in srcpPeerTable. Each row corresponds to an SRCP peer and is identified by its domain name (srcpPeerName). Entries in this table are implicitly created by the agent. If the agent supports MGMIB, this occurs as follows: An entry shall be created when an entry is created in the mgcRedundancyGrpProtocolTable(defined in CISCO-WAN-MGC-REDUN-MIB MIB) and when mgProtocolNumber (defined in CISCO-WAN-MG-MIB MIB) refers to SRCP as supported protocol. An entry will be made for all MGC(Media Gateway Controller) in that MGC Redundancy Group. Accordingly, an entry shall be deleted if the corresponding entry in the mgcRedundancyGrpProtocolTable is deleted. If the agent does not support MGMIB, entry creation might occur when the first SRCP communication with an IP address/domain name occurs. if MGC Redundacy feature is supported the following objects: srcpPeerHeartbeatInterval, srcpPeerTimeSinceHeartbeat rcpPeerMaxPduSize are not meaningful here. These objects are defined per MGC Redundancy Group rather than per MGC. ")


class _SrcpPeerId_Type(Integer32):
    """Custom type srcpPeerId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_SrcpPeerId_Type.__name__ = "Integer32"
_SrcpPeerId_Object = MibTableColumn
srcpPeerId = _SrcpPeerId_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 3, 1, 1),
    _SrcpPeerId_Type()
)
srcpPeerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srcpPeerId.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerId.setDescription("This object identifies the SRCP peer and serves as index to this table. If MGMIB is supported, this is the same as the mgcNumber(defined in CISCO-WAN-MG-MIB MIB) from the mgcTable. ")


class _SrcpPeerName_Type(DisplayString):
    """Custom type srcpPeerName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_SrcpPeerName_Type.__name__ = "DisplayString"
_SrcpPeerName_Object = MibTableColumn
srcpPeerName = _SrcpPeerName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 3, 1, 2),
    _SrcpPeerName_Type()
)
srcpPeerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srcpPeerName.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerName.setDescription("This object identifies the name of the SRCP peer. If MGMIB is supported, this is the same as the mgcName from the mgcTable. ")


class _SrcpPeerPortNumber_Type(Integer32):
    """Custom type srcpPeerPortNumber based on Integer32"""
    defaultValue = 2428

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1025, 65535),
    )


_SrcpPeerPortNumber_Type.__name__ = "Integer32"
_SrcpPeerPortNumber_Object = MibTableColumn
srcpPeerPortNumber = _SrcpPeerPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 3, 1, 3),
    _SrcpPeerPortNumber_Type()
)
srcpPeerPortNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srcpPeerPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerPortNumber.setDescription("This object is used to configure the UDP port of the SRCP peer. ")


class _SrcpPeerHeartbeatInterval_Type(Integer32):
    """Custom type srcpPeerHeartbeatInterval based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SrcpPeerHeartbeatInterval_Type.__name__ = "Integer32"
_SrcpPeerHeartbeatInterval_Object = MibTableColumn
srcpPeerHeartbeatInterval = _SrcpPeerHeartbeatInterval_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 3, 1, 4),
    _SrcpPeerHeartbeatInterval_Type()
)
srcpPeerHeartbeatInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srcpPeerHeartbeatInterval.setStatus("deprecated")
if mibBuilder.loadTexts:
    srcpPeerHeartbeatInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    srcpPeerHeartbeatInterval.setDescription("This object is used to configure the length of the heartbeat interval, in milliseconds. The heartbeat interval indicate when the GW(Gateway) is expected to receive a heartbeat from a specific peer or MGC group. If value is 0, heartbeat for this peer is not monitored. The heartbeat interval less than 100 is not allowed (except 0). If MGC Redundancy is supported, this object is not effective. Instead, the user should use srcpPeerGrpHeartbeatInterval. ")


class _SrcpPeerTimeSinceHeartbeat_Type(Integer32):
    """Custom type srcpPeerTimeSinceHeartbeat based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_SrcpPeerTimeSinceHeartbeat_Type.__name__ = "Integer32"
_SrcpPeerTimeSinceHeartbeat_Object = MibTableColumn
srcpPeerTimeSinceHeartbeat = _SrcpPeerTimeSinceHeartbeat_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 3, 1, 5),
    _SrcpPeerTimeSinceHeartbeat_Type()
)
srcpPeerTimeSinceHeartbeat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srcpPeerTimeSinceHeartbeat.setStatus("deprecated")
if mibBuilder.loadTexts:
    srcpPeerTimeSinceHeartbeat.setUnits("milliseconds")
if mibBuilder.loadTexts:
    srcpPeerTimeSinceHeartbeat.setDescription("The time since the last heartbeat was received, in milliseconds. This represents the difference between the current time and the last time an SRCP command was received. A value of 0 shall be returned if the heartbeat is not monitored. Even if the heartbeat is monitored, a value of 0 shall be returned if any of the following is true: i) The system is locked or disabled (as indicated by mgAdministrativeState). ii) The srcpPeer is unassociated as indicated by mgcAssociationState(defined in CISCO-WAN-MG-MIB MIB). If MGC Redundancy is supported, this object is not effective. Instead, the user should use srcpPeerGrpTimeSinceHeartbeat. ")


class _SrcpPeerMaxPduSize_Type(Integer32):
    """Custom type srcpPeerMaxPduSize based on Integer32"""
    defaultValue = 16384

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4095, 65535),
    )


_SrcpPeerMaxPduSize_Type.__name__ = "Integer32"
_SrcpPeerMaxPduSize_Object = MibTableColumn
srcpPeerMaxPduSize = _SrcpPeerMaxPduSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 3, 1, 6),
    _SrcpPeerMaxPduSize_Type()
)
srcpPeerMaxPduSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srcpPeerMaxPduSize.setStatus("deprecated")
if mibBuilder.loadTexts:
    srcpPeerMaxPduSize.setUnits("octets")
if mibBuilder.loadTexts:
    srcpPeerMaxPduSize.setDescription("This object is used to configure the maximum UDP PDU(Protocol Data Unit) size, in octets, that may be used for SRCP communications with the peer. This value may not be configurable for all agents. If MGC Redundancy is supported, this object is not effective. Instead, the user should use srcpPeerGrpMaxPduSize. ")
_SrcpPeerGrpParamTable_Object = MibTable
srcpPeerGrpParamTable = _SrcpPeerGrpParamTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 4)
)
if mibBuilder.loadTexts:
    srcpPeerGrpParamTable.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerGrpParamTable.setDescription("This table is used to provision SRCP parameters for an MGC Redundancy group. MGCs can be configured as part of MGC Redundancy groups. This feature allows for redundant call agents. Each table entry corresponds to an SRCP peer entry that is identified by the MGC Redundancy group number. ")
_SrcpPeerGrpParamEntry_Object = MibTableRow
srcpPeerGrpParamEntry = _SrcpPeerGrpParamEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 4, 1)
)
srcpPeerGrpParamEntry.setIndexNames(
    (0, "CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpNum"),
)
if mibBuilder.loadTexts:
    srcpPeerGrpParamEntry.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerGrpParamEntry.setDescription("Represents an individual table entry in the srcpPeerGrpParamTable. Each row corresponds to an MGC Redundancy Group and is identified by the MGC Redundancy Group Number. Entries are implicitly created when the SRCP protocol is added for an MGC Redundancy Group. The entry will be removed if the SRCP protocol is removed for an MGC Redundancy Group. ")


class _SrcpPeerGrpHeartbeatInterval_Type(Integer32):
    """Custom type srcpPeerGrpHeartbeatInterval based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SrcpPeerGrpHeartbeatInterval_Type.__name__ = "Integer32"
_SrcpPeerGrpHeartbeatInterval_Object = MibTableColumn
srcpPeerGrpHeartbeatInterval = _SrcpPeerGrpHeartbeatInterval_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 4, 1, 1),
    _SrcpPeerGrpHeartbeatInterval_Type()
)
srcpPeerGrpHeartbeatInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srcpPeerGrpHeartbeatInterval.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerGrpHeartbeatInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    srcpPeerGrpHeartbeatInterval.setDescription("This object is used to configure the length of the heartbeat interval, in milliseconds. If 0, heartbeat for this peer Group is not monitored. The heartbeat interval less than 100 is not allowed (except 0). ")


class _SrcpPeerGrpTimeSinceHeartbeat_Type(Integer32):
    """Custom type srcpPeerGrpTimeSinceHeartbeat based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_SrcpPeerGrpTimeSinceHeartbeat_Type.__name__ = "Integer32"
_SrcpPeerGrpTimeSinceHeartbeat_Object = MibTableColumn
srcpPeerGrpTimeSinceHeartbeat = _SrcpPeerGrpTimeSinceHeartbeat_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 4, 1, 2),
    _SrcpPeerGrpTimeSinceHeartbeat_Type()
)
srcpPeerGrpTimeSinceHeartbeat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srcpPeerGrpTimeSinceHeartbeat.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerGrpTimeSinceHeartbeat.setUnits("milliseconds")
if mibBuilder.loadTexts:
    srcpPeerGrpTimeSinceHeartbeat.setDescription("The time since the last heartbeat was received, in milliseconds. This represents the difference between the current time and the last time an SRCP command was received. A value of 0 shall be returned if the heartbeat is not monitored. Even if the heartbeat is monitored, a value of 0 shall be returned if any of the following is true: i) The system is locked or disabled (as indicated by mgAdministrativeState). ii) The stateChangeNtfy flag is disabled for the srcpPeer Group (as indicated by mgcRedundancyGrpStateChangeNtfy of CISCO-WAN-MGC-REDUN-MIB). ")


class _SrcpPeerGrpMaxPduSize_Type(Integer32):
    """Custom type srcpPeerGrpMaxPduSize based on Integer32"""
    defaultValue = 16384

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4095, 65535),
    )


_SrcpPeerGrpMaxPduSize_Type.__name__ = "Integer32"
_SrcpPeerGrpMaxPduSize_Object = MibTableColumn
srcpPeerGrpMaxPduSize = _SrcpPeerGrpMaxPduSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 1, 4, 1, 3),
    _SrcpPeerGrpMaxPduSize_Type()
)
srcpPeerGrpMaxPduSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srcpPeerGrpMaxPduSize.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerGrpMaxPduSize.setUnits("octets")
if mibBuilder.loadTexts:
    srcpPeerGrpMaxPduSize.setDescription("This object is used to configure the maximum UDP PDU size, in octets, that may be used for SRCP communications with the peer. This value may not be configurable for all agents. ")
_SrcpStatsObjects_ObjectIdentity = ObjectIdentity
srcpStatsObjects = _SrcpStatsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2)
)
_SrcpPeerStatsTable_Object = MibTable
srcpPeerStatsTable = _SrcpPeerStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1)
)
if mibBuilder.loadTexts:
    srcpPeerStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerStatsTable.setDescription("This table contains SRCP statistics information since reset. SRCP statistics are kept in this table, with each table entry containing the statistics of SRCP messages that communicated with a peer at a specific IP address of the peer. It differs from the SRCP peer table which maintains information on a per call agent basis as identified by their domain names. ")
_SrcpPeerStatsEntry_Object = MibTableRow
srcpPeerStatsEntry = _SrcpPeerStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1)
)
srcpPeerStatsEntry.setIndexNames(
    (0, "CISCO-WAN-SRCP-MIB", "srcpStatsPeerIpAddress"),
)
if mibBuilder.loadTexts:
    srcpPeerStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    srcpPeerStatsEntry.setDescription("The row of the srcpPeerStatsTable contains information about SRCP message statistics per IP address of the MGC. An entry is implicitly created and deleted by the agent. There can be two cases: 1. Case of Internal address resolution : In this case IP addresses of all SRCP peers are resolved internally. If the agent supports the MGMIB, the following referential integrity rules apply: When an entry is added to mgcResolutionTable defined in CISCO-WAN-MG-MIB with a specific IP address, an entry is created in this srcpPeerStatsTable for that IP address. When an entry is deleted from mgcResolutionTable, the row with the corresponding IP address in this table will be deleted. 2. Case of External address resolution : If there is at least one Call agent whose IP address is resolved externally, an entry is created whenever SRCP communication occurs with a new IP address. Table entries are never deleted, but must be nonpersistent in agent implementations, i.e. must be purged in case of a system shutdown/restart. ")
_SrcpStatsPeerIpAddress_Type = IpAddress
_SrcpStatsPeerIpAddress_Object = MibTableColumn
srcpStatsPeerIpAddress = _SrcpStatsPeerIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 1),
    _SrcpStatsPeerIpAddress_Type()
)
srcpStatsPeerIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srcpStatsPeerIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    srcpStatsPeerIpAddress.setDescription("This object specifies the IP address of the SRCP peer and serves as index to the table. ")


class _SrcpStatsPeerName_Type(DisplayString):
    """Custom type srcpStatsPeerName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_SrcpStatsPeerName_Type.__name__ = "DisplayString"
_SrcpStatsPeerName_Object = MibTableColumn
srcpStatsPeerName = _SrcpStatsPeerName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 2),
    _SrcpStatsPeerName_Type()
)
srcpStatsPeerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srcpStatsPeerName.setStatus("current")
if mibBuilder.loadTexts:
    srcpStatsPeerName.setDescription("Denotes the name of the SRCP peer. This is the same as the mgcName from the mgcTable. It is provided here as a read-only parameter as a convinience feature. ")
_PacketsDiscardedCnts_Type = Counter32
_PacketsDiscardedCnts_Object = MibTableColumn
packetsDiscardedCnts = _PacketsDiscardedCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 3),
    _PacketsDiscardedCnts_Type()
)
packetsDiscardedCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packetsDiscardedCnts.setStatus("current")
if mibBuilder.loadTexts:
    packetsDiscardedCnts.setDescription("The number of packets that were received and discarded. The packets may get discarded because of indecipherable PDUs like bad protocol version, bad command verb etc, or because of unknown transaction IDs (in case of SRCP clients). ")
_AugwCnts_Type = Counter32
_AugwCnts_Object = MibTableColumn
augwCnts = _AugwCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 4),
    _AugwCnts_Type()
)
augwCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    augwCnts.setStatus("current")
if mibBuilder.loadTexts:
    augwCnts.setDescription("The total number of AUGW(Audit Gateway) commands received from the peer on this IP address.")
_AulnCnts_Type = Counter32
_AulnCnts_Object = MibTableColumn
aulnCnts = _AulnCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 5),
    _AulnCnts_Type()
)
aulnCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    aulnCnts.setStatus("current")
if mibBuilder.loadTexts:
    aulnCnts.setDescription("The total number of AULN(Audit Line) commands received from or sent to the peer on this IP address. ")
_RqntCnts_Type = Counter32
_RqntCnts_Object = MibTableColumn
rqntCnts = _RqntCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 6),
    _RqntCnts_Type()
)
rqntCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rqntCnts.setStatus("current")
if mibBuilder.loadTexts:
    rqntCnts.setDescription("The total number of RQNT(Notification Request) commands received from or sent to the peer on this IP address. ")
_NtfyCnts_Type = Counter32
_NtfyCnts_Object = MibTableColumn
ntfyCnts = _NtfyCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 7),
    _NtfyCnts_Type()
)
ntfyCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntfyCnts.setStatus("current")
if mibBuilder.loadTexts:
    ntfyCnts.setDescription("The total number of NTFY(Notify) commands received from or sent to the peer on this IP address. ")
_AugwFailCnts_Type = Counter32
_AugwFailCnts_Object = MibTableColumn
augwFailCnts = _AugwFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 8),
    _AugwFailCnts_Type()
)
augwFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    augwFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    augwFailCnts.setDescription("For MG : The total number of AUGW commands received that were responded to with a failure return code. For MGC : The total number of AUGW commands sent which were timed out without a response or for which a response with failure return code was received. ")
_AulnFailCnts_Type = Counter32
_AulnFailCnts_Object = MibTableColumn
aulnFailCnts = _AulnFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 9),
    _AulnFailCnts_Type()
)
aulnFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    aulnFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    aulnFailCnts.setDescription("Media gateway : The total number of AULN commands received that were responded to with a failure return code. Media gateway controller : The total number of AULN commands sent which were timed out without a response or For which a response with failure return code was received. ")
_RqntFailCnts_Type = Counter32
_RqntFailCnts_Object = MibTableColumn
rqntFailCnts = _RqntFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 10),
    _RqntFailCnts_Type()
)
rqntFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rqntFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    rqntFailCnts.setDescription("Media gateway : The total number of RQNT commands received that were responded to with a failure return code. Media gateway controller : The total number of RQNT commands sent which were timed out without a response or for which a response with failure return code was received. ")
_NtfyFailCnts_Type = Counter32
_NtfyFailCnts_Object = MibTableColumn
ntfyFailCnts = _NtfyFailCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 2, 1, 1, 11),
    _NtfyFailCnts_Type()
)
ntfyFailCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntfyFailCnts.setStatus("current")
if mibBuilder.loadTexts:
    ntfyFailCnts.setDescription("Media gateway : The total number of NTFY commands sent which were timed out without a response or for which a response with failure return code was received. Media gateway controller: The total number of NTFY commands received that were responded to with a failure return code. ")
_SrcpAdminRetyObjects_ObjectIdentity = ObjectIdentity
srcpAdminRetyObjects = _SrcpAdminRetyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 3)
)


class _SrcpRequestTimeOut_Type(Integer32):
    """Custom type srcpRequestTimeOut based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_SrcpRequestTimeOut_Type.__name__ = "Integer32"
_SrcpRequestTimeOut_Object = MibScalar
srcpRequestTimeOut = _SrcpRequestTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 3, 1),
    _SrcpRequestTimeOut_Type()
)
srcpRequestTimeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srcpRequestTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    srcpRequestTimeOut.setUnits("milliseconds")
if mibBuilder.loadTexts:
    srcpRequestTimeOut.setDescription("This object specifies the minimum timeout value. This value along with srcpRequestMaxTimeout and srcpRequestRetries is used to determine the exponential retry interval for retransmitting unacknowledged SRCP messages. It is the responsibility of the requesting entity to provide suitable timeouts for all outstanding commands, and to retry commands when timeouts exceeded. The default value of this object is 500 milliseconds. When the value of this object changes srcpAdminObjects group changed trap will be sent as specify by vismConfigChangeTypeBitMap in CISCO-VISM-MODULE-MIB. ")


class _SrcpRequestRetries_Type(Integer32):
    """Custom type srcpRequestRetries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_SrcpRequestRetries_Type.__name__ = "Integer32"
_SrcpRequestRetries_Object = MibScalar
srcpRequestRetries = _SrcpRequestRetries_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 3, 2),
    _SrcpRequestRetries_Type()
)
srcpRequestRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srcpRequestRetries.setStatus("current")
if mibBuilder.loadTexts:
    srcpRequestRetries.setDescription("This object specifies the number of retries for a SRCP request that exceeds timeout. It is the responsibility of the requesting entity to provide suitable timeouts for all outstanding commands, and to retry when times out. The default value of this object is 3. When the value of this object changes srcpAdminObjects group changed trap will be sent as specify by vismConfigChangeTypeBitMap in CISCO-VISM-MODULE-MIB. ")


class _SrcpRequestMaxTimeout_Type(Integer32):
    """Custom type srcpRequestMaxTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_SrcpRequestMaxTimeout_Type.__name__ = "Integer32"
_SrcpRequestMaxTimeout_Object = MibScalar
srcpRequestMaxTimeout = _SrcpRequestMaxTimeout_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 1, 3, 3),
    _SrcpRequestMaxTimeout_Type()
)
srcpRequestMaxTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srcpRequestMaxTimeout.setStatus("current")
if mibBuilder.loadTexts:
    srcpRequestMaxTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    srcpRequestMaxTimeout.setDescription("This object specifies the maximum timeout value. This timer value is used along with srcpRequestTimeOut and srcpRequestRetries to determine the exponential retry interval for retransmitting unacknowledged SRCP messages. The value of this timer has to be greater than or equal to srcpRequestTimeOut. The default value of this object is 500 milliseconds. When the value of this object changes srcpAdminObjects group changed trap will be sent as specify by vismConfigChangeTypeBitMap in CISCO-VISM-MODULE-MIB. ")
_SrcpMIBConformance_ObjectIdentity = ObjectIdentity
srcpMIBConformance = _SrcpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3)
)
_SrcpMIBCompliances_ObjectIdentity = ObjectIdentity
srcpMIBCompliances = _SrcpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 1)
)
_SrcpMIBGroups_ObjectIdentity = ObjectIdentity
srcpMIBGroups = _SrcpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 2)
)

# Managed Objects groups

srcpConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 2, 1)
)
srcpConfigurationGroup.setObjects(
      *(("CISCO-WAN-SRCP-MIB", "srcpVersion"),
        ("CISCO-WAN-SRCP-MIB", "srcpPortNumber"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerName"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerPortNumber"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerHeartbeatInterval"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerTimeSinceHeartbeat"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerMaxPduSize"))
)
if mibBuilder.loadTexts:
    srcpConfigurationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    srcpConfigurationGroup.setDescription("This group contains objects related to configuration of SRCP. Min Access of read only is permissible for system providing only a fixed SRCP port.")

srcpStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 2, 2)
)
srcpStatisticsGroup.setObjects(
      *(("CISCO-WAN-SRCP-MIB", "srcpStatsPeerName"),
        ("CISCO-WAN-SRCP-MIB", "packetsDiscardedCnts"),
        ("CISCO-WAN-SRCP-MIB", "augwCnts"),
        ("CISCO-WAN-SRCP-MIB", "aulnCnts"),
        ("CISCO-WAN-SRCP-MIB", "rqntCnts"),
        ("CISCO-WAN-SRCP-MIB", "ntfyCnts"),
        ("CISCO-WAN-SRCP-MIB", "augwFailCnts"),
        ("CISCO-WAN-SRCP-MIB", "aulnFailCnts"),
        ("CISCO-WAN-SRCP-MIB", "rqntFailCnts"),
        ("CISCO-WAN-SRCP-MIB", "ntfyFailCnts"))
)
if mibBuilder.loadTexts:
    srcpStatisticsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    srcpStatisticsGroup.setDescription("This group contains the statistics per SRCP peer.")

srcpConfigurationGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 2, 3)
)
srcpConfigurationGroup2.setObjects(
      *(("CISCO-WAN-SRCP-MIB", "srcpVersion"),
        ("CISCO-WAN-SRCP-MIB", "srcpPortNumber"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerName"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerPortNumber"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerHeartbeatInterval"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerTimeSinceHeartbeat"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerMaxPduSize"),
        ("CISCO-WAN-SRCP-MIB", "srcpRequestTimeOut"),
        ("CISCO-WAN-SRCP-MIB", "srcpRequestRetries"),
        ("CISCO-WAN-SRCP-MIB", "srcpRequestMaxTimeout"))
)
if mibBuilder.loadTexts:
    srcpConfigurationGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    srcpConfigurationGroup2.setDescription("This group contains objects related to configuration of SRCP. Min Access of read only is permissible for system providing only a fixed SRCP port.")

srcpStatisticsGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 2, 4)
)
srcpStatisticsGroup2.setObjects(
      *(("CISCO-WAN-SRCP-MIB", "srcpStatsPeerName"),
        ("CISCO-WAN-SRCP-MIB", "packetsDiscardedCnts"),
        ("CISCO-WAN-SRCP-MIB", "augwCnts"),
        ("CISCO-WAN-SRCP-MIB", "aulnCnts"),
        ("CISCO-WAN-SRCP-MIB", "rqntCnts"),
        ("CISCO-WAN-SRCP-MIB", "ntfyCnts"),
        ("CISCO-WAN-SRCP-MIB", "augwFailCnts"),
        ("CISCO-WAN-SRCP-MIB", "aulnFailCnts"),
        ("CISCO-WAN-SRCP-MIB", "rqntFailCnts"),
        ("CISCO-WAN-SRCP-MIB", "ntfyFailCnts"))
)
if mibBuilder.loadTexts:
    srcpStatisticsGroup2.setStatus("current")
if mibBuilder.loadTexts:
    srcpStatisticsGroup2.setDescription("This group contains the statistics per SRCP peer.")

srcpConfigurationGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 2, 5)
)
srcpConfigurationGroup3.setObjects(
      *(("CISCO-WAN-SRCP-MIB", "srcpVersion"),
        ("CISCO-WAN-SRCP-MIB", "srcpPortNumber"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerName"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerPortNumber"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerGrpHeartbeatInterval"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerGrpTimeSinceHeartbeat"),
        ("CISCO-WAN-SRCP-MIB", "srcpPeerGrpMaxPduSize"),
        ("CISCO-WAN-SRCP-MIB", "srcpRequestTimeOut"),
        ("CISCO-WAN-SRCP-MIB", "srcpRequestRetries"),
        ("CISCO-WAN-SRCP-MIB", "srcpRequestMaxTimeout"))
)
if mibBuilder.loadTexts:
    srcpConfigurationGroup3.setStatus("current")
if mibBuilder.loadTexts:
    srcpConfigurationGroup3.setDescription("This group contains objects related to configuration of SRCP. Min Access of read only is permissible for system providing only a fixed SRCP port.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

srcpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 1, 1)
)
srcpMIBCompliance.setObjects(
      *(("CISCO-WAN-SRCP-MIB", "srcpConfigurationGroup"),
        ("CISCO-WAN-SRCP-MIB", "srcpStatisticsGroup"))
)
if mibBuilder.loadTexts:
    srcpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    srcpMIBCompliance.setDescription("The compliance statement for the SNMPv2 entities which implement SRCP MIB.")

srcpMIBComplaince2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 1, 2)
)
srcpMIBComplaince2.setObjects(
      *(("CISCO-WAN-SRCP-MIB", "srcpConfigurationGroup2"),
        ("CISCO-WAN-SRCP-MIB", "srcpStatisticsGroup2"))
)
if mibBuilder.loadTexts:
    srcpMIBComplaince2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    srcpMIBComplaince2.setDescription(" The compliance statement for the SNMPv2 entities which implement SRCP MIB.")

srcpMIBComplaince3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 11, 3, 1, 3)
)
srcpMIBComplaince3.setObjects(
      *(("CISCO-WAN-SRCP-MIB", "srcpConfigurationGroup3"),
        ("CISCO-WAN-SRCP-MIB", "srcpStatisticsGroup2"))
)
if mibBuilder.loadTexts:
    srcpMIBComplaince3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    srcpMIBComplaince3.setDescription("The compliance statement for the SNMPv2 entities which implement SRCP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-SRCP-MIB",
    **{"ciscoWanSrcpMIB": ciscoWanSrcpMIB,
       "srcpObjects": srcpObjects,
       "srcpAdminObjects": srcpAdminObjects,
       "srcpVersion": srcpVersion,
       "srcpPortNumber": srcpPortNumber,
       "srcpPeerTable": srcpPeerTable,
       "srcpPeerEntry": srcpPeerEntry,
       "srcpPeerId": srcpPeerId,
       "srcpPeerName": srcpPeerName,
       "srcpPeerPortNumber": srcpPeerPortNumber,
       "srcpPeerHeartbeatInterval": srcpPeerHeartbeatInterval,
       "srcpPeerTimeSinceHeartbeat": srcpPeerTimeSinceHeartbeat,
       "srcpPeerMaxPduSize": srcpPeerMaxPduSize,
       "srcpPeerGrpParamTable": srcpPeerGrpParamTable,
       "srcpPeerGrpParamEntry": srcpPeerGrpParamEntry,
       "srcpPeerGrpHeartbeatInterval": srcpPeerGrpHeartbeatInterval,
       "srcpPeerGrpTimeSinceHeartbeat": srcpPeerGrpTimeSinceHeartbeat,
       "srcpPeerGrpMaxPduSize": srcpPeerGrpMaxPduSize,
       "srcpStatsObjects": srcpStatsObjects,
       "srcpPeerStatsTable": srcpPeerStatsTable,
       "srcpPeerStatsEntry": srcpPeerStatsEntry,
       "srcpStatsPeerIpAddress": srcpStatsPeerIpAddress,
       "srcpStatsPeerName": srcpStatsPeerName,
       "packetsDiscardedCnts": packetsDiscardedCnts,
       "augwCnts": augwCnts,
       "aulnCnts": aulnCnts,
       "rqntCnts": rqntCnts,
       "ntfyCnts": ntfyCnts,
       "augwFailCnts": augwFailCnts,
       "aulnFailCnts": aulnFailCnts,
       "rqntFailCnts": rqntFailCnts,
       "ntfyFailCnts": ntfyFailCnts,
       "srcpAdminRetyObjects": srcpAdminRetyObjects,
       "srcpRequestTimeOut": srcpRequestTimeOut,
       "srcpRequestRetries": srcpRequestRetries,
       "srcpRequestMaxTimeout": srcpRequestMaxTimeout,
       "srcpMIBConformance": srcpMIBConformance,
       "srcpMIBCompliances": srcpMIBCompliances,
       "srcpMIBCompliance": srcpMIBCompliance,
       "srcpMIBComplaince2": srcpMIBComplaince2,
       "srcpMIBComplaince3": srcpMIBComplaince3,
       "srcpMIBGroups": srcpMIBGroups,
       "srcpConfigurationGroup": srcpConfigurationGroup,
       "srcpStatisticsGroup": srcpStatisticsGroup,
       "srcpConfigurationGroup2": srcpConfigurationGroup2,
       "srcpStatisticsGroup2": srcpStatisticsGroup2,
       "srcpConfigurationGroup3": srcpConfigurationGroup3}
)
