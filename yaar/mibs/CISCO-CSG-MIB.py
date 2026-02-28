# SNMP MIB module (CISCO-CSG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CSG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:17 2026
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
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoCsgMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331)
)
if mibBuilder.loadTexts:
    ciscoCsgMIB.setRevisions(
        ("2003-02-20 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCsgMIB.setLastUpdated("200302200000Z")
if mibBuilder.loadTexts:
    ciscoCsgMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCsgMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA tel: +1 800 553-NETS E-Mail: cs-csg@cisco.com")
if mibBuilder.loadTexts:
    ciscoCsgMIB.setDescription("This MIB supports the Cisco Content Services Gateway (CSG) product. It includes five traps and four tables that enable querying CSG resource statistics.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CsgSlotNumber(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "The card (slot) number of the CSG line card within the host switch. CSG line cards cannot occupy slot 0."


class CsgEntityName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )

    if mibBuilder.loadTexts:
        description = "Name of a CSG entity. The CSG entities are 'user-group' and 'accounting'. The CsgEntityName is supported as octet string containing administrative information in human-readable form. The use of control codes should be avoided. The use of newline should be avoided. The use of leading or trailing white space should be avoided."


class CsgServerPriority(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )

    if mibBuilder.loadTexts:
        description = "This convention applies to CSG billing mediation agents and quota managers. When multiple servers of the same type are defined, the priority defines the order of activation of the servers. The lowest priority value designates the highest priority."


class CsgUserTableUpperBound(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000000),
    )

    if mibBuilder.loadTexts:
        description = "Upper bound on the number of entries in the user table."


# MIB Managed Objects in the order of their OIDs

_CiscoCsgMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCsgMIBNotifs = _CiscoCsgMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 0)
)
_CiscoCsgMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCsgMIBObjects = _CiscoCsgMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1)
)
_CsgScalars_ObjectIdentity = ObjectIdentity
csgScalars = _CsgScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 1)
)


class _CsgAgentLostRecordTimer_Type(TimeInterval):
    """Custom type csgAgentLostRecordTimer based on TimeInterval"""
    defaultValue = 60


_CsgAgentLostRecordTimer_Type.__name__ = "TimeInterval"
_CsgAgentLostRecordTimer_Object = MibScalar
csgAgentLostRecordTimer = _CsgAgentLostRecordTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 1, 1),
    _CsgAgentLostRecordTimer_Type()
)
csgAgentLostRecordTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csgAgentLostRecordTimer.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentLostRecordTimer.setDescription("The time interval for monitoring the lost-record event (ciscoCsgAgentLostRecordEvent) of a billing mediation agent (BMA). A notification is issued when the CSG detects a lost BMA record. An interval timer is started with this value. When the timer expires the lost record count (csgAgentLostRecords) is checked. If the lost record count has increased since the previous the detection, the timer is restarted to monitor another period. If the lost record count has not increased since the previous detection, a final notification is sent to indicate that the condition has cleared.")


class _CsgQuotaMgrLostRecordTimer_Type(TimeInterval):
    """Custom type csgQuotaMgrLostRecordTimer based on TimeInterval"""
    defaultValue = 60


_CsgQuotaMgrLostRecordTimer_Type.__name__ = "TimeInterval"
_CsgQuotaMgrLostRecordTimer_Object = MibScalar
csgQuotaMgrLostRecordTimer = _CsgQuotaMgrLostRecordTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 1, 2),
    _CsgQuotaMgrLostRecordTimer_Type()
)
csgQuotaMgrLostRecordTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csgQuotaMgrLostRecordTimer.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrLostRecordTimer.setDescription("The time interval for monitoring the lost-record event (ciscoCsgQuotaMgrLostRecordEvent) of a quota manager. A notification is issued when the CSG detects a lost quota manager record. An interval timer is started with this value. When the timer expires the lost record count (csgQuotaMgrLostRecords) is checked. If the lost record count has increased since the previous the detection, the timer is restarted to monitor another period. If the lost record count has not increased since the previous detection, a final notification is sent to indicate that the condition has cleared.")
_CsgUserStats_ObjectIdentity = ObjectIdentity
csgUserStats = _CsgUserStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2)
)
_CsgUserTable_Object = MibTable
csgUserTable = _CsgUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2, 1)
)
if mibBuilder.loadTexts:
    csgUserTable.setStatus("current")
if mibBuilder.loadTexts:
    csgUserTable.setDescription("Table of User statistics. Columnar objects can be modified when the row is 'active'. Rows can be created and destroyed. Entries are added to this table via csgUserRowStatus in accordance with the RowStatus convention.")
_CsgUserTableEntry_Object = MibTableRow
csgUserTableEntry = _CsgUserTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2, 1, 1)
)
csgUserTableEntry.setIndexNames(
    (0, "CISCO-CSG-MIB", "csgUserCardId"),
    (0, "CISCO-CSG-MIB", "csgUserGroupName"),
)
if mibBuilder.loadTexts:
    csgUserTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    csgUserTableEntry.setDescription("Entry that defines parameters for the User Table.")
_CsgUserCardId_Type = CsgSlotNumber
_CsgUserCardId_Object = MibTableColumn
csgUserCardId = _CsgUserCardId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2, 1, 1, 1),
    _CsgUserCardId_Type()
)
csgUserCardId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgUserCardId.setStatus("current")
if mibBuilder.loadTexts:
    csgUserCardId.setDescription("The slot number in the host switch in which the CSG card is inserted. This object is part of the index in all tables.")
_CsgUserGroupName_Type = CsgEntityName
_CsgUserGroupName_Object = MibTableColumn
csgUserGroupName = _CsgUserGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2, 1, 1, 2),
    _CsgUserGroupName_Type()
)
csgUserGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgUserGroupName.setStatus("current")
if mibBuilder.loadTexts:
    csgUserGroupName.setDescription("Name of associated user-group. This object is part of the index of this table and the csgUserDbTable.")
