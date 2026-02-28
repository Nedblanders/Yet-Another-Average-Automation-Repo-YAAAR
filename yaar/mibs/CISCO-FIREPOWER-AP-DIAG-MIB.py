# SNMP MIB module (CISCO-FIREPOWER-AP-DIAG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-DIAG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:19:52 2026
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

(CfprApManagedObjectDn,
 CfprApManagedObjectId,
 ciscoFirepowerApMIBObjects) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-MIB",
    "CfprApManagedObjectDn",
    "CfprApManagedObjectId",
    "ciscoFirepowerApMIBObjects")

(CfprApDiagAdminState,
 CfprApDiagBladeTestType,
 CfprApDiagFailureAction,
 CfprApDiagNetworkTestType,
 CfprApDiagSrvCtrlType,
 CfprApDiagStatus,
 CfprApDiagStatusIssues,
 CfprApDiagSuccessAction,
 CfprApDiagTestOrder,
 CfprApNetworkSwitchId,
 CfprApPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApDiagAdminState",
    "CfprApDiagBladeTestType",
    "CfprApDiagFailureAction",
    "CfprApDiagNetworkTestType",
    "CfprApDiagSrvCtrlType",
    "CfprApDiagStatus",
    "CfprApDiagStatusIssues",
    "CfprApDiagSuccessAction",
    "CfprApDiagTestOrder",
    "CfprApNetworkSwitchId",
    "CfprApPolicyPolicyOwner")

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

cfprApDiagObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16)
)
if mibBuilder.loadTexts:
    cfprApDiagObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApDiagObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApDiagObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApDiagObjects.setDescription("MIB representation of the Cisco Firepower DIAG management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApDiagBladeTestTable_Object = MibTable
cfprApDiagBladeTestTable = _CfprApDiagBladeTestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 1)
)
if mibBuilder.loadTexts:
    cfprApDiagBladeTestTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestTable.setDescription("Cisco Firepower diag:BladeTest managed object table")
