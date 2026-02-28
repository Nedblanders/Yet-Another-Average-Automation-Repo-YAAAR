# SNMP MIB module (CISCO-FIREPOWER-TRIG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-TRIG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:28:20 2026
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

(CfprManagedObjectDn,
 CfprManagedObjectId,
 ciscoFirepowerMIBObjects) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-MIB",
    "CfprManagedObjectDn",
    "CfprManagedObjectId",
    "ciscoFirepowerMIBObjects")

(CfprPolicyPolicyOwner,
 CfprTrigAdminState,
 CfprTrigDay,
 CfprTrigOperState,
 CfprTrigTokenOperState,
 CfprTrigTrigOperState,
 CfprTrigTriggeredState) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprPolicyPolicyOwner",
    "CfprTrigAdminState",
    "CfprTrigDay",
    "CfprTrigOperState",
    "CfprTrigTokenOperState",
    "CfprTrigTrigOperState",
    "CfprTrigTriggeredState")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoAlarmSeverity,
 CiscoInetAddressMask,
 CiscoNetworkAddress,
 TimeIntervalSec,
 Unsigned64) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoAlarmSeverity",
    "CiscoInetAddressMask",
    "CiscoNetworkAddress",
    "TimeIntervalSec",
    "Unsigned64")

(InetAddressIPv4,
 InetAddressIPv6) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv4",
    "InetAddressIPv6")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 RowPointer,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowPointer",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cfprTrigObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79)
)
if mibBuilder.loadTexts:
    cfprTrigObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprTrigObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprTrigObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprTrigObjects.setDescription("MIB representation of the Cisco Firepower TRIG management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprTrigAbsWindowTable_Object = MibTable
cfprTrigAbsWindowTable = _CfprTrigAbsWindowTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1)
)
if mibBuilder.loadTexts:
    cfprTrigAbsWindowTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowTable.setDescription("Cisco Firepower trig:AbsWindow managed object table")
_CfprTrigAbsWindowEntry_Object = MibTableRow
cfprTrigAbsWindowEntry = _CfprTrigAbsWindowEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1)
)
cfprTrigAbsWindowEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-TRIG-MIB", "cfprTrigAbsWindowInstanceId"),
)
if mibBuilder.loadTexts:
    cfprTrigAbsWindowEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowEntry.setDescription("Entry for the cfprTrigAbsWindowTable table.")
_CfprTrigAbsWindowInstanceId_Type = CfprManagedObjectId
_CfprTrigAbsWindowInstanceId_Object = MibTableColumn
cfprTrigAbsWindowInstanceId = _CfprTrigAbsWindowInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 1),
    _CfprTrigAbsWindowInstanceId_Type()
)
cfprTrigAbsWindowInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowInstanceId.setDescription("Instance identifier of the managed object.")
_CfprTrigAbsWindowDn_Type = CfprManagedObjectDn
_CfprTrigAbsWindowDn_Object = MibTableColumn
cfprTrigAbsWindowDn = _CfprTrigAbsWindowDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 2),
    _CfprTrigAbsWindowDn_Type()
)
cfprTrigAbsWindowDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowDn.setDescription("Cisco Firepower trig:AbsWindow:dn managed object property")
_CfprTrigAbsWindowRn_Type = SnmpAdminString
_CfprTrigAbsWindowRn_Object = MibTableColumn
cfprTrigAbsWindowRn = _CfprTrigAbsWindowRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 3),
    _CfprTrigAbsWindowRn_Type()
)
cfprTrigAbsWindowRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowRn.setDescription("Cisco Firepower trig:AbsWindow:rn managed object property")
_CfprTrigAbsWindowConcurCap_Type = Gauge32
_CfprTrigAbsWindowConcurCap_Object = MibTableColumn
cfprTrigAbsWindowConcurCap = _CfprTrigAbsWindowConcurCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 4),
    _CfprTrigAbsWindowConcurCap_Type()
)
cfprTrigAbsWindowConcurCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowConcurCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowConcurCap.setDescription("Cisco Firepower trig:AbsWindow:concurCap managed object property")
_CfprTrigAbsWindowDate_Type = DateAndTime
_CfprTrigAbsWindowDate_Object = MibTableColumn
cfprTrigAbsWindowDate = _CfprTrigAbsWindowDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 5),
    _CfprTrigAbsWindowDate_Type()
)
cfprTrigAbsWindowDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowDate.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowDate.setDescription("Cisco Firepower trig:AbsWindow:date managed object property")
_CfprTrigAbsWindowJobCount_Type = Gauge32
_CfprTrigAbsWindowJobCount_Object = MibTableColumn
cfprTrigAbsWindowJobCount = _CfprTrigAbsWindowJobCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 6),
    _CfprTrigAbsWindowJobCount_Type()
)
cfprTrigAbsWindowJobCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowJobCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowJobCount.setDescription("Cisco Firepower trig:AbsWindow:jobCount managed object property")
_CfprTrigAbsWindowName_Type = SnmpAdminString
_CfprTrigAbsWindowName_Object = MibTableColumn
cfprTrigAbsWindowName = _CfprTrigAbsWindowName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 7),
    _CfprTrigAbsWindowName_Type()
)
cfprTrigAbsWindowName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowName.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowName.setDescription("Cisco Firepower trig:AbsWindow:name managed object property")
_CfprTrigAbsWindowProcBreak_Type = SnmpAdminString
_CfprTrigAbsWindowProcBreak_Object = MibTableColumn
cfprTrigAbsWindowProcBreak = _CfprTrigAbsWindowProcBreak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 8),
    _CfprTrigAbsWindowProcBreak_Type()
)
cfprTrigAbsWindowProcBreak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowProcBreak.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowProcBreak.setDescription("Cisco Firepower trig:AbsWindow:procBreak managed object property")
_CfprTrigAbsWindowProcCap_Type = Gauge32
_CfprTrigAbsWindowProcCap_Object = MibTableColumn
cfprTrigAbsWindowProcCap = _CfprTrigAbsWindowProcCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 9),
    _CfprTrigAbsWindowProcCap_Type()
)
cfprTrigAbsWindowProcCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowProcCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowProcCap.setDescription("Cisco Firepower trig:AbsWindow:procCap managed object property")
_CfprTrigAbsWindowTimeCap_Type = SnmpAdminString
_CfprTrigAbsWindowTimeCap_Object = MibTableColumn
cfprTrigAbsWindowTimeCap = _CfprTrigAbsWindowTimeCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 10),
    _CfprTrigAbsWindowTimeCap_Type()
)
cfprTrigAbsWindowTimeCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowTimeCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowTimeCap.setDescription("Cisco Firepower trig:AbsWindow:timeCap managed object property")
_CfprTrigAbsWindowStart_Type = TruthValue
_CfprTrigAbsWindowStart_Object = MibTableColumn
cfprTrigAbsWindowStart = _CfprTrigAbsWindowStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 1, 1, 11),
    _CfprTrigAbsWindowStart_Type()
)
cfprTrigAbsWindowStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowStart.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigAbsWindowStart.setDescription("Cisco Firepower trig:AbsWindow:start managed object property")
_CfprTrigClientTokenTable_Object = MibTable
cfprTrigClientTokenTable = _CfprTrigClientTokenTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 2)
)
if mibBuilder.loadTexts:
    cfprTrigClientTokenTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigClientTokenTable.setDescription("Cisco Firepower trig:ClientToken managed object table")