_CsgUserMaxEntries_Type = CsgUserTableUpperBound
_CsgUserMaxEntries_Object = MibTableColumn
csgUserMaxEntries = _CsgUserMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2, 1, 1, 3),
    _CsgUserMaxEntries_Type()
)
csgUserMaxEntries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgUserMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    csgUserMaxEntries.setDescription("Maximum User Table entries.")
_CsgUserCurrEntries_Type = Gauge32
_CsgUserCurrEntries_Object = MibTableColumn
csgUserCurrEntries = _CsgUserCurrEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2, 1, 1, 4),
    _CsgUserCurrEntries_Type()
)
csgUserCurrEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgUserCurrEntries.setStatus("current")
if mibBuilder.loadTexts:
    csgUserCurrEntries.setDescription("Current number of user table entries.")


class _CsgUserHighWater_Type(CsgUserTableUpperBound):
    """Custom type csgUserHighWater based on CsgUserTableUpperBound"""
    defaultValue = 0


_CsgUserHighWater_Type.__name__ = "CsgUserTableUpperBound"
_CsgUserHighWater_Object = MibTableColumn
csgUserHighWater = _CsgUserHighWater_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2, 1, 1, 5),
    _CsgUserHighWater_Type()
)
csgUserHighWater.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgUserHighWater.setStatus("current")
if mibBuilder.loadTexts:
    csgUserHighWater.setDescription("Highest number of entries inserted into User Table. The only write operation allowed is to reset the value to 0.")
_CsgUserLRUSteals_Type = Counter32
_CsgUserLRUSteals_Object = MibTableColumn
csgUserLRUSteals = _CsgUserLRUSteals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2, 1, 1, 6),
    _CsgUserLRUSteals_Type()
)
csgUserLRUSteals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgUserLRUSteals.setStatus("current")
if mibBuilder.loadTexts:
    csgUserLRUSteals.setDescription("Number of User Table entries acquired from LRU list. When the User Table becomes full and a new user is detected, the least recently used User Table entry is allocated to the new user.")
_CsgUserRowStatus_Type = RowStatus
_CsgUserRowStatus_Object = MibTableColumn
csgUserRowStatus = _CsgUserRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 2, 1, 1, 7),
    _CsgUserRowStatus_Type()
)
csgUserRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgUserRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csgUserRowStatus.setDescription("This object is used by the manager to create or delete the row entry in the csgUserTable following the RowStatus textual convention. If this row is deleted, then accounting records subsequently generated by the associated CSG line card (identified by csgUserCardId) will not contain user information.")
_CsgUserDataBaseStats_ObjectIdentity = ObjectIdentity
csgUserDataBaseStats = _CsgUserDataBaseStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3)
)
_CsgUserDbTable_Object = MibTable
csgUserDbTable = _CsgUserDbTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1)
)
if mibBuilder.loadTexts:
    csgUserDbTable.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbTable.setDescription("Table of user databases. Rows can be created and destroyed. Entries are added to this table via csgUserDbRowStatus in accordance with the RowStatus convention.")
_CsgUserDbTableEntry_Object = MibTableRow
csgUserDbTableEntry = _CsgUserDbTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1)
)
csgUserDbTableEntry.setIndexNames(
    (0, "CISCO-CSG-MIB", "csgUserCardId"),
    (0, "CISCO-CSG-MIB", "csgUserGroupName"),
    (0, "CISCO-CSG-MIB", "csgUserDbIpAddrType"),
    (0, "CISCO-CSG-MIB", "csgUserDbIpAddr"),
    (0, "CISCO-CSG-MIB", "csgUserDbPort"),
)
if mibBuilder.loadTexts:
    csgUserDbTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbTableEntry.setDescription("Entry that defines parameters for a User Database. The User Database is a server that returns a userid given an IP address received in request.")
_CsgUserDbIpAddrType_Type = InetAddressType
_CsgUserDbIpAddrType_Object = MibTableColumn
csgUserDbIpAddrType = _CsgUserDbIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 1),
    _CsgUserDbIpAddrType_Type()
)
csgUserDbIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgUserDbIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbIpAddrType.setDescription("Type of IP address of the user database.")
_CsgUserDbIpAddr_Type = InetAddress
_CsgUserDbIpAddr_Object = MibTableColumn
csgUserDbIpAddr = _CsgUserDbIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 2),
    _CsgUserDbIpAddr_Type()
)
csgUserDbIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgUserDbIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbIpAddr.setDescription("The IP address of the user database.")
_CsgUserDbPort_Type = InetPortNumber
_CsgUserDbPort_Object = MibTableColumn
csgUserDbPort = _CsgUserDbPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 3),
    _CsgUserDbPort_Type()
)
csgUserDbPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgUserDbPort.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbPort.setDescription("The listening UDP port of the user database.")