_CfprApDiagBladeTestEntry_Object = MibTableRow
cfprApDiagBladeTestEntry = _CfprApDiagBladeTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 1, 1)
)
cfprApDiagBladeTestEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-DIAG-MIB", "cfprApDiagBladeTestInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApDiagBladeTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestEntry.setDescription("Entry for the cfprApDiagBladeTestTable table.")
_CfprApDiagBladeTestInstanceId_Type = CfprApManagedObjectId
_CfprApDiagBladeTestInstanceId_Object = MibTableColumn
cfprApDiagBladeTestInstanceId = _CfprApDiagBladeTestInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 1, 1, 1),
    _CfprApDiagBladeTestInstanceId_Type()
)
cfprApDiagBladeTestInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApDiagBladeTestDn_Type = CfprApManagedObjectDn
_CfprApDiagBladeTestDn_Object = MibTableColumn
cfprApDiagBladeTestDn = _CfprApDiagBladeTestDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 1, 1, 2),
    _CfprApDiagBladeTestDn_Type()
)
cfprApDiagBladeTestDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestDn.setDescription("Cisco Firepower diag:BladeTest:dn managed object property")
_CfprApDiagBladeTestRn_Type = SnmpAdminString
_CfprApDiagBladeTestRn_Object = MibTableColumn
cfprApDiagBladeTestRn = _CfprApDiagBladeTestRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 1, 1, 3),
    _CfprApDiagBladeTestRn_Type()
)
cfprApDiagBladeTestRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestRn.setDescription("Cisco Firepower diag:BladeTest:rn managed object property")
_CfprApDiagBladeTestLength_Type = Gauge32
_CfprApDiagBladeTestLength_Object = MibTableColumn
cfprApDiagBladeTestLength = _CfprApDiagBladeTestLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 1, 1, 4),
    _CfprApDiagBladeTestLength_Type()
)
cfprApDiagBladeTestLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestLength.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestLength.setDescription("Cisco Firepower diag:BladeTest:length managed object property")
_CfprApDiagBladeTestOrder_Type = CfprApDiagTestOrder
_CfprApDiagBladeTestOrder_Object = MibTableColumn
cfprApDiagBladeTestOrder = _CfprApDiagBladeTestOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 1, 1, 5),
    _CfprApDiagBladeTestOrder_Type()
)
cfprApDiagBladeTestOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestOrder.setDescription("Cisco Firepower diag:BladeTest:order managed object property")
_CfprApDiagBladeTestType_Type = CfprApDiagBladeTestType
_CfprApDiagBladeTestType_Object = MibTableColumn
cfprApDiagBladeTestType = _CfprApDiagBladeTestType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 1, 1, 6),
    _CfprApDiagBladeTestType_Type()
)
cfprApDiagBladeTestType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagBladeTestType.setDescription("Cisco Firepower diag:BladeTest:type managed object property")
_CfprApDiagNetworkTestTable_Object = MibTable
cfprApDiagNetworkTestTable = _CfprApDiagNetworkTestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 2)
)
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestTable.setDescription("Cisco Firepower diag:NetworkTest managed object table")
_CfprApDiagNetworkTestEntry_Object = MibTableRow
cfprApDiagNetworkTestEntry = _CfprApDiagNetworkTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 2, 1)
)
cfprApDiagNetworkTestEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-DIAG-MIB", "cfprApDiagNetworkTestInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestEntry.setDescription("Entry for the cfprApDiagNetworkTestTable table.")
_CfprApDiagNetworkTestInstanceId_Type = CfprApManagedObjectId
_CfprApDiagNetworkTestInstanceId_Object = MibTableColumn
cfprApDiagNetworkTestInstanceId = _CfprApDiagNetworkTestInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 2, 1, 1),
    _CfprApDiagNetworkTestInstanceId_Type()
)
cfprApDiagNetworkTestInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApDiagNetworkTestDn_Type = CfprApManagedObjectDn
_CfprApDiagNetworkTestDn_Object = MibTableColumn
cfprApDiagNetworkTestDn = _CfprApDiagNetworkTestDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 2, 1, 2),
    _CfprApDiagNetworkTestDn_Type()
)
cfprApDiagNetworkTestDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestDn.setDescription("Cisco Firepower diag:NetworkTest:dn managed object property")
_CfprApDiagNetworkTestRn_Type = SnmpAdminString
_CfprApDiagNetworkTestRn_Object = MibTableColumn
cfprApDiagNetworkTestRn = _CfprApDiagNetworkTestRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 2, 1, 3),
    _CfprApDiagNetworkTestRn_Type()
)
cfprApDiagNetworkTestRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestRn.setDescription("Cisco Firepower diag:NetworkTest:rn managed object property")
_CfprApDiagNetworkTestLength_Type = Gauge32
_CfprApDiagNetworkTestLength_Object = MibTableColumn
cfprApDiagNetworkTestLength = _CfprApDiagNetworkTestLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 2, 1, 4),
    _CfprApDiagNetworkTestLength_Type()
)
cfprApDiagNetworkTestLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestLength.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestLength.setDescription("Cisco Firepower diag:NetworkTest:length managed object property")
_CfprApDiagNetworkTestOrder_Type = CfprApDiagTestOrder
_CfprApDiagNetworkTestOrder_Object = MibTableColumn
cfprApDiagNetworkTestOrder = _CfprApDiagNetworkTestOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 2, 1, 5),
    _CfprApDiagNetworkTestOrder_Type()
)
cfprApDiagNetworkTestOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestOrder.setDescription("Cisco Firepower diag:NetworkTest:order managed object property")
_CfprApDiagNetworkTestSwitchId_Type = CfprApNetworkSwitchId
_CfprApDiagNetworkTestSwitchId_Object = MibTableColumn
cfprApDiagNetworkTestSwitchId = _CfprApDiagNetworkTestSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 2, 1, 6),
    _CfprApDiagNetworkTestSwitchId_Type()
)
cfprApDiagNetworkTestSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestSwitchId.setDescription("Cisco Firepower diag:NetworkTest:switchId managed object property")
_CfprApDiagNetworkTestType_Type = CfprApDiagNetworkTestType
_CfprApDiagNetworkTestType_Object = MibTableColumn
cfprApDiagNetworkTestType = _CfprApDiagNetworkTestType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 2, 1, 7),
    _CfprApDiagNetworkTestType_Type()
)
cfprApDiagNetworkTestType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagNetworkTestType.setDescription("Cisco Firepower diag:NetworkTest:type managed object property")
_CfprApDiagRsltTable_Object = MibTable
cfprApDiagRsltTable = _CfprApDiagRsltTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3)
)
if mibBuilder.loadTexts:
    cfprApDiagRsltTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltTable.setDescription("Cisco Firepower diag:Rslt managed object table")