_CfprTrigClientTokenEntry_Object = MibTableRow
cfprTrigClientTokenEntry = _CfprTrigClientTokenEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 2, 1)
)
cfprTrigClientTokenEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-TRIG-MIB", "cfprTrigClientTokenInstanceId"),
)
if mibBuilder.loadTexts:
    cfprTrigClientTokenEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigClientTokenEntry.setDescription("Entry for the cfprTrigClientTokenTable table.")
_CfprTrigClientTokenInstanceId_Type = CfprManagedObjectId
_CfprTrigClientTokenInstanceId_Object = MibTableColumn
cfprTrigClientTokenInstanceId = _CfprTrigClientTokenInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 2, 1, 1),
    _CfprTrigClientTokenInstanceId_Type()
)
cfprTrigClientTokenInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprTrigClientTokenInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigClientTokenInstanceId.setDescription("Instance identifier of the managed object.")
_CfprTrigClientTokenDn_Type = CfprManagedObjectDn
_CfprTrigClientTokenDn_Object = MibTableColumn
cfprTrigClientTokenDn = _CfprTrigClientTokenDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 2, 1, 2),
    _CfprTrigClientTokenDn_Type()
)
cfprTrigClientTokenDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigClientTokenDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigClientTokenDn.setDescription("Cisco Firepower trig:ClientToken:dn managed object property")
_CfprTrigClientTokenRn_Type = SnmpAdminString
_CfprTrigClientTokenRn_Object = MibTableColumn
cfprTrigClientTokenRn = _CfprTrigClientTokenRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 2, 1, 3),
    _CfprTrigClientTokenRn_Type()
)
cfprTrigClientTokenRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigClientTokenRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigClientTokenRn.setDescription("Cisco Firepower trig:ClientToken:rn managed object property")
_CfprTrigClientTokenActivityTs_Type = DateAndTime
_CfprTrigClientTokenActivityTs_Object = MibTableColumn
cfprTrigClientTokenActivityTs = _CfprTrigClientTokenActivityTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 2, 1, 4),
    _CfprTrigClientTokenActivityTs_Type()
)
cfprTrigClientTokenActivityTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigClientTokenActivityTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigClientTokenActivityTs.setDescription("Cisco Firepower trig:ClientToken:activityTs managed object property")
_CfprTrigClientTokenId_Type = Unsigned64
_CfprTrigClientTokenId_Object = MibTableColumn
cfprTrigClientTokenId = _CfprTrigClientTokenId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 2, 1, 5),
    _CfprTrigClientTokenId_Type()
)
cfprTrigClientTokenId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigClientTokenId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigClientTokenId.setDescription("Cisco Firepower trig:ClientToken:id managed object property")
_CfprTrigClientTokenOperState_Type = CfprTrigTokenOperState
_CfprTrigClientTokenOperState_Object = MibTableColumn
cfprTrigClientTokenOperState = _CfprTrigClientTokenOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 2, 1, 6),
    _CfprTrigClientTokenOperState_Type()
)
cfprTrigClientTokenOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigClientTokenOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigClientTokenOperState.setDescription("Cisco Firepower trig:ClientToken:operState managed object property")
_CfprTrigLocalAbsWindowTable_Object = MibTable
cfprTrigLocalAbsWindowTable = _CfprTrigLocalAbsWindowTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3)
)
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowTable.setDescription("Cisco Firepower trig:LocalAbsWindow managed object table")
_CfprTrigLocalAbsWindowEntry_Object = MibTableRow
cfprTrigLocalAbsWindowEntry = _CfprTrigLocalAbsWindowEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1)
)
cfprTrigLocalAbsWindowEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-TRIG-MIB", "cfprTrigLocalAbsWindowInstanceId"),
)
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowEntry.setDescription("Entry for the cfprTrigLocalAbsWindowTable table.")
_CfprTrigLocalAbsWindowInstanceId_Type = CfprManagedObjectId
_CfprTrigLocalAbsWindowInstanceId_Object = MibTableColumn
cfprTrigLocalAbsWindowInstanceId = _CfprTrigLocalAbsWindowInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 1),
    _CfprTrigLocalAbsWindowInstanceId_Type()
)
cfprTrigLocalAbsWindowInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowInstanceId.setDescription("Instance identifier of the managed object.")
_CfprTrigLocalAbsWindowDn_Type = CfprManagedObjectDn
_CfprTrigLocalAbsWindowDn_Object = MibTableColumn
cfprTrigLocalAbsWindowDn = _CfprTrigLocalAbsWindowDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 2),
    _CfprTrigLocalAbsWindowDn_Type()
)
cfprTrigLocalAbsWindowDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowDn.setDescription("Cisco Firepower trig:LocalAbsWindow:dn managed object property")
_CfprTrigLocalAbsWindowRn_Type = SnmpAdminString
_CfprTrigLocalAbsWindowRn_Object = MibTableColumn
cfprTrigLocalAbsWindowRn = _CfprTrigLocalAbsWindowRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 3),
    _CfprTrigLocalAbsWindowRn_Type()
)
cfprTrigLocalAbsWindowRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowRn.setDescription("Cisco Firepower trig:LocalAbsWindow:rn managed object property")
_CfprTrigLocalAbsWindowConcurCap_Type = Gauge32
_CfprTrigLocalAbsWindowConcurCap_Object = MibTableColumn
cfprTrigLocalAbsWindowConcurCap = _CfprTrigLocalAbsWindowConcurCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 4),
    _CfprTrigLocalAbsWindowConcurCap_Type()
)
cfprTrigLocalAbsWindowConcurCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowConcurCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowConcurCap.setDescription("Cisco Firepower trig:LocalAbsWindow:concurCap managed object property")
_CfprTrigLocalAbsWindowDate_Type = DateAndTime
_CfprTrigLocalAbsWindowDate_Object = MibTableColumn
cfprTrigLocalAbsWindowDate = _CfprTrigLocalAbsWindowDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 5),
    _CfprTrigLocalAbsWindowDate_Type()
)
cfprTrigLocalAbsWindowDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowDate.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowDate.setDescription("Cisco Firepower trig:LocalAbsWindow:date managed object property")
_CfprTrigLocalAbsWindowJobCount_Type = Gauge32
_CfprTrigLocalAbsWindowJobCount_Object = MibTableColumn
cfprTrigLocalAbsWindowJobCount = _CfprTrigLocalAbsWindowJobCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 6),
    _CfprTrigLocalAbsWindowJobCount_Type()
)
cfprTrigLocalAbsWindowJobCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowJobCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowJobCount.setDescription("Cisco Firepower trig:LocalAbsWindow:jobCount managed object property")
_CfprTrigLocalAbsWindowName_Type = SnmpAdminString
_CfprTrigLocalAbsWindowName_Object = MibTableColumn
cfprTrigLocalAbsWindowName = _CfprTrigLocalAbsWindowName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 7),
    _CfprTrigLocalAbsWindowName_Type()
)
cfprTrigLocalAbsWindowName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowName.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowName.setDescription("Cisco Firepower trig:LocalAbsWindow:name managed object property")
_CfprTrigLocalAbsWindowProcBreak_Type = SnmpAdminString
_CfprTrigLocalAbsWindowProcBreak_Object = MibTableColumn
cfprTrigLocalAbsWindowProcBreak = _CfprTrigLocalAbsWindowProcBreak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 8),
    _CfprTrigLocalAbsWindowProcBreak_Type()
)
cfprTrigLocalAbsWindowProcBreak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowProcBreak.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowProcBreak.setDescription("Cisco Firepower trig:LocalAbsWindow:procBreak managed object property")
_CfprTrigLocalAbsWindowProcCap_Type = Gauge32
_CfprTrigLocalAbsWindowProcCap_Object = MibTableColumn
cfprTrigLocalAbsWindowProcCap = _CfprTrigLocalAbsWindowProcCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 9),
    _CfprTrigLocalAbsWindowProcCap_Type()
)
cfprTrigLocalAbsWindowProcCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowProcCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowProcCap.setDescription("Cisco Firepower trig:LocalAbsWindow:procCap managed object property")
_CfprTrigLocalAbsWindowTimeCap_Type = SnmpAdminString
_CfprTrigLocalAbsWindowTimeCap_Object = MibTableColumn
cfprTrigLocalAbsWindowTimeCap = _CfprTrigLocalAbsWindowTimeCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 10),
    _CfprTrigLocalAbsWindowTimeCap_Type()
)
cfprTrigLocalAbsWindowTimeCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowTimeCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowTimeCap.setDescription("Cisco Firepower trig:LocalAbsWindow:timeCap managed object property")
_CfprTrigLocalAbsWindowStart_Type = TruthValue
_CfprTrigLocalAbsWindowStart_Object = MibTableColumn
cfprTrigLocalAbsWindowStart = _CfprTrigLocalAbsWindowStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 3, 1, 11),
    _CfprTrigLocalAbsWindowStart_Type()
)
cfprTrigLocalAbsWindowStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowStart.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalAbsWindowStart.setDescription("Cisco Firepower trig:LocalAbsWindow:start managed object property")
_CfprTrigLocalSchedTable_Object = MibTable
cfprTrigLocalSchedTable = _CfprTrigLocalSchedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4)
)
if mibBuilder.loadTexts:
    cfprTrigLocalSchedTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedTable.setDescription("Cisco Firepower trig:LocalSched managed object table")