class _CsgUserDbState_Type(Integer32):
    """Custom type csgUserDbState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("reset", 1),
          ("active", 2),
          ("failed", 3))
    )


_CsgUserDbState_Type.__name__ = "Integer32"
_CsgUserDbState_Object = MibTableColumn
csgUserDbState = _CsgUserDbState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 4),
    _CsgUserDbState_Type()
)
csgUserDbState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgUserDbState.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbState.setDescription("State of the user database. 'reset' - State before the database is determined to be active. 'active' - The database is available and processing requests. 'failed' - The database has failed and is not processing requests.")
_CsgUserDbRequests_Type = Counter64
_CsgUserDbRequests_Object = MibTableColumn
csgUserDbRequests = _CsgUserDbRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 5),
    _CsgUserDbRequests_Type()
)
csgUserDbRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgUserDbRequests.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbRequests.setDescription("Number of user database requests.")
_CsgUserDbUidsReturned_Type = Counter64
_CsgUserDbUidsReturned_Object = MibTableColumn
csgUserDbUidsReturned = _CsgUserDbUidsReturned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 6),
    _CsgUserDbUidsReturned_Type()
)
csgUserDbUidsReturned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgUserDbUidsReturned.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbUidsReturned.setDescription("Number of user identifiers returned.")
_CsgUserDbReqResent_Type = Counter32
_CsgUserDbReqResent_Object = MibTableColumn
csgUserDbReqResent = _CsgUserDbReqResent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 7),
    _CsgUserDbReqResent_Type()
)
csgUserDbReqResent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgUserDbReqResent.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbReqResent.setDescription("Number of database requests resent.")
_CsgUserDbReqTimeouts_Type = Counter32
_CsgUserDbReqTimeouts_Object = MibTableColumn
csgUserDbReqTimeouts = _CsgUserDbReqTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 8),
    _CsgUserDbReqTimeouts_Type()
)
csgUserDbReqTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgUserDbReqTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbReqTimeouts.setDescription("Number of user database requests that have timed out.")
_CsgUserDbReqErrors_Type = Counter32
_CsgUserDbReqErrors_Object = MibTableColumn
csgUserDbReqErrors = _CsgUserDbReqErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 9),
    _CsgUserDbReqErrors_Type()
)
csgUserDbReqErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgUserDbReqErrors.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbReqErrors.setDescription("Number of errors returned on user database requests.")
_CsgUserDbRowStatus_Type = RowStatus
_CsgUserDbRowStatus_Object = MibTableColumn
csgUserDbRowStatus = _CsgUserDbRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 3, 1, 1, 10),
    _CsgUserDbRowStatus_Type()
)
csgUserDbRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgUserDbRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csgUserDbRowStatus.setDescription("This object is used by the manager to create or delete the row entry in the csgUserDbTable following the RowStatus textual convention. This row can be deleted regardless of the value of csgUserDbState. Deletion of this row means that the associated database (identified by csgUserDbIpAddr and csgUserDbPort) is no longer available to the associated CSG card. If all csgUserDbTable rows have been deleted for a given CSG card, then other mechanisms, such as intercepting RADIUS flows, may be used to associate a user name with an IP address. If this is not possible, then the user name will be absent from generated accounting records.")
_CsgAgentStats_ObjectIdentity = ObjectIdentity
csgAgentStats = _CsgAgentStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4)
)
_CsgAgentTable_Object = MibTable
csgAgentTable = _CsgAgentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1)
)
if mibBuilder.loadTexts:
    csgAgentTable.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentTable.setDescription("A table of billing mediation agents (BMAs). Columnar objects can be modified when the row is 'active'. Rows can be created and destroyed. Entries are added to this table via csgAgentRowStatus in accordance with the RowStatus convention. At least one BMA is required per CSG line card. Multiple BMAs can be configured for the purposes of load sharing and redundancy in the event of failure.")
_CsgAgentTableEntry_Object = MibTableRow
csgAgentTableEntry = _CsgAgentTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1)
)
csgAgentTableEntry.setIndexNames(
    (0, "CISCO-CSG-MIB", "csgUserCardId"),
    (0, "CISCO-CSG-MIB", "csgAgentIpAddrType"),
    (0, "CISCO-CSG-MIB", "csgAgentIpAddr"),
    (0, "CISCO-CSG-MIB", "csgAgentPort"),
)
if mibBuilder.loadTexts:
    csgAgentTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentTableEntry.setDescription("Entry that defines parameters for a mediation agent.")
_CsgAgentIpAddrType_Type = InetAddressType
_CsgAgentIpAddrType_Object = MibTableColumn
csgAgentIpAddrType = _CsgAgentIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 1),
    _CsgAgentIpAddrType_Type()
)
csgAgentIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgAgentIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentIpAddrType.setDescription("Type of IP address of a BMA.")
_CsgAgentIpAddr_Type = InetAddress
_CsgAgentIpAddr_Object = MibTableColumn
csgAgentIpAddr = _CsgAgentIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 2),
    _CsgAgentIpAddr_Type()
)
csgAgentIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgAgentIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentIpAddr.setDescription("The IP address of a BMA.")
_CsgAgentPort_Type = InetPortNumber
_CsgAgentPort_Object = MibTableColumn
csgAgentPort = _CsgAgentPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 3),
    _CsgAgentPort_Type()
)
csgAgentPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgAgentPort.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentPort.setDescription("The UDP port of a BMA.")
_CsgAgentAcctName_Type = CsgEntityName
_CsgAgentAcctName_Object = MibTableColumn
csgAgentAcctName = _CsgAgentAcctName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 4),
    _CsgAgentAcctName_Type()
)
csgAgentAcctName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgAgentAcctName.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentAcctName.setDescription("Name of associated accounting service.")
_CsgAgentPriority_Type = CsgServerPriority
_CsgAgentPriority_Object = MibTableColumn
csgAgentPriority = _CsgAgentPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 5),
    _CsgAgentPriority_Type()
)
csgAgentPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgAgentPriority.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentPriority.setDescription("The activation priority of a BMA. BMAs are activated in highest priority order. If multiple BMAs are active for load sharing, the highest priority BMAs available are activated. If an active BMA fails, the next highest priority BMA (in 'standby' state) is activated.")


class _CsgAgentState_Type(Integer32):
    """Custom type csgAgentState based on Integer32"""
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
        *(("standby", 1),
          ("failed", 2),
          ("active", 3),
          ("echowait", 4),
          ("nawait", 5),
          ("suspended", 6))
    )


_CsgAgentState_Type.__name__ = "Integer32"
_CsgAgentState_Object = MibTableColumn
csgAgentState = _CsgAgentState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 6),
    _CsgAgentState_Type()
)
csgAgentState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgAgentState.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentState.setDescription("States of a billing mediation agent. 'standby' - The server is prepared to become active. 'failed' - The server has failed to respond to requests. 'active' - The server has been activated to receive requests. 'echowait' - CSG has sent an echo request to this billing mediation agent and is waiting for a response. 'nawait' - CSG has sent a node-alive request to this billing mediation agent and is waiting for a response. 'suspended' - The server has receive a stop request from the operator.")
_CsgAgentLostRecords_Type = Counter32
_CsgAgentLostRecords_Object = MibTableColumn
csgAgentLostRecords = _CsgAgentLostRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 7),
    _CsgAgentLostRecords_Type()
)
csgAgentLostRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgAgentLostRecords.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentLostRecords.setDescription("Total number of lost records since system initialization or the last time the counter wrapped.")
_CsgAgentTotalSent_Type = Counter64
_CsgAgentTotalSent_Object = MibTableColumn
csgAgentTotalSent = _CsgAgentTotalSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 8),
    _CsgAgentTotalSent_Type()
)
csgAgentTotalSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgAgentTotalSent.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentTotalSent.setDescription("Total number of records sent to the billing mediation agent.")
_CsgAgentFailAck_Type = Counter32
_CsgAgentFailAck_Object = MibTableColumn
csgAgentFailAck = _CsgAgentFailAck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 9),
    _CsgAgentFailAck_Type()
)
csgAgentFailAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgAgentFailAck.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentFailAck.setDescription("Number of acknowledgments received from the billing mediation agent for which there are no outstanding requests.")
_CsgAgentOutstanding_Type = Gauge32
_CsgAgentOutstanding_Object = MibTableColumn
csgAgentOutstanding = _CsgAgentOutstanding_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 10),
    _CsgAgentOutstanding_Type()
)
csgAgentOutstanding.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgAgentOutstanding.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentOutstanding.setDescription("Current number of messages waiting to be ACKed.")


class _CsgAgentHighWater_Type(Unsigned32):
    """Custom type csgAgentHighWater based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CsgAgentHighWater_Type.__name__ = "Unsigned32"