_CfprApDiagRsltEntry_Object = MibTableRow
cfprApDiagRsltEntry = _CfprApDiagRsltEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1)
)
cfprApDiagRsltEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-DIAG-MIB", "cfprApDiagRsltInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApDiagRsltEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltEntry.setDescription("Entry for the cfprApDiagRsltTable table.")
_CfprApDiagRsltInstanceId_Type = CfprApManagedObjectId
_CfprApDiagRsltInstanceId_Object = MibTableColumn
cfprApDiagRsltInstanceId = _CfprApDiagRsltInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1, 1),
    _CfprApDiagRsltInstanceId_Type()
)
cfprApDiagRsltInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApDiagRsltInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApDiagRsltDn_Type = CfprApManagedObjectDn
_CfprApDiagRsltDn_Object = MibTableColumn
cfprApDiagRsltDn = _CfprApDiagRsltDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1, 2),
    _CfprApDiagRsltDn_Type()
)
cfprApDiagRsltDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRsltDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltDn.setDescription("Cisco Firepower diag:Rslt:dn managed object property")
_CfprApDiagRsltRn_Type = SnmpAdminString
_CfprApDiagRsltRn_Object = MibTableColumn
cfprApDiagRsltRn = _CfprApDiagRsltRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1, 3),
    _CfprApDiagRsltRn_Type()
)
cfprApDiagRsltRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRsltRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltRn.setDescription("Cisco Firepower diag:Rslt:rn managed object property")
_CfprApDiagRsltDescr_Type = SnmpAdminString
_CfprApDiagRsltDescr_Object = MibTableColumn
cfprApDiagRsltDescr = _CfprApDiagRsltDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1, 4),
    _CfprApDiagRsltDescr_Type()
)
cfprApDiagRsltDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRsltDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltDescr.setDescription("Cisco Firepower diag:Rslt:descr managed object property")
_CfprApDiagRsltEndTs_Type = DateAndTime
_CfprApDiagRsltEndTs_Object = MibTableColumn
cfprApDiagRsltEndTs = _CfprApDiagRsltEndTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1, 5),
    _CfprApDiagRsltEndTs_Type()
)
cfprApDiagRsltEndTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRsltEndTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltEndTs.setDescription("Cisco Firepower diag:Rslt:endTs managed object property")
_CfprApDiagRsltId_Type = Gauge32
_CfprApDiagRsltId_Object = MibTableColumn
cfprApDiagRsltId = _CfprApDiagRsltId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1, 6),
    _CfprApDiagRsltId_Type()
)
cfprApDiagRsltId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRsltId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltId.setDescription("Cisco Firepower diag:Rslt:id managed object property")
_CfprApDiagRsltResult_Type = Gauge32
_CfprApDiagRsltResult_Object = MibTableColumn
cfprApDiagRsltResult = _CfprApDiagRsltResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1, 7),
    _CfprApDiagRsltResult_Type()
)
cfprApDiagRsltResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRsltResult.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltResult.setDescription("Cisco Firepower diag:Rslt:result managed object property")
_CfprApDiagRsltRsltStatus_Type = CfprApDiagStatus
_CfprApDiagRsltRsltStatus_Object = MibTableColumn
cfprApDiagRsltRsltStatus = _CfprApDiagRsltRsltStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1, 8),
    _CfprApDiagRsltRsltStatus_Type()
)
cfprApDiagRsltRsltStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRsltRsltStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltRsltStatus.setDescription("Cisco Firepower diag:Rslt:rsltStatus managed object property")
_CfprApDiagRsltStartTs_Type = DateAndTime
_CfprApDiagRsltStartTs_Object = MibTableColumn
cfprApDiagRsltStartTs = _CfprApDiagRsltStartTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 3, 1, 9),
    _CfprApDiagRsltStartTs_Type()
)
cfprApDiagRsltStartTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRsltStartTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRsltStartTs.setDescription("Cisco Firepower diag:Rslt:startTs managed object property")
_CfprApDiagRunPolicyTable_Object = MibTable
cfprApDiagRunPolicyTable = _CfprApDiagRunPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4)
)
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyTable.setDescription("Cisco Firepower diag:RunPolicy managed object table")
_CfprApDiagRunPolicyEntry_Object = MibTableRow
cfprApDiagRunPolicyEntry = _CfprApDiagRunPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1)
)
cfprApDiagRunPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-DIAG-MIB", "cfprApDiagRunPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyEntry.setDescription("Entry for the cfprApDiagRunPolicyTable table.")
_CfprApDiagRunPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApDiagRunPolicyInstanceId_Object = MibTableColumn
cfprApDiagRunPolicyInstanceId = _CfprApDiagRunPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 1),
    _CfprApDiagRunPolicyInstanceId_Type()
)
cfprApDiagRunPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApDiagRunPolicyDn_Type = CfprApManagedObjectDn
_CfprApDiagRunPolicyDn_Object = MibTableColumn
cfprApDiagRunPolicyDn = _CfprApDiagRunPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 2),
    _CfprApDiagRunPolicyDn_Type()
)
cfprApDiagRunPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyDn.setDescription("Cisco Firepower diag:RunPolicy:dn managed object property")
_CfprApDiagRunPolicyRn_Type = SnmpAdminString
_CfprApDiagRunPolicyRn_Object = MibTableColumn
cfprApDiagRunPolicyRn = _CfprApDiagRunPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 3),
    _CfprApDiagRunPolicyRn_Type()
)
cfprApDiagRunPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyRn.setDescription("Cisco Firepower diag:RunPolicy:rn managed object property")
_CfprApDiagRunPolicyDescr_Type = SnmpAdminString
_CfprApDiagRunPolicyDescr_Object = MibTableColumn
cfprApDiagRunPolicyDescr = _CfprApDiagRunPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 4),
    _CfprApDiagRunPolicyDescr_Type()
)
cfprApDiagRunPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyDescr.setDescription("Cisco Firepower diag:RunPolicy:descr managed object property")
_CfprApDiagRunPolicyFailureAction_Type = CfprApDiagFailureAction
_CfprApDiagRunPolicyFailureAction_Object = MibTableColumn
cfprApDiagRunPolicyFailureAction = _CfprApDiagRunPolicyFailureAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 5),
    _CfprApDiagRunPolicyFailureAction_Type()
)
cfprApDiagRunPolicyFailureAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyFailureAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyFailureAction.setDescription("Cisco Firepower diag:RunPolicy:failureAction managed object property")
_CfprApDiagRunPolicyIntId_Type = SnmpAdminString
_CfprApDiagRunPolicyIntId_Object = MibTableColumn
cfprApDiagRunPolicyIntId = _CfprApDiagRunPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 6),
    _CfprApDiagRunPolicyIntId_Type()
)
cfprApDiagRunPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyIntId.setDescription("Cisco Firepower diag:RunPolicy:intId managed object property")
_CfprApDiagRunPolicyName_Type = SnmpAdminString
_CfprApDiagRunPolicyName_Object = MibTableColumn
cfprApDiagRunPolicyName = _CfprApDiagRunPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 7),
    _CfprApDiagRunPolicyName_Type()
)
cfprApDiagRunPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyName.setDescription("Cisco Firepower diag:RunPolicy:name managed object property")
_CfprApDiagRunPolicyPolicyLevel_Type = Gauge32
_CfprApDiagRunPolicyPolicyLevel_Object = MibTableColumn
cfprApDiagRunPolicyPolicyLevel = _CfprApDiagRunPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 8),
    _CfprApDiagRunPolicyPolicyLevel_Type()
)
cfprApDiagRunPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyPolicyLevel.setDescription("Cisco Firepower diag:RunPolicy:policyLevel managed object property")
_CfprApDiagRunPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApDiagRunPolicyPolicyOwner_Object = MibTableColumn
cfprApDiagRunPolicyPolicyOwner = _CfprApDiagRunPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 9),
    _CfprApDiagRunPolicyPolicyOwner_Type()
)
cfprApDiagRunPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicyPolicyOwner.setDescription("Cisco Firepower diag:RunPolicy:policyOwner managed object property")
_CfprApDiagRunPolicySuccessAction_Type = CfprApDiagSuccessAction
_CfprApDiagRunPolicySuccessAction_Object = MibTableColumn
cfprApDiagRunPolicySuccessAction = _CfprApDiagRunPolicySuccessAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 4, 1, 10),
    _CfprApDiagRunPolicySuccessAction_Type()
)
cfprApDiagRunPolicySuccessAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicySuccessAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagRunPolicySuccessAction.setDescription("Cisco Firepower diag:RunPolicy:successAction managed object property")
_CfprApDiagSrvCapProviderTable_Object = MibTable
cfprApDiagSrvCapProviderTable = _CfprApDiagSrvCapProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5)
)
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderTable.setDescription("Cisco Firepower diag:SrvCapProvider managed object table")
_CfprApDiagSrvCapProviderEntry_Object = MibTableRow
cfprApDiagSrvCapProviderEntry = _CfprApDiagSrvCapProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1)
)
cfprApDiagSrvCapProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-DIAG-MIB", "cfprApDiagSrvCapProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderEntry.setDescription("Entry for the cfprApDiagSrvCapProviderTable table.")
_CfprApDiagSrvCapProviderInstanceId_Type = CfprApManagedObjectId
_CfprApDiagSrvCapProviderInstanceId_Object = MibTableColumn
cfprApDiagSrvCapProviderInstanceId = _CfprApDiagSrvCapProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 1),
    _CfprApDiagSrvCapProviderInstanceId_Type()
)
cfprApDiagSrvCapProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApDiagSrvCapProviderDn_Type = CfprApManagedObjectDn
_CfprApDiagSrvCapProviderDn_Object = MibTableColumn
cfprApDiagSrvCapProviderDn = _CfprApDiagSrvCapProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 2),
    _CfprApDiagSrvCapProviderDn_Type()
)
cfprApDiagSrvCapProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderDn.setDescription("Cisco Firepower diag:SrvCapProvider:dn managed object property")
_CfprApDiagSrvCapProviderRn_Type = SnmpAdminString
_CfprApDiagSrvCapProviderRn_Object = MibTableColumn
cfprApDiagSrvCapProviderRn = _CfprApDiagSrvCapProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 3),
    _CfprApDiagSrvCapProviderRn_Type()
)
cfprApDiagSrvCapProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderRn.setDescription("Cisco Firepower diag:SrvCapProvider:rn managed object property")
_CfprApDiagSrvCapProviderDeleted_Type = TruthValue
_CfprApDiagSrvCapProviderDeleted_Object = MibTableColumn
cfprApDiagSrvCapProviderDeleted = _CfprApDiagSrvCapProviderDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 4),
    _CfprApDiagSrvCapProviderDeleted_Type()
)
cfprApDiagSrvCapProviderDeleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderDeleted.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderDeleted.setDescription("Cisco Firepower diag:SrvCapProvider:deleted managed object property")
_CfprApDiagSrvCapProviderDeprecated_Type = TruthValue
_CfprApDiagSrvCapProviderDeprecated_Object = MibTableColumn
cfprApDiagSrvCapProviderDeprecated = _CfprApDiagSrvCapProviderDeprecated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 5),
    _CfprApDiagSrvCapProviderDeprecated_Type()
)
cfprApDiagSrvCapProviderDeprecated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderDeprecated.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderDeprecated.setDescription("Cisco Firepower diag:SrvCapProvider:deprecated managed object property")
_CfprApDiagSrvCapProviderElementLoadFailures_Type = Gauge32
_CfprApDiagSrvCapProviderElementLoadFailures_Object = MibTableColumn
cfprApDiagSrvCapProviderElementLoadFailures = _CfprApDiagSrvCapProviderElementLoadFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 6),
    _CfprApDiagSrvCapProviderElementLoadFailures_Type()
)
cfprApDiagSrvCapProviderElementLoadFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderElementLoadFailures.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderElementLoadFailures.setDescription("Cisco Firepower diag:SrvCapProvider:elementLoadFailures managed object property")
_CfprApDiagSrvCapProviderElementsLoaded_Type = Gauge32
_CfprApDiagSrvCapProviderElementsLoaded_Object = MibTableColumn
cfprApDiagSrvCapProviderElementsLoaded = _CfprApDiagSrvCapProviderElementsLoaded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 7),
    _CfprApDiagSrvCapProviderElementsLoaded_Type()
)
cfprApDiagSrvCapProviderElementsLoaded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderElementsLoaded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderElementsLoaded.setDescription("Cisco Firepower diag:SrvCapProvider:elementsLoaded managed object property")
_CfprApDiagSrvCapProviderGencount_Type = Gauge32
_CfprApDiagSrvCapProviderGencount_Object = MibTableColumn
cfprApDiagSrvCapProviderGencount = _CfprApDiagSrvCapProviderGencount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 8),
    _CfprApDiagSrvCapProviderGencount_Type()
)
cfprApDiagSrvCapProviderGencount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderGencount.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderGencount.setDescription("Cisco Firepower diag:SrvCapProvider:gencount managed object property")
_CfprApDiagSrvCapProviderLoadErrors_Type = Gauge32
_CfprApDiagSrvCapProviderLoadErrors_Object = MibTableColumn
cfprApDiagSrvCapProviderLoadErrors = _CfprApDiagSrvCapProviderLoadErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 9),
    _CfprApDiagSrvCapProviderLoadErrors_Type()
)
cfprApDiagSrvCapProviderLoadErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderLoadErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderLoadErrors.setDescription("Cisco Firepower diag:SrvCapProvider:loadErrors managed object property")
_CfprApDiagSrvCapProviderLoadWarnings_Type = Gauge32
_CfprApDiagSrvCapProviderLoadWarnings_Object = MibTableColumn
cfprApDiagSrvCapProviderLoadWarnings = _CfprApDiagSrvCapProviderLoadWarnings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 10),
    _CfprApDiagSrvCapProviderLoadWarnings_Type()
)
cfprApDiagSrvCapProviderLoadWarnings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderLoadWarnings.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderLoadWarnings.setDescription("Cisco Firepower diag:SrvCapProvider:loadWarnings managed object property")
_CfprApDiagSrvCapProviderMgmtPlaneVer_Type = SnmpAdminString
_CfprApDiagSrvCapProviderMgmtPlaneVer_Object = MibTableColumn
cfprApDiagSrvCapProviderMgmtPlaneVer = _CfprApDiagSrvCapProviderMgmtPlaneVer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 11),
    _CfprApDiagSrvCapProviderMgmtPlaneVer_Type()
)
cfprApDiagSrvCapProviderMgmtPlaneVer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderMgmtPlaneVer.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderMgmtPlaneVer.setDescription("Cisco Firepower diag:SrvCapProvider:mgmtPlaneVer managed object property")
_CfprApDiagSrvCapProviderModel_Type = SnmpAdminString
_CfprApDiagSrvCapProviderModel_Object = MibTableColumn
cfprApDiagSrvCapProviderModel = _CfprApDiagSrvCapProviderModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 12),
    _CfprApDiagSrvCapProviderModel_Type()
)
cfprApDiagSrvCapProviderModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderModel.setDescription("Cisco Firepower diag:SrvCapProvider:model managed object property")
_CfprApDiagSrvCapProviderPromCardType_Type = Gauge32
_CfprApDiagSrvCapProviderPromCardType_Object = MibTableColumn
cfprApDiagSrvCapProviderPromCardType = _CfprApDiagSrvCapProviderPromCardType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 13),
    _CfprApDiagSrvCapProviderPromCardType_Type()
)
cfprApDiagSrvCapProviderPromCardType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderPromCardType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderPromCardType.setDescription("Cisco Firepower diag:SrvCapProvider:promCardType managed object property")
_CfprApDiagSrvCapProviderRevision_Type = SnmpAdminString
_CfprApDiagSrvCapProviderRevision_Object = MibTableColumn
cfprApDiagSrvCapProviderRevision = _CfprApDiagSrvCapProviderRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 14),
    _CfprApDiagSrvCapProviderRevision_Type()
)
cfprApDiagSrvCapProviderRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderRevision.setDescription("Cisco Firepower diag:SrvCapProvider:revision managed object property")
_CfprApDiagSrvCapProviderVendor_Type = SnmpAdminString
_CfprApDiagSrvCapProviderVendor_Object = MibTableColumn
cfprApDiagSrvCapProviderVendor = _CfprApDiagSrvCapProviderVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 5, 1, 15),
    _CfprApDiagSrvCapProviderVendor_Type()
)
cfprApDiagSrvCapProviderVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCapProviderVendor.setDescription("Cisco Firepower diag:SrvCapProvider:vendor managed object property")
_CfprApDiagSrvCtrlTable_Object = MibTable
cfprApDiagSrvCtrlTable = _CfprApDiagSrvCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6)
)
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlTable.setDescription("Cisco Firepower diag:SrvCtrl managed object table")
_CfprApDiagSrvCtrlEntry_Object = MibTableRow
cfprApDiagSrvCtrlEntry = _CfprApDiagSrvCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1)
)
cfprApDiagSrvCtrlEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-DIAG-MIB", "cfprApDiagSrvCtrlInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlEntry.setDescription("Entry for the cfprApDiagSrvCtrlTable table.")
_CfprApDiagSrvCtrlInstanceId_Type = CfprApManagedObjectId
_CfprApDiagSrvCtrlInstanceId_Object = MibTableColumn
cfprApDiagSrvCtrlInstanceId = _CfprApDiagSrvCtrlInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 1),
    _CfprApDiagSrvCtrlInstanceId_Type()
)
cfprApDiagSrvCtrlInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApDiagSrvCtrlDn_Type = CfprApManagedObjectDn
_CfprApDiagSrvCtrlDn_Object = MibTableColumn
cfprApDiagSrvCtrlDn = _CfprApDiagSrvCtrlDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 2),
    _CfprApDiagSrvCtrlDn_Type()
)
cfprApDiagSrvCtrlDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlDn.setDescription("Cisco Firepower diag:SrvCtrl:dn managed object property")
_CfprApDiagSrvCtrlRn_Type = SnmpAdminString
_CfprApDiagSrvCtrlRn_Object = MibTableColumn
cfprApDiagSrvCtrlRn = _CfprApDiagSrvCtrlRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 3),
    _CfprApDiagSrvCtrlRn_Type()
)
cfprApDiagSrvCtrlRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlRn.setDescription("Cisco Firepower diag:SrvCtrl:rn managed object property")
_CfprApDiagSrvCtrlAdminState_Type = CfprApDiagAdminState
_CfprApDiagSrvCtrlAdminState_Object = MibTableColumn
cfprApDiagSrvCtrlAdminState = _CfprApDiagSrvCtrlAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 4),
    _CfprApDiagSrvCtrlAdminState_Type()
)
cfprApDiagSrvCtrlAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlAdminState.setDescription("Cisco Firepower diag:SrvCtrl:adminState managed object property")
_CfprApDiagSrvCtrlEndTs_Type = DateAndTime
_CfprApDiagSrvCtrlEndTs_Object = MibTableColumn
cfprApDiagSrvCtrlEndTs = _CfprApDiagSrvCtrlEndTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 5),
    _CfprApDiagSrvCtrlEndTs_Type()
)
cfprApDiagSrvCtrlEndTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlEndTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlEndTs.setDescription("Cisco Firepower diag:SrvCtrl:endTs managed object property")
_CfprApDiagSrvCtrlEndTsM_Type = Unsigned64
_CfprApDiagSrvCtrlEndTsM_Object = MibTableColumn
cfprApDiagSrvCtrlEndTsM = _CfprApDiagSrvCtrlEndTsM_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 6),
    _CfprApDiagSrvCtrlEndTsM_Type()
)
cfprApDiagSrvCtrlEndTsM.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlEndTsM.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlEndTsM.setDescription("Cisco Firepower diag:SrvCtrl:endTsM managed object property")
_CfprApDiagSrvCtrlErrorDescr_Type = SnmpAdminString
_CfprApDiagSrvCtrlErrorDescr_Object = MibTableColumn
cfprApDiagSrvCtrlErrorDescr = _CfprApDiagSrvCtrlErrorDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 7),
    _CfprApDiagSrvCtrlErrorDescr_Type()
)
cfprApDiagSrvCtrlErrorDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlErrorDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlErrorDescr.setDescription("Cisco Firepower diag:SrvCtrl:errorDescr managed object property")
_CfprApDiagSrvCtrlImgLoc_Type = SnmpAdminString
_CfprApDiagSrvCtrlImgLoc_Object = MibTableColumn
cfprApDiagSrvCtrlImgLoc = _CfprApDiagSrvCtrlImgLoc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 8),
    _CfprApDiagSrvCtrlImgLoc_Type()
)
cfprApDiagSrvCtrlImgLoc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlImgLoc.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlImgLoc.setDescription("Cisco Firepower diag:SrvCtrl:imgLoc managed object property")
_CfprApDiagSrvCtrlImgName_Type = SnmpAdminString
_CfprApDiagSrvCtrlImgName_Object = MibTableColumn
cfprApDiagSrvCtrlImgName = _CfprApDiagSrvCtrlImgName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 9),
    _CfprApDiagSrvCtrlImgName_Type()
)
cfprApDiagSrvCtrlImgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlImgName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlImgName.setDescription("Cisco Firepower diag:SrvCtrl:imgName managed object property")
_CfprApDiagSrvCtrlOperQualifier_Type = CfprApDiagStatusIssues
_CfprApDiagSrvCtrlOperQualifier_Object = MibTableColumn
cfprApDiagSrvCtrlOperQualifier = _CfprApDiagSrvCtrlOperQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 10),
    _CfprApDiagSrvCtrlOperQualifier_Type()
)
cfprApDiagSrvCtrlOperQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlOperQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlOperQualifier.setDescription("Cisco Firepower diag:SrvCtrl:operQualifier managed object property")
_CfprApDiagSrvCtrlOperState_Type = CfprApDiagStatus
_CfprApDiagSrvCtrlOperState_Object = MibTableColumn
cfprApDiagSrvCtrlOperState = _CfprApDiagSrvCtrlOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 11),
    _CfprApDiagSrvCtrlOperState_Type()
)
cfprApDiagSrvCtrlOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlOperState.setDescription("Cisco Firepower diag:SrvCtrl:operState managed object property")
_CfprApDiagSrvCtrlRunPolicyName_Type = SnmpAdminString
_CfprApDiagSrvCtrlRunPolicyName_Object = MibTableColumn
cfprApDiagSrvCtrlRunPolicyName = _CfprApDiagSrvCtrlRunPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 12),
    _CfprApDiagSrvCtrlRunPolicyName_Type()
)
cfprApDiagSrvCtrlRunPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlRunPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlRunPolicyName.setDescription("Cisco Firepower diag:SrvCtrl:runPolicyName managed object property")
_CfprApDiagSrvCtrlStartTs_Type = DateAndTime
_CfprApDiagSrvCtrlStartTs_Object = MibTableColumn
cfprApDiagSrvCtrlStartTs = _CfprApDiagSrvCtrlStartTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 13),
    _CfprApDiagSrvCtrlStartTs_Type()
)
cfprApDiagSrvCtrlStartTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlStartTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlStartTs.setDescription("Cisco Firepower diag:SrvCtrl:startTs managed object property")
_CfprApDiagSrvCtrlStartTsM_Type = Unsigned64
_CfprApDiagSrvCtrlStartTsM_Object = MibTableColumn
cfprApDiagSrvCtrlStartTsM = _CfprApDiagSrvCtrlStartTsM_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 14),
    _CfprApDiagSrvCtrlStartTsM_Type()
)
cfprApDiagSrvCtrlStartTsM.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlStartTsM.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlStartTsM.setDescription("Cisco Firepower diag:SrvCtrl:startTsM managed object property")
_CfprApDiagSrvCtrlType_Type = CfprApDiagSrvCtrlType
_CfprApDiagSrvCtrlType_Object = MibTableColumn
cfprApDiagSrvCtrlType = _CfprApDiagSrvCtrlType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 16, 6, 1, 15),
    _CfprApDiagSrvCtrlType_Type()
)
cfprApDiagSrvCtrlType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApDiagSrvCtrlType.setDescription("Cisco Firepower diag:SrvCtrl:type managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-DIAG-MIB",
    **{"cfprApDiagObjects": cfprApDiagObjects,
       "cfprApDiagBladeTestTable": cfprApDiagBladeTestTable,
       "cfprApDiagBladeTestEntry": cfprApDiagBladeTestEntry,
       "cfprApDiagBladeTestInstanceId": cfprApDiagBladeTestInstanceId,
       "cfprApDiagBladeTestDn": cfprApDiagBladeTestDn,
       "cfprApDiagBladeTestRn": cfprApDiagBladeTestRn,
       "cfprApDiagBladeTestLength": cfprApDiagBladeTestLength,
       "cfprApDiagBladeTestOrder": cfprApDiagBladeTestOrder,
       "cfprApDiagBladeTestType": cfprApDiagBladeTestType,
       "cfprApDiagNetworkTestTable": cfprApDiagNetworkTestTable,
       "cfprApDiagNetworkTestEntry": cfprApDiagNetworkTestEntry,
       "cfprApDiagNetworkTestInstanceId": cfprApDiagNetworkTestInstanceId,
       "cfprApDiagNetworkTestDn": cfprApDiagNetworkTestDn,
       "cfprApDiagNetworkTestRn": cfprApDiagNetworkTestRn,
       "cfprApDiagNetworkTestLength": cfprApDiagNetworkTestLength,
       "cfprApDiagNetworkTestOrder": cfprApDiagNetworkTestOrder,
       "cfprApDiagNetworkTestSwitchId": cfprApDiagNetworkTestSwitchId,
       "cfprApDiagNetworkTestType": cfprApDiagNetworkTestType,
       "cfprApDiagRsltTable": cfprApDiagRsltTable,
       "cfprApDiagRsltEntry": cfprApDiagRsltEntry,
       "cfprApDiagRsltInstanceId": cfprApDiagRsltInstanceId,
       "cfprApDiagRsltDn": cfprApDiagRsltDn,
       "cfprApDiagRsltRn": cfprApDiagRsltRn,
       "cfprApDiagRsltDescr": cfprApDiagRsltDescr,
       "cfprApDiagRsltEndTs": cfprApDiagRsltEndTs,
       "cfprApDiagRsltId": cfprApDiagRsltId,
       "cfprApDiagRsltResult": cfprApDiagRsltResult,
       "cfprApDiagRsltRsltStatus": cfprApDiagRsltRsltStatus,
       "cfprApDiagRsltStartTs": cfprApDiagRsltStartTs,
       "cfprApDiagRunPolicyTable": cfprApDiagRunPolicyTable,
       "cfprApDiagRunPolicyEntry": cfprApDiagRunPolicyEntry,
       "cfprApDiagRunPolicyInstanceId": cfprApDiagRunPolicyInstanceId,
       "cfprApDiagRunPolicyDn": cfprApDiagRunPolicyDn,
       "cfprApDiagRunPolicyRn": cfprApDiagRunPolicyRn,
       "cfprApDiagRunPolicyDescr": cfprApDiagRunPolicyDescr,
       "cfprApDiagRunPolicyFailureAction": cfprApDiagRunPolicyFailureAction,
       "cfprApDiagRunPolicyIntId": cfprApDiagRunPolicyIntId,
       "cfprApDiagRunPolicyName": cfprApDiagRunPolicyName,
       "cfprApDiagRunPolicyPolicyLevel": cfprApDiagRunPolicyPolicyLevel,
       "cfprApDiagRunPolicyPolicyOwner": cfprApDiagRunPolicyPolicyOwner,
       "cfprApDiagRunPolicySuccessAction": cfprApDiagRunPolicySuccessAction,
       "cfprApDiagSrvCapProviderTable": cfprApDiagSrvCapProviderTable,
       "cfprApDiagSrvCapProviderEntry": cfprApDiagSrvCapProviderEntry,
       "cfprApDiagSrvCapProviderInstanceId": cfprApDiagSrvCapProviderInstanceId,
       "cfprApDiagSrvCapProviderDn": cfprApDiagSrvCapProviderDn,
       "cfprApDiagSrvCapProviderRn": cfprApDiagSrvCapProviderRn,
       "cfprApDiagSrvCapProviderDeleted": cfprApDiagSrvCapProviderDeleted,
       "cfprApDiagSrvCapProviderDeprecated": cfprApDiagSrvCapProviderDeprecated,
       "cfprApDiagSrvCapProviderElementLoadFailures": cfprApDiagSrvCapProviderElementLoadFailures,
       "cfprApDiagSrvCapProviderElementsLoaded": cfprApDiagSrvCapProviderElementsLoaded,
       "cfprApDiagSrvCapProviderGencount": cfprApDiagSrvCapProviderGencount,
       "cfprApDiagSrvCapProviderLoadErrors": cfprApDiagSrvCapProviderLoadErrors,
       "cfprApDiagSrvCapProviderLoadWarnings": cfprApDiagSrvCapProviderLoadWarnings,
       "cfprApDiagSrvCapProviderMgmtPlaneVer": cfprApDiagSrvCapProviderMgmtPlaneVer,
       "cfprApDiagSrvCapProviderModel": cfprApDiagSrvCapProviderModel,
       "cfprApDiagSrvCapProviderPromCardType": cfprApDiagSrvCapProviderPromCardType,
       "cfprApDiagSrvCapProviderRevision": cfprApDiagSrvCapProviderRevision,
       "cfprApDiagSrvCapProviderVendor": cfprApDiagSrvCapProviderVendor,
       "cfprApDiagSrvCtrlTable": cfprApDiagSrvCtrlTable,
       "cfprApDiagSrvCtrlEntry": cfprApDiagSrvCtrlEntry,
       "cfprApDiagSrvCtrlInstanceId": cfprApDiagSrvCtrlInstanceId,
       "cfprApDiagSrvCtrlDn": cfprApDiagSrvCtrlDn,
       "cfprApDiagSrvCtrlRn": cfprApDiagSrvCtrlRn,
       "cfprApDiagSrvCtrlAdminState": cfprApDiagSrvCtrlAdminState,
       "cfprApDiagSrvCtrlEndTs": cfprApDiagSrvCtrlEndTs,
       "cfprApDiagSrvCtrlEndTsM": cfprApDiagSrvCtrlEndTsM,
       "cfprApDiagSrvCtrlErrorDescr": cfprApDiagSrvCtrlErrorDescr,
       "cfprApDiagSrvCtrlImgLoc": cfprApDiagSrvCtrlImgLoc,
       "cfprApDiagSrvCtrlImgName": cfprApDiagSrvCtrlImgName,
       "cfprApDiagSrvCtrlOperQualifier": cfprApDiagSrvCtrlOperQualifier,
       "cfprApDiagSrvCtrlOperState": cfprApDiagSrvCtrlOperState,
       "cfprApDiagSrvCtrlRunPolicyName": cfprApDiagSrvCtrlRunPolicyName,
       "cfprApDiagSrvCtrlStartTs": cfprApDiagSrvCtrlStartTs,
       "cfprApDiagSrvCtrlStartTsM": cfprApDiagSrvCtrlStartTsM,
       "cfprApDiagSrvCtrlType": cfprApDiagSrvCtrlType}
)