_CfprTrigLocalSchedEntry_Object = MibTableRow
cfprTrigLocalSchedEntry = _CfprTrigLocalSchedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1)
)
cfprTrigLocalSchedEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-TRIG-MIB", "cfprTrigLocalSchedInstanceId"),
)
if mibBuilder.loadTexts:
    cfprTrigLocalSchedEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedEntry.setDescription("Entry for the cfprTrigLocalSchedTable table.")
_CfprTrigLocalSchedInstanceId_Type = CfprManagedObjectId
_CfprTrigLocalSchedInstanceId_Object = MibTableColumn
cfprTrigLocalSchedInstanceId = _CfprTrigLocalSchedInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 1),
    _CfprTrigLocalSchedInstanceId_Type()
)
cfprTrigLocalSchedInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedInstanceId.setDescription("Instance identifier of the managed object.")
_CfprTrigLocalSchedDn_Type = CfprManagedObjectDn
_CfprTrigLocalSchedDn_Object = MibTableColumn
cfprTrigLocalSchedDn = _CfprTrigLocalSchedDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 2),
    _CfprTrigLocalSchedDn_Type()
)
cfprTrigLocalSchedDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedDn.setDescription("Cisco Firepower trig:LocalSched:dn managed object property")
_CfprTrigLocalSchedRn_Type = SnmpAdminString
_CfprTrigLocalSchedRn_Object = MibTableColumn
cfprTrigLocalSchedRn = _CfprTrigLocalSchedRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 3),
    _CfprTrigLocalSchedRn_Type()
)
cfprTrigLocalSchedRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedRn.setDescription("Cisco Firepower trig:LocalSched:rn managed object property")
_CfprTrigLocalSchedAdminState_Type = CfprTrigAdminState
_CfprTrigLocalSchedAdminState_Object = MibTableColumn
cfprTrigLocalSchedAdminState = _CfprTrigLocalSchedAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 4),
    _CfprTrigLocalSchedAdminState_Type()
)
cfprTrigLocalSchedAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedAdminState.setDescription("Cisco Firepower trig:LocalSched:adminState managed object property")
_CfprTrigLocalSchedDescr_Type = SnmpAdminString
_CfprTrigLocalSchedDescr_Object = MibTableColumn
cfprTrigLocalSchedDescr = _CfprTrigLocalSchedDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 5),
    _CfprTrigLocalSchedDescr_Type()
)
cfprTrigLocalSchedDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedDescr.setDescription("Cisco Firepower trig:LocalSched:descr managed object property")
_CfprTrigLocalSchedFlgInitialActive_Type = TruthValue
_CfprTrigLocalSchedFlgInitialActive_Object = MibTableColumn
cfprTrigLocalSchedFlgInitialActive = _CfprTrigLocalSchedFlgInitialActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 6),
    _CfprTrigLocalSchedFlgInitialActive_Type()
)
cfprTrigLocalSchedFlgInitialActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedFlgInitialActive.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedFlgInitialActive.setDescription("Cisco Firepower trig:LocalSched:flgInitialActive managed object property")
_CfprTrigLocalSchedIntId_Type = SnmpAdminString
_CfprTrigLocalSchedIntId_Object = MibTableColumn
cfprTrigLocalSchedIntId = _CfprTrigLocalSchedIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 7),
    _CfprTrigLocalSchedIntId_Type()
)
cfprTrigLocalSchedIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedIntId.setDescription("Cisco Firepower trig:LocalSched:intId managed object property")
_CfprTrigLocalSchedName_Type = SnmpAdminString
_CfprTrigLocalSchedName_Object = MibTableColumn
cfprTrigLocalSchedName = _CfprTrigLocalSchedName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 8),
    _CfprTrigLocalSchedName_Type()
)
cfprTrigLocalSchedName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedName.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedName.setDescription("Cisco Firepower trig:LocalSched:name managed object property")
_CfprTrigLocalSchedOperState_Type = CfprTrigOperState
_CfprTrigLocalSchedOperState_Object = MibTableColumn
cfprTrigLocalSchedOperState = _CfprTrigLocalSchedOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 9),
    _CfprTrigLocalSchedOperState_Type()
)
cfprTrigLocalSchedOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedOperState.setDescription("Cisco Firepower trig:LocalSched:operState managed object property")
_CfprTrigLocalSchedPolicyLevel_Type = Gauge32
_CfprTrigLocalSchedPolicyLevel_Object = MibTableColumn
cfprTrigLocalSchedPolicyLevel = _CfprTrigLocalSchedPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 10),
    _CfprTrigLocalSchedPolicyLevel_Type()
)
cfprTrigLocalSchedPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedPolicyLevel.setDescription("Cisco Firepower trig:LocalSched:policyLevel managed object property")
_CfprTrigLocalSchedPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprTrigLocalSchedPolicyOwner_Object = MibTableColumn
cfprTrigLocalSchedPolicyOwner = _CfprTrigLocalSchedPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 4, 1, 11),
    _CfprTrigLocalSchedPolicyOwner_Type()
)
cfprTrigLocalSchedPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigLocalSchedPolicyOwner.setDescription("Cisco Firepower trig:LocalSched:policyOwner managed object property")
_CfprTrigMetaTable_Object = MibTable
cfprTrigMetaTable = _CfprTrigMetaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5)
)
if mibBuilder.loadTexts:
    cfprTrigMetaTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaTable.setDescription("Cisco Firepower trig:Meta managed object table")