_CsgAgentHighWater_Object = MibTableColumn
csgAgentHighWater = _CsgAgentHighWater_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 11),
    _CsgAgentHighWater_Type()
)
csgAgentHighWater.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgAgentHighWater.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentHighWater.setDescription("Highest number of messages waiting for ACKs. The only write operation allowed is to reset the value to 0.")
_CsgAgentBadRecord_Type = Counter32
_CsgAgentBadRecord_Object = MibTableColumn
csgAgentBadRecord = _CsgAgentBadRecord_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 12),
    _CsgAgentBadRecord_Type()
)
csgAgentBadRecord.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgAgentBadRecord.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentBadRecord.setDescription("The number of bad records received. These are records in which the CSG detected an error in attempting to decode the contents.")
_CsgAgentRetransmit_Type = Counter32
_CsgAgentRetransmit_Object = MibTableColumn
csgAgentRetransmit = _CsgAgentRetransmit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 13),
    _CsgAgentRetransmit_Type()
)
csgAgentRetransmit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgAgentRetransmit.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentRetransmit.setDescription("The number of messages retransmitted to the billing mediation agent.")
_CsgAgentRowStatus_Type = RowStatus
_CsgAgentRowStatus_Object = MibTableColumn
csgAgentRowStatus = _CsgAgentRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 4, 1, 1, 14),
    _CsgAgentRowStatus_Type()
)
csgAgentRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgAgentRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentRowStatus.setDescription("This object is used by the manager to create or delete the row entry in the csgAgentTable following the RowStatus textual convention. Deletion of a row makes a BMA (identified by csgAgentIpAddr and csgAgentPort) unavailable to the associated CSG card. At least one BMA must be available to a CSG card. Therefore, deletion of the last BMA is not allowed. This row can be deleted regardless of the value of csgAgentState. Requests queued for the deleted BMA are requeued to another BMA.")
_CsgQuotaMgrStats_ObjectIdentity = ObjectIdentity
csgQuotaMgrStats = _CsgQuotaMgrStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5)
)
_CsgQuotaMgrTable_Object = MibTable
csgQuotaMgrTable = _CsgQuotaMgrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1)
)
if mibBuilder.loadTexts:
    csgQuotaMgrTable.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrTable.setDescription("Table of CSG quota managers. Columnar objects can be modified when the row is 'active'. Rows can be created and destroyed. Entries are added to this table via csgAgentRowStatus in accordance with the RowStatus convention.")
_CsgQuotaMgrTableEntry_Object = MibTableRow
csgQuotaMgrTableEntry = _CsgQuotaMgrTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1)
)
csgQuotaMgrTableEntry.setIndexNames(
    (0, "CISCO-CSG-MIB", "csgUserCardId"),
    (0, "CISCO-CSG-MIB", "csgQuotaMgrIpAddrType"),
    (0, "CISCO-CSG-MIB", "csgQuotaMgrIpAddr"),
    (0, "CISCO-CSG-MIB", "csgQuotaMgrPort"),
)
if mibBuilder.loadTexts:
    csgQuotaMgrTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrTableEntry.setDescription("Entry that defines parameters for a quota manager.")
_CsgQuotaMgrIpAddrType_Type = InetAddressType
_CsgQuotaMgrIpAddrType_Object = MibTableColumn
csgQuotaMgrIpAddrType = _CsgQuotaMgrIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 1),
    _CsgQuotaMgrIpAddrType_Type()
)
csgQuotaMgrIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgQuotaMgrIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrIpAddrType.setDescription("Type IP address of a quota manager.")
_CsgQuotaMgrIpAddr_Type = InetAddress
_CsgQuotaMgrIpAddr_Object = MibTableColumn
csgQuotaMgrIpAddr = _CsgQuotaMgrIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 2),
    _CsgQuotaMgrIpAddr_Type()
)
csgQuotaMgrIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgQuotaMgrIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrIpAddr.setDescription("The IP address of a quota manager.")
_CsgQuotaMgrPort_Type = InetPortNumber
_CsgQuotaMgrPort_Object = MibTableColumn
csgQuotaMgrPort = _CsgQuotaMgrPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 3),
    _CsgQuotaMgrPort_Type()
)
csgQuotaMgrPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csgQuotaMgrPort.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrPort.setDescription("The UDP port of a quota manager.")
_CsgQuotaMgrUserGroupName_Type = CsgEntityName
_CsgQuotaMgrUserGroupName_Object = MibTableColumn
csgQuotaMgrUserGroupName = _CsgQuotaMgrUserGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 4),
    _CsgQuotaMgrUserGroupName_Type()
)
csgQuotaMgrUserGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgQuotaMgrUserGroupName.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrUserGroupName.setDescription("Name of associated user-group.")
_CsgQuotaMgrPriority_Type = CsgServerPriority
_CsgQuotaMgrPriority_Object = MibTableColumn
csgQuotaMgrPriority = _CsgQuotaMgrPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 5),
    _CsgQuotaMgrPriority_Type()
)
csgQuotaMgrPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgQuotaMgrPriority.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrPriority.setDescription("The priority of a quota manager.")


class _CsgQuotaMgrState_Type(Integer32):
    """Custom type csgQuotaMgrState based on Integer32"""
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
        *(("standby", 1),
          ("failed", 2),
          ("active", 3),
          ("echowait", 4),
          ("nawait", 5),
          ("suspended", 6))
    )