_CfprTrigMetaEntry_Object = MibTableRow
cfprTrigMetaEntry = _CfprTrigMetaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1)
)
cfprTrigMetaEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-TRIG-MIB", "cfprTrigMetaInstanceId"),
)
if mibBuilder.loadTexts:
    cfprTrigMetaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaEntry.setDescription("Entry for the cfprTrigMetaTable table.")
_CfprTrigMetaInstanceId_Type = CfprManagedObjectId
_CfprTrigMetaInstanceId_Object = MibTableColumn
cfprTrigMetaInstanceId = _CfprTrigMetaInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 1),
    _CfprTrigMetaInstanceId_Type()
)
cfprTrigMetaInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprTrigMetaInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaInstanceId.setDescription("Instance identifier of the managed object.")
_CfprTrigMetaDn_Type = CfprManagedObjectDn
_CfprTrigMetaDn_Object = MibTableColumn
cfprTrigMetaDn = _CfprTrigMetaDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 2),
    _CfprTrigMetaDn_Type()
)
cfprTrigMetaDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaDn.setDescription("Cisco Firepower trig:Meta:dn managed object property")
_CfprTrigMetaRn_Type = SnmpAdminString
_CfprTrigMetaRn_Object = MibTableColumn
cfprTrigMetaRn = _CfprTrigMetaRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 3),
    _CfprTrigMetaRn_Type()
)
cfprTrigMetaRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaRn.setDescription("Cisco Firepower trig:Meta:rn managed object property")
_CfprTrigMetaAdminState_Type = CfprTrigAdminState
_CfprTrigMetaAdminState_Object = MibTableColumn
cfprTrigMetaAdminState = _CfprTrigMetaAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 4),
    _CfprTrigMetaAdminState_Type()
)
cfprTrigMetaAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaAdminState.setDescription("Cisco Firepower trig:Meta:adminState managed object property")
_CfprTrigMetaDescr_Type = SnmpAdminString
_CfprTrigMetaDescr_Object = MibTableColumn
cfprTrigMetaDescr = _CfprTrigMetaDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 5),
    _CfprTrigMetaDescr_Type()
)
cfprTrigMetaDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaDescr.setDescription("Cisco Firepower trig:Meta:descr managed object property")
_CfprTrigMetaIntId_Type = SnmpAdminString
_CfprTrigMetaIntId_Object = MibTableColumn
cfprTrigMetaIntId = _CfprTrigMetaIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 6),
    _CfprTrigMetaIntId_Type()
)
cfprTrigMetaIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaIntId.setDescription("Cisco Firepower trig:Meta:intId managed object property")
_CfprTrigMetaJobCount_Type = Gauge32
_CfprTrigMetaJobCount_Object = MibTableColumn
cfprTrigMetaJobCount = _CfprTrigMetaJobCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 7),
    _CfprTrigMetaJobCount_Type()
)
cfprTrigMetaJobCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaJobCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaJobCount.setDescription("Cisco Firepower trig:Meta:jobCount managed object property")
_CfprTrigMetaName_Type = SnmpAdminString
_CfprTrigMetaName_Object = MibTableColumn
cfprTrigMetaName = _CfprTrigMetaName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 8),
    _CfprTrigMetaName_Type()
)
cfprTrigMetaName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaName.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaName.setDescription("Cisco Firepower trig:Meta:name managed object property")
_CfprTrigMetaOperState_Type = CfprTrigOperState
_CfprTrigMetaOperState_Object = MibTableColumn
cfprTrigMetaOperState = _CfprTrigMetaOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 9),
    _CfprTrigMetaOperState_Type()
)
cfprTrigMetaOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaOperState.setDescription("Cisco Firepower trig:Meta:operState managed object property")
_CfprTrigMetaPolicyLevel_Type = Gauge32
_CfprTrigMetaPolicyLevel_Object = MibTableColumn
cfprTrigMetaPolicyLevel = _CfprTrigMetaPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 10),
    _CfprTrigMetaPolicyLevel_Type()
)
cfprTrigMetaPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaPolicyLevel.setDescription("Cisco Firepower trig:Meta:policyLevel managed object property")
_CfprTrigMetaPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprTrigMetaPolicyOwner_Object = MibTableColumn
cfprTrigMetaPolicyOwner = _CfprTrigMetaPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 11),
    _CfprTrigMetaPolicyOwner_Type()
)
cfprTrigMetaPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaPolicyOwner.setDescription("Cisco Firepower trig:Meta:policyOwner managed object property")
_CfprTrigMetaSchedName_Type = SnmpAdminString
_CfprTrigMetaSchedName_Object = MibTableColumn
cfprTrigMetaSchedName = _CfprTrigMetaSchedName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 12),
    _CfprTrigMetaSchedName_Type()
)
cfprTrigMetaSchedName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaSchedName.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaSchedName.setDescription("Cisco Firepower trig:Meta:schedName managed object property")
_CfprTrigMetaTrigTime_Type = DateAndTime
_CfprTrigMetaTrigTime_Object = MibTableColumn
cfprTrigMetaTrigTime = _CfprTrigMetaTrigTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 13),
    _CfprTrigMetaTrigTime_Type()
)
cfprTrigMetaTrigTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaTrigTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaTrigTime.setDescription("Cisco Firepower trig:Meta:trigTime managed object property")
_CfprTrigMetaWindowDn_Type = SnmpAdminString
_CfprTrigMetaWindowDn_Object = MibTableColumn
cfprTrigMetaWindowDn = _CfprTrigMetaWindowDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 5, 1, 14),
    _CfprTrigMetaWindowDn_Type()
)
cfprTrigMetaWindowDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigMetaWindowDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigMetaWindowDn.setDescription("Cisco Firepower trig:Meta:windowDn managed object property")
_CfprTrigRecurrWindowTable_Object = MibTable
cfprTrigRecurrWindowTable = _CfprTrigRecurrWindowTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6)
)
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowTable.setDescription("Cisco Firepower trig:RecurrWindow managed object table")
_CfprTrigRecurrWindowEntry_Object = MibTableRow
cfprTrigRecurrWindowEntry = _CfprTrigRecurrWindowEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1)
)
cfprTrigRecurrWindowEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-TRIG-MIB", "cfprTrigRecurrWindowInstanceId"),
)
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowEntry.setDescription("Entry for the cfprTrigRecurrWindowTable table.")
_CfprTrigRecurrWindowInstanceId_Type = CfprManagedObjectId
_CfprTrigRecurrWindowInstanceId_Object = MibTableColumn
cfprTrigRecurrWindowInstanceId = _CfprTrigRecurrWindowInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 1),
    _CfprTrigRecurrWindowInstanceId_Type()
)
cfprTrigRecurrWindowInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowInstanceId.setDescription("Instance identifier of the managed object.")
_CfprTrigRecurrWindowDn_Type = CfprManagedObjectDn
_CfprTrigRecurrWindowDn_Object = MibTableColumn
cfprTrigRecurrWindowDn = _CfprTrigRecurrWindowDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 2),
    _CfprTrigRecurrWindowDn_Type()
)
cfprTrigRecurrWindowDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowDn.setDescription("Cisco Firepower trig:RecurrWindow:dn managed object property")
_CfprTrigRecurrWindowRn_Type = SnmpAdminString
_CfprTrigRecurrWindowRn_Object = MibTableColumn
cfprTrigRecurrWindowRn = _CfprTrigRecurrWindowRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 3),
    _CfprTrigRecurrWindowRn_Type()
)
cfprTrigRecurrWindowRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowRn.setDescription("Cisco Firepower trig:RecurrWindow:rn managed object property")
_CfprTrigRecurrWindowConcurCap_Type = Gauge32
_CfprTrigRecurrWindowConcurCap_Object = MibTableColumn
cfprTrigRecurrWindowConcurCap = _CfprTrigRecurrWindowConcurCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 4),
    _CfprTrigRecurrWindowConcurCap_Type()
)
cfprTrigRecurrWindowConcurCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowConcurCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowConcurCap.setDescription("Cisco Firepower trig:RecurrWindow:concurCap managed object property")
_CfprTrigRecurrWindowDay_Type = CfprTrigDay
_CfprTrigRecurrWindowDay_Object = MibTableColumn
cfprTrigRecurrWindowDay = _CfprTrigRecurrWindowDay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 5),
    _CfprTrigRecurrWindowDay_Type()
)
cfprTrigRecurrWindowDay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowDay.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowDay.setDescription("Cisco Firepower trig:RecurrWindow:day managed object property")
_CfprTrigRecurrWindowHour_Type = Gauge32
_CfprTrigRecurrWindowHour_Object = MibTableColumn
cfprTrigRecurrWindowHour = _CfprTrigRecurrWindowHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 6),
    _CfprTrigRecurrWindowHour_Type()
)
cfprTrigRecurrWindowHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowHour.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowHour.setDescription("Cisco Firepower trig:RecurrWindow:hour managed object property")
_CfprTrigRecurrWindowJobCount_Type = Gauge32
_CfprTrigRecurrWindowJobCount_Object = MibTableColumn
cfprTrigRecurrWindowJobCount = _CfprTrigRecurrWindowJobCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 7),
    _CfprTrigRecurrWindowJobCount_Type()
)
cfprTrigRecurrWindowJobCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowJobCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowJobCount.setDescription("Cisco Firepower trig:RecurrWindow:jobCount managed object property")
_CfprTrigRecurrWindowMinute_Type = Gauge32
_CfprTrigRecurrWindowMinute_Object = MibTableColumn
cfprTrigRecurrWindowMinute = _CfprTrigRecurrWindowMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 8),
    _CfprTrigRecurrWindowMinute_Type()
)
cfprTrigRecurrWindowMinute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowMinute.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowMinute.setDescription("Cisco Firepower trig:RecurrWindow:minute managed object property")
_CfprTrigRecurrWindowName_Type = SnmpAdminString
_CfprTrigRecurrWindowName_Object = MibTableColumn
cfprTrigRecurrWindowName = _CfprTrigRecurrWindowName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 9),
    _CfprTrigRecurrWindowName_Type()
)
cfprTrigRecurrWindowName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowName.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowName.setDescription("Cisco Firepower trig:RecurrWindow:name managed object property")
_CfprTrigRecurrWindowProcBreak_Type = SnmpAdminString
_CfprTrigRecurrWindowProcBreak_Object = MibTableColumn
cfprTrigRecurrWindowProcBreak = _CfprTrigRecurrWindowProcBreak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 10),
    _CfprTrigRecurrWindowProcBreak_Type()
)
cfprTrigRecurrWindowProcBreak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowProcBreak.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowProcBreak.setDescription("Cisco Firepower trig:RecurrWindow:procBreak managed object property")
_CfprTrigRecurrWindowProcCap_Type = Gauge32
_CfprTrigRecurrWindowProcCap_Object = MibTableColumn
cfprTrigRecurrWindowProcCap = _CfprTrigRecurrWindowProcCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 11),
    _CfprTrigRecurrWindowProcCap_Type()
)
cfprTrigRecurrWindowProcCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowProcCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowProcCap.setDescription("Cisco Firepower trig:RecurrWindow:procCap managed object property")
_CfprTrigRecurrWindowTimeCap_Type = SnmpAdminString
_CfprTrigRecurrWindowTimeCap_Object = MibTableColumn
cfprTrigRecurrWindowTimeCap = _CfprTrigRecurrWindowTimeCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 6, 1, 12),
    _CfprTrigRecurrWindowTimeCap_Type()
)
cfprTrigRecurrWindowTimeCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowTimeCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigRecurrWindowTimeCap.setDescription("Cisco Firepower trig:RecurrWindow:timeCap managed object property")
_CfprTrigSchedTable_Object = MibTable
cfprTrigSchedTable = _CfprTrigSchedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7)
)
if mibBuilder.loadTexts:
    cfprTrigSchedTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedTable.setDescription("Cisco Firepower trig:Sched managed object table")
_CfprTrigSchedEntry_Object = MibTableRow
cfprTrigSchedEntry = _CfprTrigSchedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1)
)
cfprTrigSchedEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-TRIG-MIB", "cfprTrigSchedInstanceId"),
)
if mibBuilder.loadTexts:
    cfprTrigSchedEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedEntry.setDescription("Entry for the cfprTrigSchedTable table.")
_CfprTrigSchedInstanceId_Type = CfprManagedObjectId
_CfprTrigSchedInstanceId_Object = MibTableColumn
cfprTrigSchedInstanceId = _CfprTrigSchedInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 1),
    _CfprTrigSchedInstanceId_Type()
)
cfprTrigSchedInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprTrigSchedInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedInstanceId.setDescription("Instance identifier of the managed object.")
_CfprTrigSchedDn_Type = CfprManagedObjectDn
_CfprTrigSchedDn_Object = MibTableColumn
cfprTrigSchedDn = _CfprTrigSchedDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 2),
    _CfprTrigSchedDn_Type()
)
cfprTrigSchedDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedDn.setDescription("Cisco Firepower trig:Sched:dn managed object property")
_CfprTrigSchedRn_Type = SnmpAdminString
_CfprTrigSchedRn_Object = MibTableColumn
cfprTrigSchedRn = _CfprTrigSchedRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 3),
    _CfprTrigSchedRn_Type()
)
cfprTrigSchedRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedRn.setDescription("Cisco Firepower trig:Sched:rn managed object property")
_CfprTrigSchedAdminState_Type = CfprTrigAdminState
_CfprTrigSchedAdminState_Object = MibTableColumn
cfprTrigSchedAdminState = _CfprTrigSchedAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 4),
    _CfprTrigSchedAdminState_Type()
)
cfprTrigSchedAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedAdminState.setDescription("Cisco Firepower trig:Sched:adminState managed object property")
_CfprTrigSchedDescr_Type = SnmpAdminString
_CfprTrigSchedDescr_Object = MibTableColumn
cfprTrigSchedDescr = _CfprTrigSchedDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 5),
    _CfprTrigSchedDescr_Type()
)
cfprTrigSchedDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedDescr.setDescription("Cisco Firepower trig:Sched:descr managed object property")
_CfprTrigSchedFlgInitialActive_Type = TruthValue
_CfprTrigSchedFlgInitialActive_Object = MibTableColumn
cfprTrigSchedFlgInitialActive = _CfprTrigSchedFlgInitialActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 6),
    _CfprTrigSchedFlgInitialActive_Type()
)
cfprTrigSchedFlgInitialActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedFlgInitialActive.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedFlgInitialActive.setDescription("Cisco Firepower trig:Sched:flgInitialActive managed object property")
_CfprTrigSchedIntId_Type = SnmpAdminString
_CfprTrigSchedIntId_Object = MibTableColumn
cfprTrigSchedIntId = _CfprTrigSchedIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 7),
    _CfprTrigSchedIntId_Type()
)
cfprTrigSchedIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedIntId.setDescription("Cisco Firepower trig:Sched:intId managed object property")
_CfprTrigSchedName_Type = SnmpAdminString
_CfprTrigSchedName_Object = MibTableColumn
cfprTrigSchedName = _CfprTrigSchedName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 8),
    _CfprTrigSchedName_Type()
)
cfprTrigSchedName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedName.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedName.setDescription("Cisco Firepower trig:Sched:name managed object property")
_CfprTrigSchedOperState_Type = CfprTrigOperState
_CfprTrigSchedOperState_Object = MibTableColumn
cfprTrigSchedOperState = _CfprTrigSchedOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 9),
    _CfprTrigSchedOperState_Type()
)
cfprTrigSchedOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedOperState.setDescription("Cisco Firepower trig:Sched:operState managed object property")
_CfprTrigSchedPolicyLevel_Type = Gauge32
_CfprTrigSchedPolicyLevel_Object = MibTableColumn
cfprTrigSchedPolicyLevel = _CfprTrigSchedPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 10),
    _CfprTrigSchedPolicyLevel_Type()
)
cfprTrigSchedPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedPolicyLevel.setDescription("Cisco Firepower trig:Sched:policyLevel managed object property")
_CfprTrigSchedPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprTrigSchedPolicyOwner_Object = MibTableColumn
cfprTrigSchedPolicyOwner = _CfprTrigSchedPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 7, 1, 11),
    _CfprTrigSchedPolicyOwner_Type()
)
cfprTrigSchedPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigSchedPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigSchedPolicyOwner.setDescription("Cisco Firepower trig:Sched:policyOwner managed object property")
_CfprTrigTestTable_Object = MibTable
cfprTrigTestTable = _CfprTrigTestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8)
)
if mibBuilder.loadTexts:
    cfprTrigTestTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestTable.setDescription("Cisco Firepower trig:Test managed object table")