_CsgQuotaMgrState_Type.__name__ = "Integer32"
_CsgQuotaMgrState_Object = MibTableColumn
csgQuotaMgrState = _CsgQuotaMgrState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 6),
    _CsgQuotaMgrState_Type()
)
csgQuotaMgrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgQuotaMgrState.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrState.setDescription("States of a quota manager: 'standby' - The QuotaMgr is prepared to become active. 'failed' - The QuotaMgr has failed to respond to requests. 'active' - The QuotaMgr has been activated to receive requests. 'echowait' - CSG has sent an echo request to this QuotaMgr and is waiting for a response. 'nawait' - CSG has sent a node-alive request to this QuotaMgr and is waiting for a response. 'suspended' - The QuotaMgr has receive a stop request from the operator.")
_CsgQuotaMgrLostRecords_Type = Counter32
_CsgQuotaMgrLostRecords_Object = MibTableColumn
csgQuotaMgrLostRecords = _CsgQuotaMgrLostRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 7),
    _CsgQuotaMgrLostRecords_Type()
)
csgQuotaMgrLostRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgQuotaMgrLostRecords.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrLostRecords.setDescription("Total number of lost records since system initialization or the last time the counter wrapped.")
_CsgQuotaMgrTotalSent_Type = Counter64
_CsgQuotaMgrTotalSent_Object = MibTableColumn
csgQuotaMgrTotalSent = _CsgQuotaMgrTotalSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 8),
    _CsgQuotaMgrTotalSent_Type()
)
csgQuotaMgrTotalSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgQuotaMgrTotalSent.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrTotalSent.setDescription("Total number of records sent to the quota manager.")
_CsgQuotaMgrFailAck_Type = Counter32
_CsgQuotaMgrFailAck_Object = MibTableColumn
csgQuotaMgrFailAck = _CsgQuotaMgrFailAck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 9),
    _CsgQuotaMgrFailAck_Type()
)
csgQuotaMgrFailAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgQuotaMgrFailAck.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrFailAck.setDescription("Number of acknowledgments received from the quota manager for which there are no requests.")
_CsgQuotaMgrOutstanding_Type = Gauge32
_CsgQuotaMgrOutstanding_Object = MibTableColumn
csgQuotaMgrOutstanding = _CsgQuotaMgrOutstanding_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 10),
    _CsgQuotaMgrOutstanding_Type()
)
csgQuotaMgrOutstanding.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgQuotaMgrOutstanding.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrOutstanding.setDescription("Current number of messages waiting to be ACKed.")