_CfprTrigTestEntry_Object = MibTableRow
cfprTrigTestEntry = _CfprTrigTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1)
)
cfprTrigTestEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-TRIG-MIB", "cfprTrigTestInstanceId"),
)
if mibBuilder.loadTexts:
    cfprTrigTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestEntry.setDescription("Entry for the cfprTrigTestTable table.")
_CfprTrigTestInstanceId_Type = CfprManagedObjectId
_CfprTrigTestInstanceId_Object = MibTableColumn
cfprTrigTestInstanceId = _CfprTrigTestInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 1),
    _CfprTrigTestInstanceId_Type()
)
cfprTrigTestInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprTrigTestInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestInstanceId.setDescription("Instance identifier of the managed object.")
_CfprTrigTestDn_Type = CfprManagedObjectDn
_CfprTrigTestDn_Object = MibTableColumn
cfprTrigTestDn = _CfprTrigTestDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 2),
    _CfprTrigTestDn_Type()
)
cfprTrigTestDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestDn.setDescription("Cisco Firepower trig:Test:dn managed object property")
_CfprTrigTestRn_Type = SnmpAdminString
_CfprTrigTestRn_Object = MibTableColumn
cfprTrigTestRn = _CfprTrigTestRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 3),
    _CfprTrigTestRn_Type()
)
cfprTrigTestRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestRn.setDescription("Cisco Firepower trig:Test:rn managed object property")
_CfprTrigTestAdminState_Type = CfprTrigAdminState
_CfprTrigTestAdminState_Object = MibTableColumn
cfprTrigTestAdminState = _CfprTrigTestAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 4),
    _CfprTrigTestAdminState_Type()
)
cfprTrigTestAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestAdminState.setDescription("Cisco Firepower trig:Test:adminState managed object property")
_CfprTrigTestAutoDelete_Type = TruthValue
_CfprTrigTestAutoDelete_Object = MibTableColumn
cfprTrigTestAutoDelete = _CfprTrigTestAutoDelete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 5),
    _CfprTrigTestAutoDelete_Type()
)
cfprTrigTestAutoDelete.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestAutoDelete.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestAutoDelete.setDescription("Cisco Firepower trig:Test:autoDelete managed object property")
_CfprTrigTestCreationDate_Type = DateAndTime
_CfprTrigTestCreationDate_Object = MibTableColumn
cfprTrigTestCreationDate = _CfprTrigTestCreationDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 6),
    _CfprTrigTestCreationDate_Type()
)
cfprTrigTestCreationDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestCreationDate.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestCreationDate.setDescription("Cisco Firepower trig:Test:creationDate managed object property")
_CfprTrigTestDescr_Type = SnmpAdminString
_CfprTrigTestDescr_Object = MibTableColumn
cfprTrigTestDescr = _CfprTrigTestDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 7),
    _CfprTrigTestDescr_Type()
)
cfprTrigTestDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestDescr.setDescription("Cisco Firepower trig:Test:descr managed object property")
_CfprTrigTestIgnoreCap_Type = TruthValue
_CfprTrigTestIgnoreCap_Object = MibTableColumn
cfprTrigTestIgnoreCap = _CfprTrigTestIgnoreCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 8),
    _CfprTrigTestIgnoreCap_Type()
)
cfprTrigTestIgnoreCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestIgnoreCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestIgnoreCap.setDescription("Cisco Firepower trig:Test:ignoreCap managed object property")
_CfprTrigTestIntId_Type = SnmpAdminString
_CfprTrigTestIntId_Object = MibTableColumn
cfprTrigTestIntId = _CfprTrigTestIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 9),
    _CfprTrigTestIntId_Type()
)
cfprTrigTestIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestIntId.setDescription("Cisco Firepower trig:Test:intId managed object property")
_CfprTrigTestName_Type = SnmpAdminString
_CfprTrigTestName_Object = MibTableColumn
cfprTrigTestName = _CfprTrigTestName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 10),
    _CfprTrigTestName_Type()
)
cfprTrigTestName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestName.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestName.setDescription("Cisco Firepower trig:Test:name managed object property")
_CfprTrigTestOperScheduler_Type = SnmpAdminString
_CfprTrigTestOperScheduler_Object = MibTableColumn
cfprTrigTestOperScheduler = _CfprTrigTestOperScheduler_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 11),
    _CfprTrigTestOperScheduler_Type()
)
cfprTrigTestOperScheduler.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestOperScheduler.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestOperScheduler.setDescription("Cisco Firepower trig:Test:operScheduler managed object property")
_CfprTrigTestOperState_Type = CfprTrigTrigOperState
_CfprTrigTestOperState_Object = MibTableColumn
cfprTrigTestOperState = _CfprTrigTestOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 12),
    _CfprTrigTestOperState_Type()
)
cfprTrigTestOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestOperState.setDescription("Cisco Firepower trig:Test:operState managed object property")
_CfprTrigTestPolicyLevel_Type = Gauge32
_CfprTrigTestPolicyLevel_Object = MibTableColumn
cfprTrigTestPolicyLevel = _CfprTrigTestPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 13),
    _CfprTrigTestPolicyLevel_Type()
)
cfprTrigTestPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestPolicyLevel.setDescription("Cisco Firepower trig:Test:policyLevel managed object property")
_CfprTrigTestPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprTrigTestPolicyOwner_Object = MibTableColumn
cfprTrigTestPolicyOwner = _CfprTrigTestPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 14),
    _CfprTrigTestPolicyOwner_Type()
)
cfprTrigTestPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestPolicyOwner.setDescription("Cisco Firepower trig:Test:policyOwner managed object property")
_CfprTrigTestScheduler_Type = SnmpAdminString
_CfprTrigTestScheduler_Object = MibTableColumn
cfprTrigTestScheduler = _CfprTrigTestScheduler_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 8, 1, 15),
    _CfprTrigTestScheduler_Type()
)
cfprTrigTestScheduler.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTestScheduler.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTestScheduler.setDescription("Cisco Firepower trig:Test:scheduler managed object property")
_CfprTrigTriggeredTable_Object = MibTable
cfprTrigTriggeredTable = _CfprTrigTriggeredTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9)
)
if mibBuilder.loadTexts:
    cfprTrigTriggeredTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredTable.setDescription("Cisco Firepower trig:Triggered managed object table")