class _CsgQuotaMgrHighWater_Type(Unsigned32):
    """Custom type csgQuotaMgrHighWater based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CsgQuotaMgrHighWater_Type.__name__ = "Unsigned32"
_CsgQuotaMgrHighWater_Object = MibTableColumn
csgQuotaMgrHighWater = _CsgQuotaMgrHighWater_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 11),
    _CsgQuotaMgrHighWater_Type()
)
csgQuotaMgrHighWater.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgQuotaMgrHighWater.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrHighWater.setDescription("Highest number of messages waiting for ACKs. The only write operation allowed is to reset the value to 0.")
_CsgQuotaMgrBadRecord_Type = Counter32
_CsgQuotaMgrBadRecord_Object = MibTableColumn
csgQuotaMgrBadRecord = _CsgQuotaMgrBadRecord_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 12),
    _CsgQuotaMgrBadRecord_Type()
)
csgQuotaMgrBadRecord.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgQuotaMgrBadRecord.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrBadRecord.setDescription("The number of bad records received. These are records in which the CSG detected an error in attempting to decode the contents.")
_CsgQuotaMgrRetransmit_Type = Counter32
_CsgQuotaMgrRetransmit_Object = MibTableColumn
csgQuotaMgrRetransmit = _CsgQuotaMgrRetransmit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 13),
    _CsgQuotaMgrRetransmit_Type()
)
csgQuotaMgrRetransmit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csgQuotaMgrRetransmit.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrRetransmit.setDescription("The number of messages retransmitted to the billing mediation agent.")
_CsgQuotaMgrRowStatus_Type = RowStatus
_CsgQuotaMgrRowStatus_Object = MibTableColumn
csgQuotaMgrRowStatus = _CsgQuotaMgrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 5, 1, 1, 14),
    _CsgQuotaMgrRowStatus_Type()
)
csgQuotaMgrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csgQuotaMgrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaMgrRowStatus.setDescription("This object is used by the manager to create or delete the row entry in the csgQuotaMgrTable following the RowStatus textual convention. Deletion of a row makes a QuotaMgr (identified by csgQuotaMgrIpAddr and csgQuotaMgrPort) unavailable to the associated CSG card. For the prepaid billing function, at least one QuotaMgr must be available to a CSG card. Therefore, deletion of the last QuotaMgr causes all accounting processing to switch to post-paid billing. This row can be deleted regardless of the value of csgQuotaMgrState. Requests queued for the deleted QuotaMgr are requeued to another QuotaMgr if one is available. If no QuotaMgr is available, processing reverts to post-paid billing.")
_CsgNotifsEnable_ObjectIdentity = ObjectIdentity
csgNotifsEnable = _CsgNotifsEnable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 6)
)


class _CsgAgentNotifsEnabled_Type(TruthValue):
    """Custom type csgAgentNotifsEnabled based on TruthValue"""
    defaultValue = 2


_CsgAgentNotifsEnabled_Type.__name__ = "TruthValue"
_CsgAgentNotifsEnabled_Object = MibScalar
csgAgentNotifsEnabled = _CsgAgentNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 6, 1),
    _CsgAgentNotifsEnabled_Type()
)
csgAgentNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csgAgentNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csgAgentNotifsEnabled.setDescription("The CSG Agent notification truth value. 'true' Indicates that all defined notifications for CSG agents are enabled. 'false' Indicates that CSG Agent notification generation is disabled.")


class _CsgQuotaNotifsEnabled_Type(TruthValue):
    """Custom type csgQuotaNotifsEnabled based on TruthValue"""
    defaultValue = 2


_CsgQuotaNotifsEnabled_Type.__name__ = "TruthValue"
_CsgQuotaNotifsEnabled_Object = MibScalar
csgQuotaNotifsEnabled = _CsgQuotaNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 6, 2),
    _CsgQuotaNotifsEnabled_Type()
)
csgQuotaNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csgQuotaNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csgQuotaNotifsEnabled.setDescription("The CSG notification truth value. 'true' Indicates that all defined notifications for quota servers are enabled. 'false' Indicates that CSG quota server notifications generation are disabled.")


class _CsgDatabaseNotifsEnabled_Type(TruthValue):
    """Custom type csgDatabaseNotifsEnabled based on TruthValue"""
    defaultValue = 2


_CsgDatabaseNotifsEnabled_Type.__name__ = "TruthValue"
_CsgDatabaseNotifsEnabled_Object = MibScalar
csgDatabaseNotifsEnabled = _CsgDatabaseNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 1, 6, 3),
    _CsgDatabaseNotifsEnabled_Type()
)
csgDatabaseNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csgDatabaseNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csgDatabaseNotifsEnabled.setDescription("The CSG notification truth value. 'true' Indicates that all defined notifications for the CSG database are enabled. 'false' Indicates that CSG database notification generation is disabled.")
_CiscoCsgMIBConform_ObjectIdentity = ObjectIdentity
ciscoCsgMIBConform = _CiscoCsgMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2)
)
_CiscoCsgMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCsgMIBCompliances = _CiscoCsgMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2, 1)
)
_CiscoCsgMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCsgMIBGroups = _CiscoCsgMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2, 2)
)

# Managed Objects groups

ciscoUserGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2, 2, 1)
)
ciscoUserGroup.setObjects(
      *(("CISCO-CSG-MIB", "csgUserMaxEntries"),
        ("CISCO-CSG-MIB", "csgUserCurrEntries"),
        ("CISCO-CSG-MIB", "csgUserHighWater"),
        ("CISCO-CSG-MIB", "csgUserLRUSteals"),
        ("CISCO-CSG-MIB", "csgUserRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoUserGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUserGroup.setDescription("CSG User Table Statistic objects.")

ciscoUserDbGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2, 2, 2)
)
ciscoUserDbGroup.setObjects(
      *(("CISCO-CSG-MIB", "csgUserDbState"),
        ("CISCO-CSG-MIB", "csgUserDbRequests"),
        ("CISCO-CSG-MIB", "csgUserDbUidsReturned"),
        ("CISCO-CSG-MIB", "csgUserDbReqResent"),
        ("CISCO-CSG-MIB", "csgUserDbReqTimeouts"),
        ("CISCO-CSG-MIB", "csgUserDbReqErrors"),
        ("CISCO-CSG-MIB", "csgUserDbRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoUserDbGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUserDbGroup.setDescription("CSG Statistic objects.")

ciscoAgentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2, 2, 3)
)
ciscoAgentGroup.setObjects(
      *(("CISCO-CSG-MIB", "csgAgentAcctName"),
        ("CISCO-CSG-MIB", "csgAgentPriority"),
        ("CISCO-CSG-MIB", "csgAgentState"),
        ("CISCO-CSG-MIB", "csgAgentLostRecords"),
        ("CISCO-CSG-MIB", "csgAgentTotalSent"),
        ("CISCO-CSG-MIB", "csgAgentFailAck"),
        ("CISCO-CSG-MIB", "csgAgentOutstanding"),
        ("CISCO-CSG-MIB", "csgAgentHighWater"),
        ("CISCO-CSG-MIB", "csgAgentBadRecord"),
        ("CISCO-CSG-MIB", "csgAgentRetransmit"),
        ("CISCO-CSG-MIB", "csgAgentLostRecordTimer"),
        ("CISCO-CSG-MIB", "csgAgentRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoAgentGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAgentGroup.setDescription("CSG Statistic objects.")

ciscoQuotaMgrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2, 2, 4)
)
ciscoQuotaMgrGroup.setObjects(
      *(("CISCO-CSG-MIB", "csgQuotaMgrUserGroupName"),
        ("CISCO-CSG-MIB", "csgQuotaMgrPriority"),
        ("CISCO-CSG-MIB", "csgQuotaMgrState"),
        ("CISCO-CSG-MIB", "csgQuotaMgrLostRecords"),
        ("CISCO-CSG-MIB", "csgQuotaMgrTotalSent"),
        ("CISCO-CSG-MIB", "csgQuotaMgrFailAck"),
        ("CISCO-CSG-MIB", "csgQuotaMgrOutstanding"),
        ("CISCO-CSG-MIB", "csgQuotaMgrHighWater"),
        ("CISCO-CSG-MIB", "csgQuotaMgrBadRecord"),
        ("CISCO-CSG-MIB", "csgQuotaMgrRetransmit"),
        ("CISCO-CSG-MIB", "csgQuotaMgrLostRecordTimer"),
        ("CISCO-CSG-MIB", "csgQuotaMgrRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoQuotaMgrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoQuotaMgrGroup.setDescription("CSG Statistic objects.")

ciscoCsgNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2, 2, 5)
)
ciscoCsgNotifEnableGroup.setObjects(
      *(("CISCO-CSG-MIB", "csgAgentNotifsEnabled"),
        ("CISCO-CSG-MIB", "csgQuotaNotifsEnabled"),
        ("CISCO-CSG-MIB", "csgDatabaseNotifsEnabled"))
)
if mibBuilder.loadTexts:
    ciscoCsgNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCsgNotifEnableGroup.setDescription("CSG notifications enable/disable flags.")


# Notification objects

ciscoCsgAgentStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 0, 1)
)
ciscoCsgAgentStateChange.setObjects(
      *(("CISCO-CSG-MIB", "csgAgentState"),
        ("CISCO-CSG-MIB", "csgAgentLostRecords"),
        ("CISCO-CSG-MIB", "csgAgentTotalSent"),
        ("CISCO-CSG-MIB", "csgAgentFailAck"),
        ("CISCO-CSG-MIB", "csgAgentOutstanding"),
        ("CISCO-CSG-MIB", "csgAgentHighWater"),
        ("CISCO-CSG-MIB", "csgAgentBadRecord"),
        ("CISCO-CSG-MIB", "csgAgentRetransmit"))
)
if mibBuilder.loadTexts:
    ciscoCsgAgentStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCsgAgentStateChange.setDescription("This notification is issued when csgAgentNotifsEnabled is set to 'true', and the billing mediation agent changes state. There is one exception: No notification is issued for state changes involving 'echowait' because this would cause an excessive number of notifications.")

ciscoCsgQuotaMgrStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 0, 2)
)
ciscoCsgQuotaMgrStateChange.setObjects(
      *(("CISCO-CSG-MIB", "csgQuotaMgrState"),
        ("CISCO-CSG-MIB", "csgQuotaMgrLostRecords"),
        ("CISCO-CSG-MIB", "csgQuotaMgrTotalSent"),
        ("CISCO-CSG-MIB", "csgQuotaMgrFailAck"),
        ("CISCO-CSG-MIB", "csgQuotaMgrOutstanding"),
        ("CISCO-CSG-MIB", "csgQuotaMgrHighWater"),
        ("CISCO-CSG-MIB", "csgQuotaMgrBadRecord"),
        ("CISCO-CSG-MIB", "csgQuotaMgrRetransmit"))
)
if mibBuilder.loadTexts:
    ciscoCsgQuotaMgrStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCsgQuotaMgrStateChange.setDescription("This notification is issued when csgQuotaNotifsEnabled is set to 'true', and the quota manager changes state. There is one exception: No notification is issued for state changes involving 'echowait' because this would cause an excessive number of notifications.")

ciscoCsgUserDbStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 0, 3)
)
ciscoCsgUserDbStateChange.setObjects(
      *(("CISCO-CSG-MIB", "csgUserDbState"),
        ("CISCO-CSG-MIB", "csgUserDbRequests"),
        ("CISCO-CSG-MIB", "csgUserDbUidsReturned"),
        ("CISCO-CSG-MIB", "csgUserDbReqResent"),
        ("CISCO-CSG-MIB", "csgUserDbReqTimeouts"),
        ("CISCO-CSG-MIB", "csgUserDbReqErrors"))
)
if mibBuilder.loadTexts:
    ciscoCsgUserDbStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCsgUserDbStateChange.setDescription("This notification is issued when csgDatabaseNotifsEnabled is set to 'true', and the user database changes state.")

ciscoCsgAgentLostRecordEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 0, 4)
)
ciscoCsgAgentLostRecordEvent.setObjects(
      *(("CISCO-CSG-MIB", "csgAgentState"),
        ("CISCO-CSG-MIB", "csgAgentLostRecords"),
        ("CISCO-CSG-MIB", "csgAgentTotalSent"),
        ("CISCO-CSG-MIB", "csgAgentFailAck"),
        ("CISCO-CSG-MIB", "csgAgentOutstanding"),
        ("CISCO-CSG-MIB", "csgAgentHighWater"),
        ("CISCO-CSG-MIB", "csgAgentBadRecord"),
        ("CISCO-CSG-MIB", "csgAgentRetransmit"))
)
if mibBuilder.loadTexts:
    ciscoCsgAgentLostRecordEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCsgAgentLostRecordEvent.setDescription("This notification is issued when csgAgentNotifsEnabled is set to 'true', and the CSG must discard accounting records that should be sent to the billing mediation agent. Initially, csgAgentLostRecords is set to 0. When a record is discarded, csgAgentLostRecords is incremented, a period timer is started, and this notification is issued. The NMS and the agent save this value. The agent continues to increment csgAgentLostRecords each time a record is lost. When the period timer expires, the agent compares the current value of csgAgentLostRecords with the previous (saved) value. If the values are equal this notification is issued again, signalling to the NMS that the condition has been cleared. Otherwise, the timer is restarted to monitor the next period. When a record is lost and no period timer is active, this notification is issued and the above procedure is repeated.")

ciscoCsgQuotaMgrLostRecordEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 0, 5)
)
ciscoCsgQuotaMgrLostRecordEvent.setObjects(
      *(("CISCO-CSG-MIB", "csgQuotaMgrState"),
        ("CISCO-CSG-MIB", "csgQuotaMgrLostRecords"),
        ("CISCO-CSG-MIB", "csgQuotaMgrTotalSent"),
        ("CISCO-CSG-MIB", "csgQuotaMgrFailAck"),
        ("CISCO-CSG-MIB", "csgQuotaMgrOutstanding"),
        ("CISCO-CSG-MIB", "csgQuotaMgrHighWater"),
        ("CISCO-CSG-MIB", "csgQuotaMgrBadRecord"),
        ("CISCO-CSG-MIB", "csgQuotaMgrRetransmit"))
)
if mibBuilder.loadTexts:
    ciscoCsgQuotaMgrLostRecordEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCsgQuotaMgrLostRecordEvent.setDescription("This notification is issued when csgQuotaNotifsEnabled is set to 'true', and the CSG must discard request records to be sent to the quota manager. The processing is the same as described in the description for ciscoCsgAgentLostRecordEvent.")


# Notifications groups

ciscoCsgNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2, 2, 6)
)
ciscoCsgNotifGroup.setObjects(
      *(("CISCO-CSG-MIB", "ciscoCsgAgentStateChange"),
        ("CISCO-CSG-MIB", "ciscoCsgQuotaMgrStateChange"),
        ("CISCO-CSG-MIB", "ciscoCsgUserDbStateChange"),
        ("CISCO-CSG-MIB", "ciscoCsgAgentLostRecordEvent"),
        ("CISCO-CSG-MIB", "ciscoCsgQuotaMgrLostRecordEvent"))
)
if mibBuilder.loadTexts:
    ciscoCsgNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCsgNotifGroup.setDescription("A collection of objects providing CSG notifications.")


# Agent capabilities


# Module compliance

ciscoCsgMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 331, 2, 1, 1)
)
ciscoCsgMIBCompliance.setObjects(
      *(("CISCO-CSG-MIB", "ciscoUserGroup"),
        ("CISCO-CSG-MIB", "ciscoAgentGroup"),
        ("CISCO-CSG-MIB", "ciscoQuotaMgrGroup"),
        ("CISCO-CSG-MIB", "ciscoUserDbGroup"),
        ("CISCO-CSG-MIB", "ciscoCsgNotifEnableGroup"),
        ("CISCO-CSG-MIB", "ciscoCsgNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoCsgMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCsgMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco CSG line card MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CSG-MIB",
    **{"CsgSlotNumber": CsgSlotNumber,
       "CsgEntityName": CsgEntityName,
       "CsgServerPriority": CsgServerPriority,
       "CsgUserTableUpperBound": CsgUserTableUpperBound,
       "ciscoCsgMIB": ciscoCsgMIB,
       "ciscoCsgMIBNotifs": ciscoCsgMIBNotifs,
       "ciscoCsgAgentStateChange": ciscoCsgAgentStateChange,
       "ciscoCsgQuotaMgrStateChange": ciscoCsgQuotaMgrStateChange,
       "ciscoCsgUserDbStateChange": ciscoCsgUserDbStateChange,
       "ciscoCsgAgentLostRecordEvent": ciscoCsgAgentLostRecordEvent,
       "ciscoCsgQuotaMgrLostRecordEvent": ciscoCsgQuotaMgrLostRecordEvent,
       "ciscoCsgMIBObjects": ciscoCsgMIBObjects,
       "csgScalars": csgScalars,
       "csgAgentLostRecordTimer": csgAgentLostRecordTimer,
       "csgQuotaMgrLostRecordTimer": csgQuotaMgrLostRecordTimer,
       "csgUserStats": csgUserStats,
       "csgUserTable": csgUserTable,
       "csgUserTableEntry": csgUserTableEntry,
       "csgUserCardId": csgUserCardId,
       "csgUserGroupName": csgUserGroupName,
       "csgUserMaxEntries": csgUserMaxEntries,
       "csgUserCurrEntries": csgUserCurrEntries,
       "csgUserHighWater": csgUserHighWater,
       "csgUserLRUSteals": csgUserLRUSteals,
       "csgUserRowStatus": csgUserRowStatus,
       "csgUserDataBaseStats": csgUserDataBaseStats,
       "csgUserDbTable": csgUserDbTable,
       "csgUserDbTableEntry": csgUserDbTableEntry,
       "csgUserDbIpAddrType": csgUserDbIpAddrType,
       "csgUserDbIpAddr": csgUserDbIpAddr,
       "csgUserDbPort": csgUserDbPort,
       "csgUserDbState": csgUserDbState,
       "csgUserDbRequests": csgUserDbRequests,
       "csgUserDbUidsReturned": csgUserDbUidsReturned,
       "csgUserDbReqResent": csgUserDbReqResent,
       "csgUserDbReqTimeouts": csgUserDbReqTimeouts,
       "csgUserDbReqErrors": csgUserDbReqErrors,
       "csgUserDbRowStatus": csgUserDbRowStatus,
       "csgAgentStats": csgAgentStats,
       "csgAgentTable": csgAgentTable,
       "csgAgentTableEntry": csgAgentTableEntry,
       "csgAgentIpAddrType": csgAgentIpAddrType,
       "csgAgentIpAddr": csgAgentIpAddr,
       "csgAgentPort": csgAgentPort,
       "csgAgentAcctName": csgAgentAcctName,
       "csgAgentPriority": csgAgentPriority,
       "csgAgentState": csgAgentState,
       "csgAgentLostRecords": csgAgentLostRecords,
       "csgAgentTotalSent": csgAgentTotalSent,
       "csgAgentFailAck": csgAgentFailAck,
       "csgAgentOutstanding": csgAgentOutstanding,
       "csgAgentHighWater": csgAgentHighWater,
       "csgAgentBadRecord": csgAgentBadRecord,
       "csgAgentRetransmit": csgAgentRetransmit,
       "csgAgentRowStatus": csgAgentRowStatus,
       "csgQuotaMgrStats": csgQuotaMgrStats,
       "csgQuotaMgrTable": csgQuotaMgrTable,
       "csgQuotaMgrTableEntry": csgQuotaMgrTableEntry,
       "csgQuotaMgrIpAddrType": csgQuotaMgrIpAddrType,
       "csgQuotaMgrIpAddr": csgQuotaMgrIpAddr,
       "csgQuotaMgrPort": csgQuotaMgrPort,
       "csgQuotaMgrUserGroupName": csgQuotaMgrUserGroupName,
       "csgQuotaMgrPriority": csgQuotaMgrPriority,
       "csgQuotaMgrState": csgQuotaMgrState,
       "csgQuotaMgrLostRecords": csgQuotaMgrLostRecords,
       "csgQuotaMgrTotalSent": csgQuotaMgrTotalSent,
       "csgQuotaMgrFailAck": csgQuotaMgrFailAck,
       "csgQuotaMgrOutstanding": csgQuotaMgrOutstanding,
       "csgQuotaMgrHighWater": csgQuotaMgrHighWater,
       "csgQuotaMgrBadRecord": csgQuotaMgrBadRecord,
       "csgQuotaMgrRetransmit": csgQuotaMgrRetransmit,
       "csgQuotaMgrRowStatus": csgQuotaMgrRowStatus,
       "csgNotifsEnable": csgNotifsEnable,
       "csgAgentNotifsEnabled": csgAgentNotifsEnabled,
       "csgQuotaNotifsEnabled": csgQuotaNotifsEnabled,
       "csgDatabaseNotifsEnabled": csgDatabaseNotifsEnabled,
       "ciscoCsgMIBConform": ciscoCsgMIBConform,
       "ciscoCsgMIBCompliances": ciscoCsgMIBCompliances,
       "ciscoCsgMIBCompliance": ciscoCsgMIBCompliance,
       "ciscoCsgMIBGroups": ciscoCsgMIBGroups,
       "ciscoUserGroup": ciscoUserGroup,
       "ciscoUserDbGroup": ciscoUserDbGroup,
       "ciscoAgentGroup": ciscoAgentGroup,
       "ciscoQuotaMgrGroup": ciscoQuotaMgrGroup,
       "ciscoCsgNotifEnableGroup": ciscoCsgNotifEnableGroup,
       "ciscoCsgNotifGroup": ciscoCsgNotifGroup}
)