_CfprTrigTriggeredEntry_Object = MibTableRow
cfprTrigTriggeredEntry = _CfprTrigTriggeredEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9, 1)
)
cfprTrigTriggeredEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-TRIG-MIB", "cfprTrigTriggeredInstanceId"),
)
if mibBuilder.loadTexts:
    cfprTrigTriggeredEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredEntry.setDescription("Entry for the cfprTrigTriggeredTable table.")
_CfprTrigTriggeredInstanceId_Type = CfprManagedObjectId
_CfprTrigTriggeredInstanceId_Object = MibTableColumn
cfprTrigTriggeredInstanceId = _CfprTrigTriggeredInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9, 1, 1),
    _CfprTrigTriggeredInstanceId_Type()
)
cfprTrigTriggeredInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprTrigTriggeredInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredInstanceId.setDescription("Instance identifier of the managed object.")
_CfprTrigTriggeredDn_Type = CfprManagedObjectDn
_CfprTrigTriggeredDn_Object = MibTableColumn
cfprTrigTriggeredDn = _CfprTrigTriggeredDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9, 1, 2),
    _CfprTrigTriggeredDn_Type()
)
cfprTrigTriggeredDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTriggeredDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredDn.setDescription("Cisco Firepower trig:Triggered:dn managed object property")
_CfprTrigTriggeredRn_Type = SnmpAdminString
_CfprTrigTriggeredRn_Object = MibTableColumn
cfprTrigTriggeredRn = _CfprTrigTriggeredRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9, 1, 3),
    _CfprTrigTriggeredRn_Type()
)
cfprTrigTriggeredRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTriggeredRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredRn.setDescription("Cisco Firepower trig:Triggered:rn managed object property")
_CfprTrigTriggeredJobCount_Type = Gauge32
_CfprTrigTriggeredJobCount_Object = MibTableColumn
cfprTrigTriggeredJobCount = _CfprTrigTriggeredJobCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9, 1, 4),
    _CfprTrigTriggeredJobCount_Type()
)
cfprTrigTriggeredJobCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTriggeredJobCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredJobCount.setDescription("Cisco Firepower trig:Triggered:jobCount managed object property")
_CfprTrigTriggeredOperState_Type = CfprTrigTriggeredState
_CfprTrigTriggeredOperState_Object = MibTableColumn
cfprTrigTriggeredOperState = _CfprTrigTriggeredOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9, 1, 5),
    _CfprTrigTriggeredOperState_Type()
)
cfprTrigTriggeredOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTriggeredOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredOperState.setDescription("Cisco Firepower trig:Triggered:operState managed object property")
_CfprTrigTriggeredOrder_Type = Gauge32
_CfprTrigTriggeredOrder_Object = MibTableColumn
cfprTrigTriggeredOrder = _CfprTrigTriggeredOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9, 1, 6),
    _CfprTrigTriggeredOrder_Type()
)
cfprTrigTriggeredOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTriggeredOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredOrder.setDescription("Cisco Firepower trig:Triggered:order managed object property")
_CfprTrigTriggeredTrDn_Type = SnmpAdminString
_CfprTrigTriggeredTrDn_Object = MibTableColumn
cfprTrigTriggeredTrDn = _CfprTrigTriggeredTrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9, 1, 7),
    _CfprTrigTriggeredTrDn_Type()
)
cfprTrigTriggeredTrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTriggeredTrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredTrDn.setDescription("Cisco Firepower trig:Triggered:trDn managed object property")
_CfprTrigTriggeredTrId_Type = Gauge32
_CfprTrigTriggeredTrId_Object = MibTableColumn
cfprTrigTriggeredTrId = _CfprTrigTriggeredTrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 79, 9, 1, 8),
    _CfprTrigTriggeredTrId_Type()
)
cfprTrigTriggeredTrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprTrigTriggeredTrId.setStatus("current")
if mibBuilder.loadTexts:
    cfprTrigTriggeredTrId.setDescription("Cisco Firepower trig:Triggered:trId managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-TRIG-MIB",
    **{"cfprTrigObjects": cfprTrigObjects,
       "cfprTrigAbsWindowTable": cfprTrigAbsWindowTable,
       "cfprTrigAbsWindowEntry": cfprTrigAbsWindowEntry,
       "cfprTrigAbsWindowInstanceId": cfprTrigAbsWindowInstanceId,
       "cfprTrigAbsWindowDn": cfprTrigAbsWindowDn,
       "cfprTrigAbsWindowRn": cfprTrigAbsWindowRn,
       "cfprTrigAbsWindowConcurCap": cfprTrigAbsWindowConcurCap,
       "cfprTrigAbsWindowDate": cfprTrigAbsWindowDate,
       "cfprTrigAbsWindowJobCount": cfprTrigAbsWindowJobCount,
       "cfprTrigAbsWindowName": cfprTrigAbsWindowName,
       "cfprTrigAbsWindowProcBreak": cfprTrigAbsWindowProcBreak,
       "cfprTrigAbsWindowProcCap": cfprTrigAbsWindowProcCap,
       "cfprTrigAbsWindowTimeCap": cfprTrigAbsWindowTimeCap,
       "cfprTrigAbsWindowStart": cfprTrigAbsWindowStart,
       "cfprTrigClientTokenTable": cfprTrigClientTokenTable,
       "cfprTrigClientTokenEntry": cfprTrigClientTokenEntry,
       "cfprTrigClientTokenInstanceId": cfprTrigClientTokenInstanceId,
       "cfprTrigClientTokenDn": cfprTrigClientTokenDn,
       "cfprTrigClientTokenRn": cfprTrigClientTokenRn,
       "cfprTrigClientTokenActivityTs": cfprTrigClientTokenActivityTs,
       "cfprTrigClientTokenId": cfprTrigClientTokenId,
       "cfprTrigClientTokenOperState": cfprTrigClientTokenOperState,
       "cfprTrigLocalAbsWindowTable": cfprTrigLocalAbsWindowTable,
       "cfprTrigLocalAbsWindowEntry": cfprTrigLocalAbsWindowEntry,
       "cfprTrigLocalAbsWindowInstanceId": cfprTrigLocalAbsWindowInstanceId,
       "cfprTrigLocalAbsWindowDn": cfprTrigLocalAbsWindowDn,
       "cfprTrigLocalAbsWindowRn": cfprTrigLocalAbsWindowRn,
       "cfprTrigLocalAbsWindowConcurCap": cfprTrigLocalAbsWindowConcurCap,
       "cfprTrigLocalAbsWindowDate": cfprTrigLocalAbsWindowDate,
       "cfprTrigLocalAbsWindowJobCount": cfprTrigLocalAbsWindowJobCount,
       "cfprTrigLocalAbsWindowName": cfprTrigLocalAbsWindowName,
       "cfprTrigLocalAbsWindowProcBreak": cfprTrigLocalAbsWindowProcBreak,
       "cfprTrigLocalAbsWindowProcCap": cfprTrigLocalAbsWindowProcCap,
       "cfprTrigLocalAbsWindowTimeCap": cfprTrigLocalAbsWindowTimeCap,
       "cfprTrigLocalAbsWindowStart": cfprTrigLocalAbsWindowStart,
       "cfprTrigLocalSchedTable": cfprTrigLocalSchedTable,
       "cfprTrigLocalSchedEntry": cfprTrigLocalSchedEntry,
       "cfprTrigLocalSchedInstanceId": cfprTrigLocalSchedInstanceId,
       "cfprTrigLocalSchedDn": cfprTrigLocalSchedDn,
       "cfprTrigLocalSchedRn": cfprTrigLocalSchedRn,
       "cfprTrigLocalSchedAdminState": cfprTrigLocalSchedAdminState,
       "cfprTrigLocalSchedDescr": cfprTrigLocalSchedDescr,
       "cfprTrigLocalSchedFlgInitialActive": cfprTrigLocalSchedFlgInitialActive,
       "cfprTrigLocalSchedIntId": cfprTrigLocalSchedIntId,
       "cfprTrigLocalSchedName": cfprTrigLocalSchedName,
       "cfprTrigLocalSchedOperState": cfprTrigLocalSchedOperState,
       "cfprTrigLocalSchedPolicyLevel": cfprTrigLocalSchedPolicyLevel,
       "cfprTrigLocalSchedPolicyOwner": cfprTrigLocalSchedPolicyOwner,
       "cfprTrigMetaTable": cfprTrigMetaTable,
       "cfprTrigMetaEntry": cfprTrigMetaEntry,
       "cfprTrigMetaInstanceId": cfprTrigMetaInstanceId,
       "cfprTrigMetaDn": cfprTrigMetaDn,
       "cfprTrigMetaRn": cfprTrigMetaRn,
       "cfprTrigMetaAdminState": cfprTrigMetaAdminState,
       "cfprTrigMetaDescr": cfprTrigMetaDescr,
       "cfprTrigMetaIntId": cfprTrigMetaIntId,
       "cfprTrigMetaJobCount": cfprTrigMetaJobCount,
       "cfprTrigMetaName": cfprTrigMetaName,
       "cfprTrigMetaOperState": cfprTrigMetaOperState,
       "cfprTrigMetaPolicyLevel": cfprTrigMetaPolicyLevel,
       "cfprTrigMetaPolicyOwner": cfprTrigMetaPolicyOwner,
       "cfprTrigMetaSchedName": cfprTrigMetaSchedName,
       "cfprTrigMetaTrigTime": cfprTrigMetaTrigTime,
       "cfprTrigMetaWindowDn": cfprTrigMetaWindowDn,
       "cfprTrigRecurrWindowTable": cfprTrigRecurrWindowTable,
       "cfprTrigRecurrWindowEntry": cfprTrigRecurrWindowEntry,
       "cfprTrigRecurrWindowInstanceId": cfprTrigRecurrWindowInstanceId,
       "cfprTrigRecurrWindowDn": cfprTrigRecurrWindowDn,
       "cfprTrigRecurrWindowRn": cfprTrigRecurrWindowRn,
       "cfprTrigRecurrWindowConcurCap": cfprTrigRecurrWindowConcurCap,
       "cfprTrigRecurrWindowDay": cfprTrigRecurrWindowDay,
       "cfprTrigRecurrWindowHour": cfprTrigRecurrWindowHour,
       "cfprTrigRecurrWindowJobCount": cfprTrigRecurrWindowJobCount,
       "cfprTrigRecurrWindowMinute": cfprTrigRecurrWindowMinute,
       "cfprTrigRecurrWindowName": cfprTrigRecurrWindowName,
       "cfprTrigRecurrWindowProcBreak": cfprTrigRecurrWindowProcBreak,
       "cfprTrigRecurrWindowProcCap": cfprTrigRecurrWindowProcCap,
       "cfprTrigRecurrWindowTimeCap": cfprTrigRecurrWindowTimeCap,
       "cfprTrigSchedTable": cfprTrigSchedTable,
       "cfprTrigSchedEntry": cfprTrigSchedEntry,
       "cfprTrigSchedInstanceId": cfprTrigSchedInstanceId,
       "cfprTrigSchedDn": cfprTrigSchedDn,
       "cfprTrigSchedRn": cfprTrigSchedRn,
       "cfprTrigSchedAdminState": cfprTrigSchedAdminState,
       "cfprTrigSchedDescr": cfprTrigSchedDescr,
       "cfprTrigSchedFlgInitialActive": cfprTrigSchedFlgInitialActive,
       "cfprTrigSchedIntId": cfprTrigSchedIntId,
       "cfprTrigSchedName": cfprTrigSchedName,
       "cfprTrigSchedOperState": cfprTrigSchedOperState,
       "cfprTrigSchedPolicyLevel": cfprTrigSchedPolicyLevel,
       "cfprTrigSchedPolicyOwner": cfprTrigSchedPolicyOwner,
       "cfprTrigTestTable": cfprTrigTestTable,
       "cfprTrigTestEntry": cfprTrigTestEntry,
       "cfprTrigTestInstanceId": cfprTrigTestInstanceId,
       "cfprTrigTestDn": cfprTrigTestDn,
       "cfprTrigTestRn": cfprTrigTestRn,
       "cfprTrigTestAdminState": cfprTrigTestAdminState,
       "cfprTrigTestAutoDelete": cfprTrigTestAutoDelete,
       "cfprTrigTestCreationDate": cfprTrigTestCreationDate,
       "cfprTrigTestDescr": cfprTrigTestDescr,
       "cfprTrigTestIgnoreCap": cfprTrigTestIgnoreCap,
       "cfprTrigTestIntId": cfprTrigTestIntId,
       "cfprTrigTestName": cfprTrigTestName,
       "cfprTrigTestOperScheduler": cfprTrigTestOperScheduler,
       "cfprTrigTestOperState": cfprTrigTestOperState,
       "cfprTrigTestPolicyLevel": cfprTrigTestPolicyLevel,
       "cfprTrigTestPolicyOwner": cfprTrigTestPolicyOwner,
       "cfprTrigTestScheduler": cfprTrigTestScheduler,
       "cfprTrigTriggeredTable": cfprTrigTriggeredTable,
       "cfprTrigTriggeredEntry": cfprTrigTriggeredEntry,
       "cfprTrigTriggeredInstanceId": cfprTrigTriggeredInstanceId,
       "cfprTrigTriggeredDn": cfprTrigTriggeredDn,
       "cfprTrigTriggeredRn": cfprTrigTriggeredRn,
       "cfprTrigTriggeredJobCount": cfprTrigTriggeredJobCount,
       "cfprTrigTriggeredOperState": cfprTrigTriggeredOperState,
       "cfprTrigTriggeredOrder": cfprTrigTriggeredOrder,
       "cfprTrigTriggeredTrDn": cfprTrigTriggeredTrDn,
       "cfprTrigTriggeredTrId": cfprTrigTriggeredTrId}
)
