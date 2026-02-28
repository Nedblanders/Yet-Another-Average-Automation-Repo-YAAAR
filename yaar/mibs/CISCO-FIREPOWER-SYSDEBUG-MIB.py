# SNMP MIB module (CISCO-FIREPOWER-SYSDEBUG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-SYSDEBUG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:28:03 2026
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

(CfprCommClientAdminState,
 CfprConditionRemoteInvRslt,
 CfprFsmCompletion,
 CfprFsmFlags,
 CfprFsmFsmStageStatus,
 CfprNetworkSwitchId,
 CfprPolicyPolicyOwner,
 CfprSysdebugAdminState,
 CfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm,
 CfprSysdebugAutoCoreFileExportTargetFsmStageName,
 CfprSysdebugAutoCoreFileExportTargetFsmTaskItem,
 CfprSysdebugAutoCoreFileExportTargetProto,
 CfprSysdebugBackupBehaviorInterval,
 CfprSysdebugBackupBehaviorProto,
 CfprSysdebugBackupFormat,
 CfprSysdebugCoreExportStatus,
 CfprSysdebugCoreFileAdminState,
 CfprSysdebugCoreFileOperState,
 CfprSysdebugCoreFsmCurrentFsm,
 CfprSysdebugCoreFsmStageName,
 CfprSysdebugCoreFsmTaskItem,
 CfprSysdebugCpuOverallHeadFsmCurrentFsm,
 CfprSysdebugCpuOverallHeadFsmStageName,
 CfprSysdebugCpuOverallHeadFsmTaskItem,
 CfprSysdebugEpLogAdminState,
 CfprSysdebugEpLogBackupAction,
 CfprSysdebugEpLogCapacity,
 CfprSysdebugEpLogType,
 CfprSysdebugExportStatus,
 CfprSysdebugLogControlDomainEnum,
 CfprSysdebugLogControlEpFsmCurrentFsm,
 CfprSysdebugLogControlEpFsmStageName,
 CfprSysdebugLogControlEpFsmTaskItem,
 CfprSysdebugLogControlLevel,
 CfprSysdebugLogExportPolicyFsmCurrentFsm,
 CfprSysdebugLogExportPolicyFsmStageName,
 CfprSysdebugLogExportPolicyFsmTaskItem,
 CfprSysdebugLogExportPolicyProto,
 CfprSysdebugLogState,
 CfprSysdebugMEpLogOperState,
 CfprSysdebugManualCoreFileExportTargetAdminState,
 CfprSysdebugManualCoreFileExportTargetFsmCurrentFsm,
 CfprSysdebugManualCoreFileExportTargetFsmStageName,
 CfprSysdebugManualCoreFileExportTargetFsmTaskItem,
 CfprSysdebugManualCoreFileExportTargetProto,
 CfprSysdebugMemoryHeadFsmCurrentFsm,
 CfprSysdebugMemoryHeadFsmStageName,
 CfprSysdebugMemoryHeadFsmTaskItem,
 CfprSysdebugStackFlag,
 CfprSysdebugTSCmdOptMajorType,
 CfprSysdebugTechSupportAdminState,
 CfprSysdebugTechSupportFsmCurrentFsm,
 CfprSysdebugTechSupportFsmStageName,
 CfprSysdebugTechSupportFsmTaskItem,
 CfprSysdebugTechSupportOperState,
 CfprSysdebugThresholdLimit,
 CfprSysfileExporterPostAction) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprCommClientAdminState",
    "CfprConditionRemoteInvRslt",
    "CfprFsmCompletion",
    "CfprFsmFlags",
    "CfprFsmFsmStageStatus",
    "CfprNetworkSwitchId",
    "CfprPolicyPolicyOwner",
    "CfprSysdebugAdminState",
    "CfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm",
    "CfprSysdebugAutoCoreFileExportTargetFsmStageName",
    "CfprSysdebugAutoCoreFileExportTargetFsmTaskItem",
    "CfprSysdebugAutoCoreFileExportTargetProto",
    "CfprSysdebugBackupBehaviorInterval",
    "CfprSysdebugBackupBehaviorProto",
    "CfprSysdebugBackupFormat",
    "CfprSysdebugCoreExportStatus",
    "CfprSysdebugCoreFileAdminState",
    "CfprSysdebugCoreFileOperState",
    "CfprSysdebugCoreFsmCurrentFsm",
    "CfprSysdebugCoreFsmStageName",
    "CfprSysdebugCoreFsmTaskItem",
    "CfprSysdebugCpuOverallHeadFsmCurrentFsm",
    "CfprSysdebugCpuOverallHeadFsmStageName",
    "CfprSysdebugCpuOverallHeadFsmTaskItem",
    "CfprSysdebugEpLogAdminState",
    "CfprSysdebugEpLogBackupAction",
    "CfprSysdebugEpLogCapacity",
    "CfprSysdebugEpLogType",
    "CfprSysdebugExportStatus",
    "CfprSysdebugLogControlDomainEnum",
    "CfprSysdebugLogControlEpFsmCurrentFsm",
    "CfprSysdebugLogControlEpFsmStageName",
    "CfprSysdebugLogControlEpFsmTaskItem",
    "CfprSysdebugLogControlLevel",
    "CfprSysdebugLogExportPolicyFsmCurrentFsm",
    "CfprSysdebugLogExportPolicyFsmStageName",
    "CfprSysdebugLogExportPolicyFsmTaskItem",
    "CfprSysdebugLogExportPolicyProto",
    "CfprSysdebugLogState",
    "CfprSysdebugMEpLogOperState",
    "CfprSysdebugManualCoreFileExportTargetAdminState",
    "CfprSysdebugManualCoreFileExportTargetFsmCurrentFsm",
    "CfprSysdebugManualCoreFileExportTargetFsmStageName",
    "CfprSysdebugManualCoreFileExportTargetFsmTaskItem",
    "CfprSysdebugManualCoreFileExportTargetProto",
    "CfprSysdebugMemoryHeadFsmCurrentFsm",
    "CfprSysdebugMemoryHeadFsmStageName",
    "CfprSysdebugMemoryHeadFsmTaskItem",
    "CfprSysdebugStackFlag",
    "CfprSysdebugTSCmdOptMajorType",
    "CfprSysdebugTechSupportAdminState",
    "CfprSysdebugTechSupportFsmCurrentFsm",
    "CfprSysdebugTechSupportFsmStageName",
    "CfprSysdebugTechSupportFsmTaskItem",
    "CfprSysdebugTechSupportOperState",
    "CfprSysdebugThresholdLimit",
    "CfprSysfileExporterPostAction")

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

cfprSysdebugObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76)
)
if mibBuilder.loadTexts:
    cfprSysdebugObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprSysdebugObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprSysdebugObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprSysdebugObjects.setDescription("MIB representation of the Cisco Firepower SYSDEBUG management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprSysdebugAutoCoreFileExportTargetTable_Object = MibTable
cfprSysdebugAutoCoreFileExportTargetTable = _CfprSysdebugAutoCoreFileExportTargetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1)
)
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetTable.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget managed object table")
_CfprSysdebugAutoCoreFileExportTargetEntry_Object = MibTableRow
cfprSysdebugAutoCoreFileExportTargetEntry = _CfprSysdebugAutoCoreFileExportTargetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1)
)
cfprSysdebugAutoCoreFileExportTargetEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugAutoCoreFileExportTargetInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetEntry.setDescription("Entry for the cfprSysdebugAutoCoreFileExportTargetTable table.")
_CfprSysdebugAutoCoreFileExportTargetInstanceId_Type = CfprManagedObjectId
_CfprSysdebugAutoCoreFileExportTargetInstanceId_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetInstanceId = _CfprSysdebugAutoCoreFileExportTargetInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 1),
    _CfprSysdebugAutoCoreFileExportTargetInstanceId_Type()
)
cfprSysdebugAutoCoreFileExportTargetInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugAutoCoreFileExportTargetDn_Type = CfprManagedObjectDn
_CfprSysdebugAutoCoreFileExportTargetDn_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetDn = _CfprSysdebugAutoCoreFileExportTargetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 2),
    _CfprSysdebugAutoCoreFileExportTargetDn_Type()
)
cfprSysdebugAutoCoreFileExportTargetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetDn.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:dn managed object property")
_CfprSysdebugAutoCoreFileExportTargetRn_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetRn_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetRn = _CfprSysdebugAutoCoreFileExportTargetRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 3),
    _CfprSysdebugAutoCoreFileExportTargetRn_Type()
)
cfprSysdebugAutoCoreFileExportTargetRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetRn.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:rn managed object property")
_CfprSysdebugAutoCoreFileExportTargetAdminState_Type = CfprCommClientAdminState
_CfprSysdebugAutoCoreFileExportTargetAdminState_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetAdminState = _CfprSysdebugAutoCoreFileExportTargetAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 4),
    _CfprSysdebugAutoCoreFileExportTargetAdminState_Type()
)
cfprSysdebugAutoCoreFileExportTargetAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetAdminState.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:adminState managed object property")
_CfprSysdebugAutoCoreFileExportTargetDescr_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetDescr_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetDescr = _CfprSysdebugAutoCoreFileExportTargetDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 5),
    _CfprSysdebugAutoCoreFileExportTargetDescr_Type()
)
cfprSysdebugAutoCoreFileExportTargetDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetDescr.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:descr managed object property")
_CfprSysdebugAutoCoreFileExportTargetExportFailureReason_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetExportFailureReason_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetExportFailureReason = _CfprSysdebugAutoCoreFileExportTargetExportFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 6),
    _CfprSysdebugAutoCoreFileExportTargetExportFailureReason_Type()
)
cfprSysdebugAutoCoreFileExportTargetExportFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetExportFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetExportFailureReason.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:exportFailureRe ason managed object property")
_CfprSysdebugAutoCoreFileExportTargetExportStatus_Type = CfprSysdebugCoreExportStatus
_CfprSysdebugAutoCoreFileExportTargetExportStatus_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetExportStatus = _CfprSysdebugAutoCoreFileExportTargetExportStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 7),
    _CfprSysdebugAutoCoreFileExportTargetExportStatus_Type()
)
cfprSysdebugAutoCoreFileExportTargetExportStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetExportStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetExportStatus.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:exportStatus managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmDescr_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmDescr_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmDescr = _CfprSysdebugAutoCoreFileExportTargetFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 8),
    _CfprSysdebugAutoCoreFileExportTargetFsmDescr_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmDescr.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmDescr managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmPrev_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmPrev_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmPrev = _CfprSysdebugAutoCoreFileExportTargetFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 9),
    _CfprSysdebugAutoCoreFileExportTargetFsmPrev_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmPrev.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmPrev managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmProgr_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetFsmProgr_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmProgr = _CfprSysdebugAutoCoreFileExportTargetFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 10),
    _CfprSysdebugAutoCoreFileExportTargetFsmProgr_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmProgr.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmProgr managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode = _CfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 11),
    _CfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmRmtInvErrCod e managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr = _CfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 12),
    _CfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmRmtInvErrDes cr managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt = _CfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 13),
    _CfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmRmtInvRslt managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStageDescr_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmStageDescr_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageDescr = _CfprSysdebugAutoCoreFileExportTargetFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 14),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageDescr_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageDescr.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmStageDescr managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStamp_Type = DateAndTime
_CfprSysdebugAutoCoreFileExportTargetFsmStamp_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStamp = _CfprSysdebugAutoCoreFileExportTargetFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 15),
    _CfprSysdebugAutoCoreFileExportTargetFsmStamp_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStamp.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmStamp managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStatus_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmStatus_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStatus = _CfprSysdebugAutoCoreFileExportTargetFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 16),
    _CfprSysdebugAutoCoreFileExportTargetFsmStatus_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStatus.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmStatus managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmTry_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetFsmTry_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmTry = _CfprSysdebugAutoCoreFileExportTargetFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 17),
    _CfprSysdebugAutoCoreFileExportTargetFsmTry_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTry.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:fsmTry managed object property")
_CfprSysdebugAutoCoreFileExportTargetHostname_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetHostname_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetHostname = _CfprSysdebugAutoCoreFileExportTargetHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 18),
    _CfprSysdebugAutoCoreFileExportTargetHostname_Type()
)
cfprSysdebugAutoCoreFileExportTargetHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetHostname.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:hostname managed object property")
_CfprSysdebugAutoCoreFileExportTargetIntId_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetIntId_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetIntId = _CfprSysdebugAutoCoreFileExportTargetIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 19),
    _CfprSysdebugAutoCoreFileExportTargetIntId_Type()
)
cfprSysdebugAutoCoreFileExportTargetIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetIntId.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:intId managed object property")
_CfprSysdebugAutoCoreFileExportTargetName_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetName_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetName = _CfprSysdebugAutoCoreFileExportTargetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 20),
    _CfprSysdebugAutoCoreFileExportTargetName_Type()
)
cfprSysdebugAutoCoreFileExportTargetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetName.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:name managed object property")
_CfprSysdebugAutoCoreFileExportTargetPath_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetPath_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetPath = _CfprSysdebugAutoCoreFileExportTargetPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 21),
    _CfprSysdebugAutoCoreFileExportTargetPath_Type()
)
cfprSysdebugAutoCoreFileExportTargetPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPath.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPath.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:path managed object property")
_CfprSysdebugAutoCoreFileExportTargetPolicyLevel_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetPolicyLevel_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetPolicyLevel = _CfprSysdebugAutoCoreFileExportTargetPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 22),
    _CfprSysdebugAutoCoreFileExportTargetPolicyLevel_Type()
)
cfprSysdebugAutoCoreFileExportTargetPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPolicyLevel.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:policyLevel managed object property")
_CfprSysdebugAutoCoreFileExportTargetPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprSysdebugAutoCoreFileExportTargetPolicyOwner_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetPolicyOwner = _CfprSysdebugAutoCoreFileExportTargetPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 23),
    _CfprSysdebugAutoCoreFileExportTargetPolicyOwner_Type()
)
cfprSysdebugAutoCoreFileExportTargetPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPolicyOwner.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:policyOwner managed object property")
_CfprSysdebugAutoCoreFileExportTargetPort_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetPort_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetPort = _CfprSysdebugAutoCoreFileExportTargetPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 24),
    _CfprSysdebugAutoCoreFileExportTargetPort_Type()
)
cfprSysdebugAutoCoreFileExportTargetPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPort.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:port managed object property")
_CfprSysdebugAutoCoreFileExportTargetPostAction_Type = CfprSysfileExporterPostAction
_CfprSysdebugAutoCoreFileExportTargetPostAction_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetPostAction = _CfprSysdebugAutoCoreFileExportTargetPostAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 25),
    _CfprSysdebugAutoCoreFileExportTargetPostAction_Type()
)
cfprSysdebugAutoCoreFileExportTargetPostAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPostAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetPostAction.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:postAction managed object property")
_CfprSysdebugAutoCoreFileExportTargetProto_Type = CfprSysdebugAutoCoreFileExportTargetProto
_CfprSysdebugAutoCoreFileExportTargetProto_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetProto = _CfprSysdebugAutoCoreFileExportTargetProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 1, 1, 26),
    _CfprSysdebugAutoCoreFileExportTargetProto_Type()
)
cfprSysdebugAutoCoreFileExportTargetProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetProto.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTarget:proto managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmTable_Object = MibTable
cfprSysdebugAutoCoreFileExportTargetFsmTable = _CfprSysdebugAutoCoreFileExportTargetFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2)
)
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTable.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm managed object table")
_CfprSysdebugAutoCoreFileExportTargetFsmEntry_Object = MibTableRow
cfprSysdebugAutoCoreFileExportTargetFsmEntry = _CfprSysdebugAutoCoreFileExportTargetFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1)
)
cfprSysdebugAutoCoreFileExportTargetFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugAutoCoreFileExportTargetFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmEntry.setDescription("Entry for the cfprSysdebugAutoCoreFileExportTargetFsmTable table.")
_CfprSysdebugAutoCoreFileExportTargetFsmInstanceId_Type = CfprManagedObjectId
_CfprSysdebugAutoCoreFileExportTargetFsmInstanceId_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmInstanceId = _CfprSysdebugAutoCoreFileExportTargetFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 1),
    _CfprSysdebugAutoCoreFileExportTargetFsmInstanceId_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugAutoCoreFileExportTargetFsmDn_Type = CfprManagedObjectDn
_CfprSysdebugAutoCoreFileExportTargetFsmDn_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmDn = _CfprSysdebugAutoCoreFileExportTargetFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 2),
    _CfprSysdebugAutoCoreFileExportTargetFsmDn_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmDn.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:dn managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmRn_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmRn_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmRn = _CfprSysdebugAutoCoreFileExportTargetFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 3),
    _CfprSysdebugAutoCoreFileExportTargetFsmRn_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRn.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:rn managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmCompletionTime_Type = DateAndTime
_CfprSysdebugAutoCoreFileExportTargetFsmCompletionTime_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmCompletionTime = _CfprSysdebugAutoCoreFileExportTargetFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 4),
    _CfprSysdebugAutoCoreFileExportTargetFsmCompletionTime_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmCompletionTime.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:completionTi me managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm_Type = CfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm
_CfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm = _CfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 5),
    _CfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:currentFsm managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmDescrData_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmDescrData_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmDescrData = _CfprSysdebugAutoCoreFileExportTargetFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 6),
    _CfprSysdebugAutoCoreFileExportTargetFsmDescrData_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmDescrData.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:descr managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugAutoCoreFileExportTargetFsmFsmStatus_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmFsmStatus = _CfprSysdebugAutoCoreFileExportTargetFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 7),
    _CfprSysdebugAutoCoreFileExportTargetFsmFsmStatus_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmFsmStatus.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:fsmStatus managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmProgress_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetFsmProgress_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmProgress = _CfprSysdebugAutoCoreFileExportTargetFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 8),
    _CfprSysdebugAutoCoreFileExportTargetFsmProgress_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmProgress.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:progress managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode = _CfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 9),
    _CfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:rmtErrCode managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr = _CfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 10),
    _CfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:rmtErrDescr managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugAutoCoreFileExportTargetFsmRmtRslt_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmRmtRslt = _CfprSysdebugAutoCoreFileExportTargetFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 2, 1, 11),
    _CfprSysdebugAutoCoreFileExportTargetFsmRmtRslt_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmRmtRslt.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsm:rmtRslt managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStageTable_Object = MibTable
cfprSysdebugAutoCoreFileExportTargetFsmStageTable = _CfprSysdebugAutoCoreFileExportTargetFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3)
)
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageTable.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmStage managed object table")
_CfprSysdebugAutoCoreFileExportTargetFsmStageEntry_Object = MibTableRow
cfprSysdebugAutoCoreFileExportTargetFsmStageEntry = _CfprSysdebugAutoCoreFileExportTargetFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1)
)
cfprSysdebugAutoCoreFileExportTargetFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageEntry.setDescription("Entry for the cfprSysdebugAutoCoreFileExportTargetFsmStageTable table.")
_CfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId = _CfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1, 1),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugAutoCoreFileExportTargetFsmStageDn_Type = CfprManagedObjectDn
_CfprSysdebugAutoCoreFileExportTargetFsmStageDn_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageDn = _CfprSysdebugAutoCoreFileExportTargetFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1, 2),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageDn_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageDn.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmStage:dn managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStageRn_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmStageRn_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageRn = _CfprSysdebugAutoCoreFileExportTargetFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1, 3),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageRn_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageRn.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmStage:rn managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStageDescrData_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmStageDescrData_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageDescrData = _CfprSysdebugAutoCoreFileExportTargetFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1, 4),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageDescrData_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageDescrData.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmStage:descr managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime_Type = DateAndTime
_CfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime = _CfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1, 5),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmStage:lastUpd ateTime managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStageName_Type = CfprSysdebugAutoCoreFileExportTargetFsmStageName
_CfprSysdebugAutoCoreFileExportTargetFsmStageName_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageName = _CfprSysdebugAutoCoreFileExportTargetFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1, 6),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageName_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageName.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmStage:name managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStageOrder_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetFsmStageOrder_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageOrder = _CfprSysdebugAutoCoreFileExportTargetFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1, 7),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageOrder_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageOrder.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmStage:order managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStageRetry_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetFsmStageRetry_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageRetry = _CfprSysdebugAutoCoreFileExportTargetFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1, 8),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageRetry_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageRetry.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmStage:retry managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus = _CfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 3, 1, 9),
    _CfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmStage:stageSt atus managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmTaskTable_Object = MibTable
cfprSysdebugAutoCoreFileExportTargetFsmTaskTable = _CfprSysdebugAutoCoreFileExportTargetFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 4)
)
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskTable.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmTask managed object table")
_CfprSysdebugAutoCoreFileExportTargetFsmTaskEntry_Object = MibTableRow
cfprSysdebugAutoCoreFileExportTargetFsmTaskEntry = _CfprSysdebugAutoCoreFileExportTargetFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 4, 1)
)
cfprSysdebugAutoCoreFileExportTargetFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskEntry.setDescription("Entry for the cfprSysdebugAutoCoreFileExportTargetFsmTaskTable table.")
_CfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId = _CfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 4, 1, 1),
    _CfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugAutoCoreFileExportTargetFsmTaskDn_Type = CfprManagedObjectDn
_CfprSysdebugAutoCoreFileExportTargetFsmTaskDn_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmTaskDn = _CfprSysdebugAutoCoreFileExportTargetFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 4, 1, 2),
    _CfprSysdebugAutoCoreFileExportTargetFsmTaskDn_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskDn.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmTask:dn managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmTaskRn_Type = SnmpAdminString
_CfprSysdebugAutoCoreFileExportTargetFsmTaskRn_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmTaskRn = _CfprSysdebugAutoCoreFileExportTargetFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 4, 1, 3),
    _CfprSysdebugAutoCoreFileExportTargetFsmTaskRn_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskRn.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmTask:rn managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion_Type = CfprFsmCompletion
_CfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion = _CfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 4, 1, 4),
    _CfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmTask:completi on managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmTaskFlags_Type = CfprFsmFlags
_CfprSysdebugAutoCoreFileExportTargetFsmTaskFlags_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmTaskFlags = _CfprSysdebugAutoCoreFileExportTargetFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 4, 1, 5),
    _CfprSysdebugAutoCoreFileExportTargetFsmTaskFlags_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskFlags.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmTask:flags managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmTaskItem_Type = CfprSysdebugAutoCoreFileExportTargetFsmTaskItem
_CfprSysdebugAutoCoreFileExportTargetFsmTaskItem_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmTaskItem = _CfprSysdebugAutoCoreFileExportTargetFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 4, 1, 6),
    _CfprSysdebugAutoCoreFileExportTargetFsmTaskItem_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskItem.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmTask:item managed object property")
_CfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId_Type = Gauge32
_CfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId_Object = MibTableColumn
cfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId = _CfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 4, 1, 7),
    _CfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId_Type()
)
cfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId.setDescription("Cisco Firepower sysdebug:AutoCoreFileExportTargetFsmTask:seqId managed object property")
_CfprSysdebugBackupBehaviorTable_Object = MibTable
cfprSysdebugBackupBehaviorTable = _CfprSysdebugBackupBehaviorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5)
)
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorTable.setDescription("Cisco Firepower sysdebug:BackupBehavior managed object table")
_CfprSysdebugBackupBehaviorEntry_Object = MibTableRow
cfprSysdebugBackupBehaviorEntry = _CfprSysdebugBackupBehaviorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1)
)
cfprSysdebugBackupBehaviorEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugBackupBehaviorInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorEntry.setDescription("Entry for the cfprSysdebugBackupBehaviorTable table.")
_CfprSysdebugBackupBehaviorInstanceId_Type = CfprManagedObjectId
_CfprSysdebugBackupBehaviorInstanceId_Object = MibTableColumn
cfprSysdebugBackupBehaviorInstanceId = _CfprSysdebugBackupBehaviorInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 1),
    _CfprSysdebugBackupBehaviorInstanceId_Type()
)
cfprSysdebugBackupBehaviorInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugBackupBehaviorDn_Type = CfprManagedObjectDn
_CfprSysdebugBackupBehaviorDn_Object = MibTableColumn
cfprSysdebugBackupBehaviorDn = _CfprSysdebugBackupBehaviorDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 2),
    _CfprSysdebugBackupBehaviorDn_Type()
)
cfprSysdebugBackupBehaviorDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorDn.setDescription("Cisco Firepower sysdebug:BackupBehavior:dn managed object property")
_CfprSysdebugBackupBehaviorRn_Type = SnmpAdminString
_CfprSysdebugBackupBehaviorRn_Object = MibTableColumn
cfprSysdebugBackupBehaviorRn = _CfprSysdebugBackupBehaviorRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 3),
    _CfprSysdebugBackupBehaviorRn_Type()
)
cfprSysdebugBackupBehaviorRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorRn.setDescription("Cisco Firepower sysdebug:BackupBehavior:rn managed object property")
_CfprSysdebugBackupBehaviorAction_Type = CfprSysdebugEpLogBackupAction
_CfprSysdebugBackupBehaviorAction_Object = MibTableColumn
cfprSysdebugBackupBehaviorAction = _CfprSysdebugBackupBehaviorAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 4),
    _CfprSysdebugBackupBehaviorAction_Type()
)
cfprSysdebugBackupBehaviorAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorAction.setDescription("Cisco Firepower sysdebug:BackupBehavior:action managed object property")
_CfprSysdebugBackupBehaviorClearOnBackup_Type = TruthValue
_CfprSysdebugBackupBehaviorClearOnBackup_Object = MibTableColumn
cfprSysdebugBackupBehaviorClearOnBackup = _CfprSysdebugBackupBehaviorClearOnBackup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 5),
    _CfprSysdebugBackupBehaviorClearOnBackup_Type()
)
cfprSysdebugBackupBehaviorClearOnBackup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorClearOnBackup.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorClearOnBackup.setDescription("Cisco Firepower sysdebug:BackupBehavior:clearOnBackup managed object property")
_CfprSysdebugBackupBehaviorFormat_Type = CfprSysdebugBackupFormat
_CfprSysdebugBackupBehaviorFormat_Object = MibTableColumn
cfprSysdebugBackupBehaviorFormat = _CfprSysdebugBackupBehaviorFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 6),
    _CfprSysdebugBackupBehaviorFormat_Type()
)
cfprSysdebugBackupBehaviorFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorFormat.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorFormat.setDescription("Cisco Firepower sysdebug:BackupBehavior:format managed object property")
_CfprSysdebugBackupBehaviorHostname_Type = SnmpAdminString
_CfprSysdebugBackupBehaviorHostname_Object = MibTableColumn
cfprSysdebugBackupBehaviorHostname = _CfprSysdebugBackupBehaviorHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 7),
    _CfprSysdebugBackupBehaviorHostname_Type()
)
cfprSysdebugBackupBehaviorHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorHostname.setDescription("Cisco Firepower sysdebug:BackupBehavior:hostname managed object property")
_CfprSysdebugBackupBehaviorInterval_Type = CfprSysdebugBackupBehaviorInterval
_CfprSysdebugBackupBehaviorInterval_Object = MibTableColumn
cfprSysdebugBackupBehaviorInterval = _CfprSysdebugBackupBehaviorInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 8),
    _CfprSysdebugBackupBehaviorInterval_Type()
)
cfprSysdebugBackupBehaviorInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorInterval.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorInterval.setDescription("Cisco Firepower sysdebug:BackupBehavior:interval managed object property")
_CfprSysdebugBackupBehaviorProto_Type = CfprSysdebugBackupBehaviorProto
_CfprSysdebugBackupBehaviorProto_Object = MibTableColumn
cfprSysdebugBackupBehaviorProto = _CfprSysdebugBackupBehaviorProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 9),
    _CfprSysdebugBackupBehaviorProto_Type()
)
cfprSysdebugBackupBehaviorProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorProto.setDescription("Cisco Firepower sysdebug:BackupBehavior:proto managed object property")
_CfprSysdebugBackupBehaviorPwd_Type = SnmpAdminString
_CfprSysdebugBackupBehaviorPwd_Object = MibTableColumn
cfprSysdebugBackupBehaviorPwd = _CfprSysdebugBackupBehaviorPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 10),
    _CfprSysdebugBackupBehaviorPwd_Type()
)
cfprSysdebugBackupBehaviorPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorPwd.setDescription("Cisco Firepower sysdebug:BackupBehavior:pwd managed object property")
_CfprSysdebugBackupBehaviorRemotePath_Type = SnmpAdminString
_CfprSysdebugBackupBehaviorRemotePath_Object = MibTableColumn
cfprSysdebugBackupBehaviorRemotePath = _CfprSysdebugBackupBehaviorRemotePath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 11),
    _CfprSysdebugBackupBehaviorRemotePath_Type()
)
cfprSysdebugBackupBehaviorRemotePath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorRemotePath.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorRemotePath.setDescription("Cisco Firepower sysdebug:BackupBehavior:remotePath managed object property")
_CfprSysdebugBackupBehaviorUser_Type = SnmpAdminString
_CfprSysdebugBackupBehaviorUser_Object = MibTableColumn
cfprSysdebugBackupBehaviorUser = _CfprSysdebugBackupBehaviorUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 5, 1, 12),
    _CfprSysdebugBackupBehaviorUser_Type()
)
cfprSysdebugBackupBehaviorUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugBackupBehaviorUser.setDescription("Cisco Firepower sysdebug:BackupBehavior:user managed object property")
_CfprSysdebugCoreTable_Object = MibTable
cfprSysdebugCoreTable = _CfprSysdebugCoreTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6)
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreTable.setDescription("Cisco Firepower sysdebug:Core managed object table")
_CfprSysdebugCoreEntry_Object = MibTableRow
cfprSysdebugCoreEntry = _CfprSysdebugCoreEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1)
)
cfprSysdebugCoreEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCoreInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreEntry.setDescription("Entry for the cfprSysdebugCoreTable table.")
_CfprSysdebugCoreInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCoreInstanceId_Object = MibTableColumn
cfprSysdebugCoreInstanceId = _CfprSysdebugCoreInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 1),
    _CfprSysdebugCoreInstanceId_Type()
)
cfprSysdebugCoreInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCoreInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCoreDn_Type = CfprManagedObjectDn
_CfprSysdebugCoreDn_Object = MibTableColumn
cfprSysdebugCoreDn = _CfprSysdebugCoreDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 2),
    _CfprSysdebugCoreDn_Type()
)
cfprSysdebugCoreDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreDn.setDescription("Cisco Firepower sysdebug:Core:dn managed object property")
_CfprSysdebugCoreRn_Type = SnmpAdminString
_CfprSysdebugCoreRn_Object = MibTableColumn
cfprSysdebugCoreRn = _CfprSysdebugCoreRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 3),
    _CfprSysdebugCoreRn_Type()
)
cfprSysdebugCoreRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreRn.setDescription("Cisco Firepower sysdebug:Core:rn managed object property")
_CfprSysdebugCoreAdminState_Type = CfprSysdebugCoreFileAdminState
_CfprSysdebugCoreAdminState_Object = MibTableColumn
cfprSysdebugCoreAdminState = _CfprSysdebugCoreAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 4),
    _CfprSysdebugCoreAdminState_Type()
)
cfprSysdebugCoreAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreAdminState.setDescription("Cisco Firepower sysdebug:Core:adminState managed object property")
_CfprSysdebugCoreDescr_Type = SnmpAdminString
_CfprSysdebugCoreDescr_Object = MibTableColumn
cfprSysdebugCoreDescr = _CfprSysdebugCoreDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 5),
    _CfprSysdebugCoreDescr_Type()
)
cfprSysdebugCoreDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreDescr.setDescription("Cisco Firepower sysdebug:Core:descr managed object property")
_CfprSysdebugCoreFsmDescr_Type = SnmpAdminString
_CfprSysdebugCoreFsmDescr_Object = MibTableColumn
cfprSysdebugCoreFsmDescr = _CfprSysdebugCoreFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 6),
    _CfprSysdebugCoreFsmDescr_Type()
)
cfprSysdebugCoreFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmDescr.setDescription("Cisco Firepower sysdebug:Core:fsmDescr managed object property")
_CfprSysdebugCoreFsmPrev_Type = SnmpAdminString
_CfprSysdebugCoreFsmPrev_Object = MibTableColumn
cfprSysdebugCoreFsmPrev = _CfprSysdebugCoreFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 7),
    _CfprSysdebugCoreFsmPrev_Type()
)
cfprSysdebugCoreFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmPrev.setDescription("Cisco Firepower sysdebug:Core:fsmPrev managed object property")
_CfprSysdebugCoreFsmProgr_Type = Gauge32
_CfprSysdebugCoreFsmProgr_Object = MibTableColumn
cfprSysdebugCoreFsmProgr = _CfprSysdebugCoreFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 8),
    _CfprSysdebugCoreFsmProgr_Type()
)
cfprSysdebugCoreFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmProgr.setDescription("Cisco Firepower sysdebug:Core:fsmProgr managed object property")
_CfprSysdebugCoreFsmRmtInvErrCode_Type = Gauge32
_CfprSysdebugCoreFsmRmtInvErrCode_Object = MibTableColumn
cfprSysdebugCoreFsmRmtInvErrCode = _CfprSysdebugCoreFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 9),
    _CfprSysdebugCoreFsmRmtInvErrCode_Type()
)
cfprSysdebugCoreFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtInvErrCode.setDescription("Cisco Firepower sysdebug:Core:fsmRmtInvErrCode managed object property")
_CfprSysdebugCoreFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprSysdebugCoreFsmRmtInvErrDescr_Object = MibTableColumn
cfprSysdebugCoreFsmRmtInvErrDescr = _CfprSysdebugCoreFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 10),
    _CfprSysdebugCoreFsmRmtInvErrDescr_Type()
)
cfprSysdebugCoreFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtInvErrDescr.setDescription("Cisco Firepower sysdebug:Core:fsmRmtInvErrDescr managed object property")
_CfprSysdebugCoreFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugCoreFsmRmtInvRslt_Object = MibTableColumn
cfprSysdebugCoreFsmRmtInvRslt = _CfprSysdebugCoreFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 11),
    _CfprSysdebugCoreFsmRmtInvRslt_Type()
)
cfprSysdebugCoreFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtInvRslt.setDescription("Cisco Firepower sysdebug:Core:fsmRmtInvRslt managed object property")
_CfprSysdebugCoreFsmStageDescr_Type = SnmpAdminString
_CfprSysdebugCoreFsmStageDescr_Object = MibTableColumn
cfprSysdebugCoreFsmStageDescr = _CfprSysdebugCoreFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 12),
    _CfprSysdebugCoreFsmStageDescr_Type()
)
cfprSysdebugCoreFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageDescr.setDescription("Cisco Firepower sysdebug:Core:fsmStageDescr managed object property")
_CfprSysdebugCoreFsmStamp_Type = DateAndTime
_CfprSysdebugCoreFsmStamp_Object = MibTableColumn
cfprSysdebugCoreFsmStamp = _CfprSysdebugCoreFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 13),
    _CfprSysdebugCoreFsmStamp_Type()
)
cfprSysdebugCoreFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStamp.setDescription("Cisco Firepower sysdebug:Core:fsmStamp managed object property")
_CfprSysdebugCoreFsmStatus_Type = SnmpAdminString
_CfprSysdebugCoreFsmStatus_Object = MibTableColumn
cfprSysdebugCoreFsmStatus = _CfprSysdebugCoreFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 14),
    _CfprSysdebugCoreFsmStatus_Type()
)
cfprSysdebugCoreFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStatus.setDescription("Cisco Firepower sysdebug:Core:fsmStatus managed object property")
_CfprSysdebugCoreFsmTry_Type = Gauge32
_CfprSysdebugCoreFsmTry_Object = MibTableColumn
cfprSysdebugCoreFsmTry = _CfprSysdebugCoreFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 15),
    _CfprSysdebugCoreFsmTry_Type()
)
cfprSysdebugCoreFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTry.setDescription("Cisco Firepower sysdebug:Core:fsmTry managed object property")
_CfprSysdebugCoreName_Type = SnmpAdminString
_CfprSysdebugCoreName_Object = MibTableColumn
cfprSysdebugCoreName = _CfprSysdebugCoreName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 16),
    _CfprSysdebugCoreName_Type()
)
cfprSysdebugCoreName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreName.setDescription("Cisco Firepower sysdebug:Core:name managed object property")
_CfprSysdebugCoreOperState_Type = CfprSysdebugCoreFileOperState
_CfprSysdebugCoreOperState_Object = MibTableColumn
cfprSysdebugCoreOperState = _CfprSysdebugCoreOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 17),
    _CfprSysdebugCoreOperState_Type()
)
cfprSysdebugCoreOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreOperState.setDescription("Cisco Firepower sysdebug:Core:operState managed object property")
_CfprSysdebugCoreSize_Type = Gauge32
_CfprSysdebugCoreSize_Object = MibTableColumn
cfprSysdebugCoreSize = _CfprSysdebugCoreSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 18),
    _CfprSysdebugCoreSize_Type()
)
cfprSysdebugCoreSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreSize.setDescription("Cisco Firepower sysdebug:Core:size managed object property")
_CfprSysdebugCoreSwitchId_Type = CfprNetworkSwitchId
_CfprSysdebugCoreSwitchId_Object = MibTableColumn
cfprSysdebugCoreSwitchId = _CfprSysdebugCoreSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 19),
    _CfprSysdebugCoreSwitchId_Type()
)
cfprSysdebugCoreSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreSwitchId.setDescription("Cisco Firepower sysdebug:Core:switchId managed object property")
_CfprSysdebugCoreTs_Type = DateAndTime
_CfprSysdebugCoreTs_Object = MibTableColumn
cfprSysdebugCoreTs = _CfprSysdebugCoreTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 20),
    _CfprSysdebugCoreTs_Type()
)
cfprSysdebugCoreTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreTs.setDescription("Cisco Firepower sysdebug:Core:ts managed object property")
_CfprSysdebugCoreUri_Type = SnmpAdminString
_CfprSysdebugCoreUri_Object = MibTableColumn
cfprSysdebugCoreUri = _CfprSysdebugCoreUri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 6, 1, 21),
    _CfprSysdebugCoreUri_Type()
)
cfprSysdebugCoreUri.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreUri.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreUri.setDescription("Cisco Firepower sysdebug:Core:uri managed object property")
_CfprSysdebugCoreFileRepositoryTable_Object = MibTable
cfprSysdebugCoreFileRepositoryTable = _CfprSysdebugCoreFileRepositoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 7)
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryTable.setDescription("Cisco Firepower sysdebug:CoreFileRepository managed object table")
_CfprSysdebugCoreFileRepositoryEntry_Object = MibTableRow
cfprSysdebugCoreFileRepositoryEntry = _CfprSysdebugCoreFileRepositoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 7, 1)
)
cfprSysdebugCoreFileRepositoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCoreFileRepositoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryEntry.setDescription("Entry for the cfprSysdebugCoreFileRepositoryTable table.")
_CfprSysdebugCoreFileRepositoryInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCoreFileRepositoryInstanceId_Object = MibTableColumn
cfprSysdebugCoreFileRepositoryInstanceId = _CfprSysdebugCoreFileRepositoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 7, 1, 1),
    _CfprSysdebugCoreFileRepositoryInstanceId_Type()
)
cfprSysdebugCoreFileRepositoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCoreFileRepositoryDn_Type = CfprManagedObjectDn
_CfprSysdebugCoreFileRepositoryDn_Object = MibTableColumn
cfprSysdebugCoreFileRepositoryDn = _CfprSysdebugCoreFileRepositoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 7, 1, 2),
    _CfprSysdebugCoreFileRepositoryDn_Type()
)
cfprSysdebugCoreFileRepositoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryDn.setDescription("Cisco Firepower sysdebug:CoreFileRepository:dn managed object property")
_CfprSysdebugCoreFileRepositoryRn_Type = SnmpAdminString
_CfprSysdebugCoreFileRepositoryRn_Object = MibTableColumn
cfprSysdebugCoreFileRepositoryRn = _CfprSysdebugCoreFileRepositoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 7, 1, 3),
    _CfprSysdebugCoreFileRepositoryRn_Type()
)
cfprSysdebugCoreFileRepositoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFileRepositoryRn.setDescription("Cisco Firepower sysdebug:CoreFileRepository:rn managed object property")
_CfprSysdebugCoreFsmTable_Object = MibTable
cfprSysdebugCoreFsmTable = _CfprSysdebugCoreFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8)
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTable.setDescription("Cisco Firepower sysdebug:CoreFsm managed object table")
_CfprSysdebugCoreFsmEntry_Object = MibTableRow
cfprSysdebugCoreFsmEntry = _CfprSysdebugCoreFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1)
)
cfprSysdebugCoreFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCoreFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmEntry.setDescription("Entry for the cfprSysdebugCoreFsmTable table.")
_CfprSysdebugCoreFsmInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCoreFsmInstanceId_Object = MibTableColumn
cfprSysdebugCoreFsmInstanceId = _CfprSysdebugCoreFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 1),
    _CfprSysdebugCoreFsmInstanceId_Type()
)
cfprSysdebugCoreFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCoreFsmDn_Type = CfprManagedObjectDn
_CfprSysdebugCoreFsmDn_Object = MibTableColumn
cfprSysdebugCoreFsmDn = _CfprSysdebugCoreFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 2),
    _CfprSysdebugCoreFsmDn_Type()
)
cfprSysdebugCoreFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmDn.setDescription("Cisco Firepower sysdebug:CoreFsm:dn managed object property")
_CfprSysdebugCoreFsmRn_Type = SnmpAdminString
_CfprSysdebugCoreFsmRn_Object = MibTableColumn
cfprSysdebugCoreFsmRn = _CfprSysdebugCoreFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 3),
    _CfprSysdebugCoreFsmRn_Type()
)
cfprSysdebugCoreFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRn.setDescription("Cisco Firepower sysdebug:CoreFsm:rn managed object property")
_CfprSysdebugCoreFsmCompletionTime_Type = DateAndTime
_CfprSysdebugCoreFsmCompletionTime_Object = MibTableColumn
cfprSysdebugCoreFsmCompletionTime = _CfprSysdebugCoreFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 4),
    _CfprSysdebugCoreFsmCompletionTime_Type()
)
cfprSysdebugCoreFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmCompletionTime.setDescription("Cisco Firepower sysdebug:CoreFsm:completionTime managed object property")
_CfprSysdebugCoreFsmCurrentFsm_Type = CfprSysdebugCoreFsmCurrentFsm
_CfprSysdebugCoreFsmCurrentFsm_Object = MibTableColumn
cfprSysdebugCoreFsmCurrentFsm = _CfprSysdebugCoreFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 5),
    _CfprSysdebugCoreFsmCurrentFsm_Type()
)
cfprSysdebugCoreFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmCurrentFsm.setDescription("Cisco Firepower sysdebug:CoreFsm:currentFsm managed object property")
_CfprSysdebugCoreFsmDescrData_Type = SnmpAdminString
_CfprSysdebugCoreFsmDescrData_Object = MibTableColumn
cfprSysdebugCoreFsmDescrData = _CfprSysdebugCoreFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 6),
    _CfprSysdebugCoreFsmDescrData_Type()
)
cfprSysdebugCoreFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmDescrData.setDescription("Cisco Firepower sysdebug:CoreFsm:descr managed object property")
_CfprSysdebugCoreFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugCoreFsmFsmStatus_Object = MibTableColumn
cfprSysdebugCoreFsmFsmStatus = _CfprSysdebugCoreFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 7),
    _CfprSysdebugCoreFsmFsmStatus_Type()
)
cfprSysdebugCoreFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmFsmStatus.setDescription("Cisco Firepower sysdebug:CoreFsm:fsmStatus managed object property")
_CfprSysdebugCoreFsmProgress_Type = Gauge32
_CfprSysdebugCoreFsmProgress_Object = MibTableColumn
cfprSysdebugCoreFsmProgress = _CfprSysdebugCoreFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 8),
    _CfprSysdebugCoreFsmProgress_Type()
)
cfprSysdebugCoreFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmProgress.setDescription("Cisco Firepower sysdebug:CoreFsm:progress managed object property")
_CfprSysdebugCoreFsmRmtErrCode_Type = Gauge32
_CfprSysdebugCoreFsmRmtErrCode_Object = MibTableColumn
cfprSysdebugCoreFsmRmtErrCode = _CfprSysdebugCoreFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 9),
    _CfprSysdebugCoreFsmRmtErrCode_Type()
)
cfprSysdebugCoreFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtErrCode.setDescription("Cisco Firepower sysdebug:CoreFsm:rmtErrCode managed object property")
_CfprSysdebugCoreFsmRmtErrDescr_Type = SnmpAdminString
_CfprSysdebugCoreFsmRmtErrDescr_Object = MibTableColumn
cfprSysdebugCoreFsmRmtErrDescr = _CfprSysdebugCoreFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 10),
    _CfprSysdebugCoreFsmRmtErrDescr_Type()
)
cfprSysdebugCoreFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtErrDescr.setDescription("Cisco Firepower sysdebug:CoreFsm:rmtErrDescr managed object property")
_CfprSysdebugCoreFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugCoreFsmRmtRslt_Object = MibTableColumn
cfprSysdebugCoreFsmRmtRslt = _CfprSysdebugCoreFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 8, 1, 11),
    _CfprSysdebugCoreFsmRmtRslt_Type()
)
cfprSysdebugCoreFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmRmtRslt.setDescription("Cisco Firepower sysdebug:CoreFsm:rmtRslt managed object property")
_CfprSysdebugCoreFsmStageTable_Object = MibTable
cfprSysdebugCoreFsmStageTable = _CfprSysdebugCoreFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9)
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageTable.setDescription("Cisco Firepower sysdebug:CoreFsmStage managed object table")
_CfprSysdebugCoreFsmStageEntry_Object = MibTableRow
cfprSysdebugCoreFsmStageEntry = _CfprSysdebugCoreFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1)
)
cfprSysdebugCoreFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCoreFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageEntry.setDescription("Entry for the cfprSysdebugCoreFsmStageTable table.")
_CfprSysdebugCoreFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCoreFsmStageInstanceId_Object = MibTableColumn
cfprSysdebugCoreFsmStageInstanceId = _CfprSysdebugCoreFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1, 1),
    _CfprSysdebugCoreFsmStageInstanceId_Type()
)
cfprSysdebugCoreFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCoreFsmStageDn_Type = CfprManagedObjectDn
_CfprSysdebugCoreFsmStageDn_Object = MibTableColumn
cfprSysdebugCoreFsmStageDn = _CfprSysdebugCoreFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1, 2),
    _CfprSysdebugCoreFsmStageDn_Type()
)
cfprSysdebugCoreFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageDn.setDescription("Cisco Firepower sysdebug:CoreFsmStage:dn managed object property")
_CfprSysdebugCoreFsmStageRn_Type = SnmpAdminString
_CfprSysdebugCoreFsmStageRn_Object = MibTableColumn
cfprSysdebugCoreFsmStageRn = _CfprSysdebugCoreFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1, 3),
    _CfprSysdebugCoreFsmStageRn_Type()
)
cfprSysdebugCoreFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageRn.setDescription("Cisco Firepower sysdebug:CoreFsmStage:rn managed object property")
_CfprSysdebugCoreFsmStageDescrData_Type = SnmpAdminString
_CfprSysdebugCoreFsmStageDescrData_Object = MibTableColumn
cfprSysdebugCoreFsmStageDescrData = _CfprSysdebugCoreFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1, 4),
    _CfprSysdebugCoreFsmStageDescrData_Type()
)
cfprSysdebugCoreFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageDescrData.setDescription("Cisco Firepower sysdebug:CoreFsmStage:descr managed object property")
_CfprSysdebugCoreFsmStageLastUpdateTime_Type = DateAndTime
_CfprSysdebugCoreFsmStageLastUpdateTime_Object = MibTableColumn
cfprSysdebugCoreFsmStageLastUpdateTime = _CfprSysdebugCoreFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1, 5),
    _CfprSysdebugCoreFsmStageLastUpdateTime_Type()
)
cfprSysdebugCoreFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageLastUpdateTime.setDescription("Cisco Firepower sysdebug:CoreFsmStage:lastUpdateTime managed object property")
_CfprSysdebugCoreFsmStageName_Type = CfprSysdebugCoreFsmStageName
_CfprSysdebugCoreFsmStageName_Object = MibTableColumn
cfprSysdebugCoreFsmStageName = _CfprSysdebugCoreFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1, 6),
    _CfprSysdebugCoreFsmStageName_Type()
)
cfprSysdebugCoreFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageName.setDescription("Cisco Firepower sysdebug:CoreFsmStage:name managed object property")
_CfprSysdebugCoreFsmStageOrder_Type = Gauge32
_CfprSysdebugCoreFsmStageOrder_Object = MibTableColumn
cfprSysdebugCoreFsmStageOrder = _CfprSysdebugCoreFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1, 7),
    _CfprSysdebugCoreFsmStageOrder_Type()
)
cfprSysdebugCoreFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageOrder.setDescription("Cisco Firepower sysdebug:CoreFsmStage:order managed object property")
_CfprSysdebugCoreFsmStageRetry_Type = Gauge32
_CfprSysdebugCoreFsmStageRetry_Object = MibTableColumn
cfprSysdebugCoreFsmStageRetry = _CfprSysdebugCoreFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1, 8),
    _CfprSysdebugCoreFsmStageRetry_Type()
)
cfprSysdebugCoreFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageRetry.setDescription("Cisco Firepower sysdebug:CoreFsmStage:retry managed object property")
_CfprSysdebugCoreFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugCoreFsmStageStageStatus_Object = MibTableColumn
cfprSysdebugCoreFsmStageStageStatus = _CfprSysdebugCoreFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 9, 1, 9),
    _CfprSysdebugCoreFsmStageStageStatus_Type()
)
cfprSysdebugCoreFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmStageStageStatus.setDescription("Cisco Firepower sysdebug:CoreFsmStage:stageStatus managed object property")
_CfprSysdebugCoreFsmTaskTable_Object = MibTable
cfprSysdebugCoreFsmTaskTable = _CfprSysdebugCoreFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 10)
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskTable.setDescription("Cisco Firepower sysdebug:CoreFsmTask managed object table")
_CfprSysdebugCoreFsmTaskEntry_Object = MibTableRow
cfprSysdebugCoreFsmTaskEntry = _CfprSysdebugCoreFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 10, 1)
)
cfprSysdebugCoreFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCoreFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskEntry.setDescription("Entry for the cfprSysdebugCoreFsmTaskTable table.")
_CfprSysdebugCoreFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCoreFsmTaskInstanceId_Object = MibTableColumn
cfprSysdebugCoreFsmTaskInstanceId = _CfprSysdebugCoreFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 10, 1, 1),
    _CfprSysdebugCoreFsmTaskInstanceId_Type()
)
cfprSysdebugCoreFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCoreFsmTaskDn_Type = CfprManagedObjectDn
_CfprSysdebugCoreFsmTaskDn_Object = MibTableColumn
cfprSysdebugCoreFsmTaskDn = _CfprSysdebugCoreFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 10, 1, 2),
    _CfprSysdebugCoreFsmTaskDn_Type()
)
cfprSysdebugCoreFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskDn.setDescription("Cisco Firepower sysdebug:CoreFsmTask:dn managed object property")
_CfprSysdebugCoreFsmTaskRn_Type = SnmpAdminString
_CfprSysdebugCoreFsmTaskRn_Object = MibTableColumn
cfprSysdebugCoreFsmTaskRn = _CfprSysdebugCoreFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 10, 1, 3),
    _CfprSysdebugCoreFsmTaskRn_Type()
)
cfprSysdebugCoreFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskRn.setDescription("Cisco Firepower sysdebug:CoreFsmTask:rn managed object property")
_CfprSysdebugCoreFsmTaskCompletion_Type = CfprFsmCompletion
_CfprSysdebugCoreFsmTaskCompletion_Object = MibTableColumn
cfprSysdebugCoreFsmTaskCompletion = _CfprSysdebugCoreFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 10, 1, 4),
    _CfprSysdebugCoreFsmTaskCompletion_Type()
)
cfprSysdebugCoreFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskCompletion.setDescription("Cisco Firepower sysdebug:CoreFsmTask:completion managed object property")
_CfprSysdebugCoreFsmTaskFlags_Type = CfprFsmFlags
_CfprSysdebugCoreFsmTaskFlags_Object = MibTableColumn
cfprSysdebugCoreFsmTaskFlags = _CfprSysdebugCoreFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 10, 1, 5),
    _CfprSysdebugCoreFsmTaskFlags_Type()
)
cfprSysdebugCoreFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskFlags.setDescription("Cisco Firepower sysdebug:CoreFsmTask:flags managed object property")
_CfprSysdebugCoreFsmTaskItem_Type = CfprSysdebugCoreFsmTaskItem
_CfprSysdebugCoreFsmTaskItem_Object = MibTableColumn
cfprSysdebugCoreFsmTaskItem = _CfprSysdebugCoreFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 10, 1, 6),
    _CfprSysdebugCoreFsmTaskItem_Type()
)
cfprSysdebugCoreFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskItem.setDescription("Cisco Firepower sysdebug:CoreFsmTask:item managed object property")
_CfprSysdebugCoreFsmTaskSeqId_Type = Gauge32
_CfprSysdebugCoreFsmTaskSeqId_Object = MibTableColumn
cfprSysdebugCoreFsmTaskSeqId = _CfprSysdebugCoreFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 10, 1, 7),
    _CfprSysdebugCoreFsmTaskSeqId_Type()
)
cfprSysdebugCoreFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCoreFsmTaskSeqId.setDescription("Cisco Firepower sysdebug:CoreFsmTask:seqId managed object property")
_CfprSysdebugEpTable_Object = MibTable
cfprSysdebugEpTable = _CfprSysdebugEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 11)
)
if mibBuilder.loadTexts:
    cfprSysdebugEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugEpTable.setDescription("Cisco Firepower sysdebug:Ep managed object table")
_CfprSysdebugEpEntry_Object = MibTableRow
cfprSysdebugEpEntry = _CfprSysdebugEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 11, 1)
)
cfprSysdebugEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugEpEntry.setDescription("Entry for the cfprSysdebugEpTable table.")
_CfprSysdebugEpInstanceId_Type = CfprManagedObjectId
_CfprSysdebugEpInstanceId_Object = MibTableColumn
cfprSysdebugEpInstanceId = _CfprSysdebugEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 11, 1, 1),
    _CfprSysdebugEpInstanceId_Type()
)
cfprSysdebugEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugEpDn_Type = CfprManagedObjectDn
_CfprSysdebugEpDn_Object = MibTableColumn
cfprSysdebugEpDn = _CfprSysdebugEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 11, 1, 2),
    _CfprSysdebugEpDn_Type()
)
cfprSysdebugEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugEpDn.setDescription("Cisco Firepower sysdebug:Ep:dn managed object property")
_CfprSysdebugEpRn_Type = SnmpAdminString
_CfprSysdebugEpRn_Object = MibTableColumn
cfprSysdebugEpRn = _CfprSysdebugEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 11, 1, 3),
    _CfprSysdebugEpRn_Type()
)
cfprSysdebugEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugEpRn.setDescription("Cisco Firepower sysdebug:Ep:rn managed object property")
_CfprSysdebugLogControlDestinationFileTable_Object = MibTable
cfprSysdebugLogControlDestinationFileTable = _CfprSysdebugLogControlDestinationFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileTable.setDescription("Cisco Firepower sysdebug:LogControlDestinationFile managed object table")
_CfprSysdebugLogControlDestinationFileEntry_Object = MibTableRow
cfprSysdebugLogControlDestinationFileEntry = _CfprSysdebugLogControlDestinationFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12, 1)
)
cfprSysdebugLogControlDestinationFileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogControlDestinationFileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileEntry.setDescription("Entry for the cfprSysdebugLogControlDestinationFileTable table.")
_CfprSysdebugLogControlDestinationFileInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogControlDestinationFileInstanceId_Object = MibTableColumn
cfprSysdebugLogControlDestinationFileInstanceId = _CfprSysdebugLogControlDestinationFileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12, 1, 1),
    _CfprSysdebugLogControlDestinationFileInstanceId_Type()
)
cfprSysdebugLogControlDestinationFileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogControlDestinationFileDn_Type = CfprManagedObjectDn
_CfprSysdebugLogControlDestinationFileDn_Object = MibTableColumn
cfprSysdebugLogControlDestinationFileDn = _CfprSysdebugLogControlDestinationFileDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12, 1, 2),
    _CfprSysdebugLogControlDestinationFileDn_Type()
)
cfprSysdebugLogControlDestinationFileDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileDn.setDescription("Cisco Firepower sysdebug:LogControlDestinationFile:dn managed object property")
_CfprSysdebugLogControlDestinationFileRn_Type = SnmpAdminString
_CfprSysdebugLogControlDestinationFileRn_Object = MibTableColumn
cfprSysdebugLogControlDestinationFileRn = _CfprSysdebugLogControlDestinationFileRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12, 1, 3),
    _CfprSysdebugLogControlDestinationFileRn_Type()
)
cfprSysdebugLogControlDestinationFileRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileRn.setDescription("Cisco Firepower sysdebug:LogControlDestinationFile:rn managed object property")
_CfprSysdebugLogControlDestinationFileBackupCount_Type = Gauge32
_CfprSysdebugLogControlDestinationFileBackupCount_Object = MibTableColumn
cfprSysdebugLogControlDestinationFileBackupCount = _CfprSysdebugLogControlDestinationFileBackupCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12, 1, 4),
    _CfprSysdebugLogControlDestinationFileBackupCount_Type()
)
cfprSysdebugLogControlDestinationFileBackupCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileBackupCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileBackupCount.setDescription("Cisco Firepower sysdebug:LogControlDestinationFile:backupCount managed object property")
_CfprSysdebugLogControlDestinationFileDefaultLevel_Type = CfprSysdebugLogControlLevel
_CfprSysdebugLogControlDestinationFileDefaultLevel_Object = MibTableColumn
cfprSysdebugLogControlDestinationFileDefaultLevel = _CfprSysdebugLogControlDestinationFileDefaultLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12, 1, 5),
    _CfprSysdebugLogControlDestinationFileDefaultLevel_Type()
)
cfprSysdebugLogControlDestinationFileDefaultLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileDefaultLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileDefaultLevel.setDescription("Cisco Firepower sysdebug:LogControlDestinationFile:defaultLevel managed object property")
_CfprSysdebugLogControlDestinationFileDefaultSize_Type = Gauge32
_CfprSysdebugLogControlDestinationFileDefaultSize_Object = MibTableColumn
cfprSysdebugLogControlDestinationFileDefaultSize = _CfprSysdebugLogControlDestinationFileDefaultSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12, 1, 6),
    _CfprSysdebugLogControlDestinationFileDefaultSize_Type()
)
cfprSysdebugLogControlDestinationFileDefaultSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileDefaultSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileDefaultSize.setDescription("Cisco Firepower sysdebug:LogControlDestinationFile:defaultSize managed object property")
_CfprSysdebugLogControlDestinationFileLevel_Type = CfprSysdebugLogControlLevel
_CfprSysdebugLogControlDestinationFileLevel_Object = MibTableColumn
cfprSysdebugLogControlDestinationFileLevel = _CfprSysdebugLogControlDestinationFileLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12, 1, 7),
    _CfprSysdebugLogControlDestinationFileLevel_Type()
)
cfprSysdebugLogControlDestinationFileLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileLevel.setDescription("Cisco Firepower sysdebug:LogControlDestinationFile:level managed object property")
_CfprSysdebugLogControlDestinationFileSize_Type = Gauge32
_CfprSysdebugLogControlDestinationFileSize_Object = MibTableColumn
cfprSysdebugLogControlDestinationFileSize = _CfprSysdebugLogControlDestinationFileSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 12, 1, 8),
    _CfprSysdebugLogControlDestinationFileSize_Type()
)
cfprSysdebugLogControlDestinationFileSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationFileSize.setDescription("Cisco Firepower sysdebug:LogControlDestinationFile:size managed object property")
_CfprSysdebugLogControlDestinationSyslogTable_Object = MibTable
cfprSysdebugLogControlDestinationSyslogTable = _CfprSysdebugLogControlDestinationSyslogTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 13)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogTable.setDescription("Cisco Firepower sysdebug:LogControlDestinationSyslog managed object table")
_CfprSysdebugLogControlDestinationSyslogEntry_Object = MibTableRow
cfprSysdebugLogControlDestinationSyslogEntry = _CfprSysdebugLogControlDestinationSyslogEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 13, 1)
)
cfprSysdebugLogControlDestinationSyslogEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogControlDestinationSyslogInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogEntry.setDescription("Entry for the cfprSysdebugLogControlDestinationSyslogTable table.")
_CfprSysdebugLogControlDestinationSyslogInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogControlDestinationSyslogInstanceId_Object = MibTableColumn
cfprSysdebugLogControlDestinationSyslogInstanceId = _CfprSysdebugLogControlDestinationSyslogInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 13, 1, 1),
    _CfprSysdebugLogControlDestinationSyslogInstanceId_Type()
)
cfprSysdebugLogControlDestinationSyslogInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogControlDestinationSyslogDn_Type = CfprManagedObjectDn
_CfprSysdebugLogControlDestinationSyslogDn_Object = MibTableColumn
cfprSysdebugLogControlDestinationSyslogDn = _CfprSysdebugLogControlDestinationSyslogDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 13, 1, 2),
    _CfprSysdebugLogControlDestinationSyslogDn_Type()
)
cfprSysdebugLogControlDestinationSyslogDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogDn.setDescription("Cisco Firepower sysdebug:LogControlDestinationSyslog:dn managed object property")
_CfprSysdebugLogControlDestinationSyslogRn_Type = SnmpAdminString
_CfprSysdebugLogControlDestinationSyslogRn_Object = MibTableColumn
cfprSysdebugLogControlDestinationSyslogRn = _CfprSysdebugLogControlDestinationSyslogRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 13, 1, 3),
    _CfprSysdebugLogControlDestinationSyslogRn_Type()
)
cfprSysdebugLogControlDestinationSyslogRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogRn.setDescription("Cisco Firepower sysdebug:LogControlDestinationSyslog:rn managed object property")
_CfprSysdebugLogControlDestinationSyslogDefaultLevel_Type = CfprSysdebugLogControlLevel
_CfprSysdebugLogControlDestinationSyslogDefaultLevel_Object = MibTableColumn
cfprSysdebugLogControlDestinationSyslogDefaultLevel = _CfprSysdebugLogControlDestinationSyslogDefaultLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 13, 1, 4),
    _CfprSysdebugLogControlDestinationSyslogDefaultLevel_Type()
)
cfprSysdebugLogControlDestinationSyslogDefaultLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogDefaultLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogDefaultLevel.setDescription("Cisco Firepower sysdebug:LogControlDestinationSyslog:defaultLevel managed object property")
_CfprSysdebugLogControlDestinationSyslogLevel_Type = CfprSysdebugLogControlLevel
_CfprSysdebugLogControlDestinationSyslogLevel_Object = MibTableColumn
cfprSysdebugLogControlDestinationSyslogLevel = _CfprSysdebugLogControlDestinationSyslogLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 13, 1, 5),
    _CfprSysdebugLogControlDestinationSyslogLevel_Type()
)
cfprSysdebugLogControlDestinationSyslogLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDestinationSyslogLevel.setDescription("Cisco Firepower sysdebug:LogControlDestinationSyslog:level managed object property")
_CfprSysdebugLogControlDomainTable_Object = MibTable
cfprSysdebugLogControlDomainTable = _CfprSysdebugLogControlDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainTable.setDescription("Cisco Firepower sysdebug:LogControlDomain managed object table")
_CfprSysdebugLogControlDomainEntry_Object = MibTableRow
cfprSysdebugLogControlDomainEntry = _CfprSysdebugLogControlDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14, 1)
)
cfprSysdebugLogControlDomainEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogControlDomainInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainEntry.setDescription("Entry for the cfprSysdebugLogControlDomainTable table.")
_CfprSysdebugLogControlDomainInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogControlDomainInstanceId_Object = MibTableColumn
cfprSysdebugLogControlDomainInstanceId = _CfprSysdebugLogControlDomainInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14, 1, 1),
    _CfprSysdebugLogControlDomainInstanceId_Type()
)
cfprSysdebugLogControlDomainInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogControlDomainDn_Type = CfprManagedObjectDn
_CfprSysdebugLogControlDomainDn_Object = MibTableColumn
cfprSysdebugLogControlDomainDn = _CfprSysdebugLogControlDomainDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14, 1, 2),
    _CfprSysdebugLogControlDomainDn_Type()
)
cfprSysdebugLogControlDomainDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainDn.setDescription("Cisco Firepower sysdebug:LogControlDomain:dn managed object property")
_CfprSysdebugLogControlDomainRn_Type = SnmpAdminString
_CfprSysdebugLogControlDomainRn_Object = MibTableColumn
cfprSysdebugLogControlDomainRn = _CfprSysdebugLogControlDomainRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14, 1, 3),
    _CfprSysdebugLogControlDomainRn_Type()
)
cfprSysdebugLogControlDomainRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainRn.setDescription("Cisco Firepower sysdebug:LogControlDomain:rn managed object property")
_CfprSysdebugLogControlDomainLevel_Type = CfprSysdebugLogControlLevel
_CfprSysdebugLogControlDomainLevel_Object = MibTableColumn
cfprSysdebugLogControlDomainLevel = _CfprSysdebugLogControlDomainLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14, 1, 4),
    _CfprSysdebugLogControlDomainLevel_Type()
)
cfprSysdebugLogControlDomainLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainLevel.setDescription("Cisco Firepower sysdebug:LogControlDomain:level managed object property")
_CfprSysdebugLogControlDomainLevelFlag_Type = TruthValue
_CfprSysdebugLogControlDomainLevelFlag_Object = MibTableColumn
cfprSysdebugLogControlDomainLevelFlag = _CfprSysdebugLogControlDomainLevelFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14, 1, 5),
    _CfprSysdebugLogControlDomainLevelFlag_Type()
)
cfprSysdebugLogControlDomainLevelFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainLevelFlag.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainLevelFlag.setDescription("Cisco Firepower sysdebug:LogControlDomain:levelFlag managed object property")
_CfprSysdebugLogControlDomainName_Type = CfprSysdebugLogControlDomainEnum
_CfprSysdebugLogControlDomainName_Object = MibTableColumn
cfprSysdebugLogControlDomainName = _CfprSysdebugLogControlDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14, 1, 6),
    _CfprSysdebugLogControlDomainName_Type()
)
cfprSysdebugLogControlDomainName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainName.setDescription("Cisco Firepower sysdebug:LogControlDomain:name managed object property")
_CfprSysdebugLogControlDomainPersist_Type = TruthValue
_CfprSysdebugLogControlDomainPersist_Object = MibTableColumn
cfprSysdebugLogControlDomainPersist = _CfprSysdebugLogControlDomainPersist_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14, 1, 7),
    _CfprSysdebugLogControlDomainPersist_Type()
)
cfprSysdebugLogControlDomainPersist.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainPersist.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainPersist.setDescription("Cisco Firepower sysdebug:LogControlDomain:persist managed object property")
_CfprSysdebugLogControlDomainReset_Type = TruthValue
_CfprSysdebugLogControlDomainReset_Object = MibTableColumn
cfprSysdebugLogControlDomainReset = _CfprSysdebugLogControlDomainReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 14, 1, 8),
    _CfprSysdebugLogControlDomainReset_Type()
)
cfprSysdebugLogControlDomainReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainReset.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlDomainReset.setDescription("Cisco Firepower sysdebug:LogControlDomain:reset managed object property")
_CfprSysdebugLogControlEpTable_Object = MibTable
cfprSysdebugLogControlEpTable = _CfprSysdebugLogControlEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpTable.setDescription("Cisco Firepower sysdebug:LogControlEp managed object table")
_CfprSysdebugLogControlEpEntry_Object = MibTableRow
cfprSysdebugLogControlEpEntry = _CfprSysdebugLogControlEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1)
)
cfprSysdebugLogControlEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogControlEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpEntry.setDescription("Entry for the cfprSysdebugLogControlEpTable table.")
_CfprSysdebugLogControlEpInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogControlEpInstanceId_Object = MibTableColumn
cfprSysdebugLogControlEpInstanceId = _CfprSysdebugLogControlEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 1),
    _CfprSysdebugLogControlEpInstanceId_Type()
)
cfprSysdebugLogControlEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogControlEpDn_Type = CfprManagedObjectDn
_CfprSysdebugLogControlEpDn_Object = MibTableColumn
cfprSysdebugLogControlEpDn = _CfprSysdebugLogControlEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 2),
    _CfprSysdebugLogControlEpDn_Type()
)
cfprSysdebugLogControlEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpDn.setDescription("Cisco Firepower sysdebug:LogControlEp:dn managed object property")
_CfprSysdebugLogControlEpRn_Type = SnmpAdminString
_CfprSysdebugLogControlEpRn_Object = MibTableColumn
cfprSysdebugLogControlEpRn = _CfprSysdebugLogControlEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 3),
    _CfprSysdebugLogControlEpRn_Type()
)
cfprSysdebugLogControlEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpRn.setDescription("Cisco Firepower sysdebug:LogControlEp:rn managed object property")
_CfprSysdebugLogControlEpFsmDescr_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmDescr_Object = MibTableColumn
cfprSysdebugLogControlEpFsmDescr = _CfprSysdebugLogControlEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 4),
    _CfprSysdebugLogControlEpFsmDescr_Type()
)
cfprSysdebugLogControlEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmDescr.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmDescr managed object property")
_CfprSysdebugLogControlEpFsmPrev_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmPrev_Object = MibTableColumn
cfprSysdebugLogControlEpFsmPrev = _CfprSysdebugLogControlEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 5),
    _CfprSysdebugLogControlEpFsmPrev_Type()
)
cfprSysdebugLogControlEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmPrev.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmPrev managed object property")
_CfprSysdebugLogControlEpFsmProgr_Type = Gauge32
_CfprSysdebugLogControlEpFsmProgr_Object = MibTableColumn
cfprSysdebugLogControlEpFsmProgr = _CfprSysdebugLogControlEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 6),
    _CfprSysdebugLogControlEpFsmProgr_Type()
)
cfprSysdebugLogControlEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmProgr.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmProgr managed object property")
_CfprSysdebugLogControlEpFsmRmtInvErrCode_Type = Gauge32
_CfprSysdebugLogControlEpFsmRmtInvErrCode_Object = MibTableColumn
cfprSysdebugLogControlEpFsmRmtInvErrCode = _CfprSysdebugLogControlEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 7),
    _CfprSysdebugLogControlEpFsmRmtInvErrCode_Type()
)
cfprSysdebugLogControlEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtInvErrCode.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmRmtInvErrCode managed object property")
_CfprSysdebugLogControlEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprSysdebugLogControlEpFsmRmtInvErrDescr = _CfprSysdebugLogControlEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 8),
    _CfprSysdebugLogControlEpFsmRmtInvErrDescr_Type()
)
cfprSysdebugLogControlEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtInvErrDescr.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmRmtInvErrDescr managed object property")
_CfprSysdebugLogControlEpFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugLogControlEpFsmRmtInvRslt_Object = MibTableColumn
cfprSysdebugLogControlEpFsmRmtInvRslt = _CfprSysdebugLogControlEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 9),
    _CfprSysdebugLogControlEpFsmRmtInvRslt_Type()
)
cfprSysdebugLogControlEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtInvRslt.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmRmtInvRslt managed object property")
_CfprSysdebugLogControlEpFsmStageDescr_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmStageDescr_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageDescr = _CfprSysdebugLogControlEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 10),
    _CfprSysdebugLogControlEpFsmStageDescr_Type()
)
cfprSysdebugLogControlEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageDescr.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmStageDescr managed object property")
_CfprSysdebugLogControlEpFsmStamp_Type = DateAndTime
_CfprSysdebugLogControlEpFsmStamp_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStamp = _CfprSysdebugLogControlEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 11),
    _CfprSysdebugLogControlEpFsmStamp_Type()
)
cfprSysdebugLogControlEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStamp.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmStamp managed object property")
_CfprSysdebugLogControlEpFsmStatus_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmStatus_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStatus = _CfprSysdebugLogControlEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 12),
    _CfprSysdebugLogControlEpFsmStatus_Type()
)
cfprSysdebugLogControlEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStatus.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmStatus managed object property")
_CfprSysdebugLogControlEpFsmTry_Type = Gauge32
_CfprSysdebugLogControlEpFsmTry_Object = MibTableColumn
cfprSysdebugLogControlEpFsmTry = _CfprSysdebugLogControlEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 13),
    _CfprSysdebugLogControlEpFsmTry_Type()
)
cfprSysdebugLogControlEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTry.setDescription("Cisco Firepower sysdebug:LogControlEp:fsmTry managed object property")
_CfprSysdebugLogControlEpLevel_Type = CfprSysdebugLogControlLevel
_CfprSysdebugLogControlEpLevel_Object = MibTableColumn
cfprSysdebugLogControlEpLevel = _CfprSysdebugLogControlEpLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 14),
    _CfprSysdebugLogControlEpLevel_Type()
)
cfprSysdebugLogControlEpLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpLevel.setDescription("Cisco Firepower sysdebug:LogControlEp:level managed object property")
_CfprSysdebugLogControlEpLevelFlag_Type = TruthValue
_CfprSysdebugLogControlEpLevelFlag_Object = MibTableColumn
cfprSysdebugLogControlEpLevelFlag = _CfprSysdebugLogControlEpLevelFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 15),
    _CfprSysdebugLogControlEpLevelFlag_Type()
)
cfprSysdebugLogControlEpLevelFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpLevelFlag.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpLevelFlag.setDescription("Cisco Firepower sysdebug:LogControlEp:levelFlag managed object property")
_CfprSysdebugLogControlEpPersist_Type = TruthValue
_CfprSysdebugLogControlEpPersist_Object = MibTableColumn
cfprSysdebugLogControlEpPersist = _CfprSysdebugLogControlEpPersist_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 16),
    _CfprSysdebugLogControlEpPersist_Type()
)
cfprSysdebugLogControlEpPersist.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpPersist.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpPersist.setDescription("Cisco Firepower sysdebug:LogControlEp:persist managed object property")
_CfprSysdebugLogControlEpReset_Type = TruthValue
_CfprSysdebugLogControlEpReset_Object = MibTableColumn
cfprSysdebugLogControlEpReset = _CfprSysdebugLogControlEpReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 15, 1, 17),
    _CfprSysdebugLogControlEpReset_Type()
)
cfprSysdebugLogControlEpReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpReset.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpReset.setDescription("Cisco Firepower sysdebug:LogControlEp:reset managed object property")
_CfprSysdebugLogControlEpFsmTable_Object = MibTable
cfprSysdebugLogControlEpFsmTable = _CfprSysdebugLogControlEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTable.setDescription("Cisco Firepower sysdebug:LogControlEpFsm managed object table")
_CfprSysdebugLogControlEpFsmEntry_Object = MibTableRow
cfprSysdebugLogControlEpFsmEntry = _CfprSysdebugLogControlEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1)
)
cfprSysdebugLogControlEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogControlEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmEntry.setDescription("Entry for the cfprSysdebugLogControlEpFsmTable table.")
_CfprSysdebugLogControlEpFsmInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogControlEpFsmInstanceId_Object = MibTableColumn
cfprSysdebugLogControlEpFsmInstanceId = _CfprSysdebugLogControlEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 1),
    _CfprSysdebugLogControlEpFsmInstanceId_Type()
)
cfprSysdebugLogControlEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogControlEpFsmDn_Type = CfprManagedObjectDn
_CfprSysdebugLogControlEpFsmDn_Object = MibTableColumn
cfprSysdebugLogControlEpFsmDn = _CfprSysdebugLogControlEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 2),
    _CfprSysdebugLogControlEpFsmDn_Type()
)
cfprSysdebugLogControlEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmDn.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:dn managed object property")
_CfprSysdebugLogControlEpFsmRn_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmRn_Object = MibTableColumn
cfprSysdebugLogControlEpFsmRn = _CfprSysdebugLogControlEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 3),
    _CfprSysdebugLogControlEpFsmRn_Type()
)
cfprSysdebugLogControlEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRn.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:rn managed object property")
_CfprSysdebugLogControlEpFsmCompletionTime_Type = DateAndTime
_CfprSysdebugLogControlEpFsmCompletionTime_Object = MibTableColumn
cfprSysdebugLogControlEpFsmCompletionTime = _CfprSysdebugLogControlEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 4),
    _CfprSysdebugLogControlEpFsmCompletionTime_Type()
)
cfprSysdebugLogControlEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmCompletionTime.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:completionTime managed object property")
_CfprSysdebugLogControlEpFsmCurrentFsm_Type = CfprSysdebugLogControlEpFsmCurrentFsm
_CfprSysdebugLogControlEpFsmCurrentFsm_Object = MibTableColumn
cfprSysdebugLogControlEpFsmCurrentFsm = _CfprSysdebugLogControlEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 5),
    _CfprSysdebugLogControlEpFsmCurrentFsm_Type()
)
cfprSysdebugLogControlEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmCurrentFsm.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:currentFsm managed object property")
_CfprSysdebugLogControlEpFsmDescrData_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmDescrData_Object = MibTableColumn
cfprSysdebugLogControlEpFsmDescrData = _CfprSysdebugLogControlEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 6),
    _CfprSysdebugLogControlEpFsmDescrData_Type()
)
cfprSysdebugLogControlEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmDescrData.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:descr managed object property")
_CfprSysdebugLogControlEpFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugLogControlEpFsmFsmStatus_Object = MibTableColumn
cfprSysdebugLogControlEpFsmFsmStatus = _CfprSysdebugLogControlEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 7),
    _CfprSysdebugLogControlEpFsmFsmStatus_Type()
)
cfprSysdebugLogControlEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmFsmStatus.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:fsmStatus managed object property")
_CfprSysdebugLogControlEpFsmProgress_Type = Gauge32
_CfprSysdebugLogControlEpFsmProgress_Object = MibTableColumn
cfprSysdebugLogControlEpFsmProgress = _CfprSysdebugLogControlEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 8),
    _CfprSysdebugLogControlEpFsmProgress_Type()
)
cfprSysdebugLogControlEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmProgress.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:progress managed object property")
_CfprSysdebugLogControlEpFsmRmtErrCode_Type = Gauge32
_CfprSysdebugLogControlEpFsmRmtErrCode_Object = MibTableColumn
cfprSysdebugLogControlEpFsmRmtErrCode = _CfprSysdebugLogControlEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 9),
    _CfprSysdebugLogControlEpFsmRmtErrCode_Type()
)
cfprSysdebugLogControlEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtErrCode.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:rmtErrCode managed object property")
_CfprSysdebugLogControlEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmRmtErrDescr_Object = MibTableColumn
cfprSysdebugLogControlEpFsmRmtErrDescr = _CfprSysdebugLogControlEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 10),
    _CfprSysdebugLogControlEpFsmRmtErrDescr_Type()
)
cfprSysdebugLogControlEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtErrDescr.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:rmtErrDescr managed object property")
_CfprSysdebugLogControlEpFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugLogControlEpFsmRmtRslt_Object = MibTableColumn
cfprSysdebugLogControlEpFsmRmtRslt = _CfprSysdebugLogControlEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 16, 1, 11),
    _CfprSysdebugLogControlEpFsmRmtRslt_Type()
)
cfprSysdebugLogControlEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmRmtRslt.setDescription("Cisco Firepower sysdebug:LogControlEpFsm:rmtRslt managed object property")
_CfprSysdebugLogControlEpFsmStageTable_Object = MibTable
cfprSysdebugLogControlEpFsmStageTable = _CfprSysdebugLogControlEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageTable.setDescription("Cisco Firepower sysdebug:LogControlEpFsmStage managed object table")
_CfprSysdebugLogControlEpFsmStageEntry_Object = MibTableRow
cfprSysdebugLogControlEpFsmStageEntry = _CfprSysdebugLogControlEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1)
)
cfprSysdebugLogControlEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogControlEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageEntry.setDescription("Entry for the cfprSysdebugLogControlEpFsmStageTable table.")
_CfprSysdebugLogControlEpFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogControlEpFsmStageInstanceId_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageInstanceId = _CfprSysdebugLogControlEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1, 1),
    _CfprSysdebugLogControlEpFsmStageInstanceId_Type()
)
cfprSysdebugLogControlEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogControlEpFsmStageDn_Type = CfprManagedObjectDn
_CfprSysdebugLogControlEpFsmStageDn_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageDn = _CfprSysdebugLogControlEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1, 2),
    _CfprSysdebugLogControlEpFsmStageDn_Type()
)
cfprSysdebugLogControlEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageDn.setDescription("Cisco Firepower sysdebug:LogControlEpFsmStage:dn managed object property")
_CfprSysdebugLogControlEpFsmStageRn_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmStageRn_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageRn = _CfprSysdebugLogControlEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1, 3),
    _CfprSysdebugLogControlEpFsmStageRn_Type()
)
cfprSysdebugLogControlEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageRn.setDescription("Cisco Firepower sysdebug:LogControlEpFsmStage:rn managed object property")
_CfprSysdebugLogControlEpFsmStageDescrData_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmStageDescrData_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageDescrData = _CfprSysdebugLogControlEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1, 4),
    _CfprSysdebugLogControlEpFsmStageDescrData_Type()
)
cfprSysdebugLogControlEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageDescrData.setDescription("Cisco Firepower sysdebug:LogControlEpFsmStage:descr managed object property")
_CfprSysdebugLogControlEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprSysdebugLogControlEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageLastUpdateTime = _CfprSysdebugLogControlEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1, 5),
    _CfprSysdebugLogControlEpFsmStageLastUpdateTime_Type()
)
cfprSysdebugLogControlEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageLastUpdateTime.setDescription("Cisco Firepower sysdebug:LogControlEpFsmStage:lastUpdateTime managed object property")
_CfprSysdebugLogControlEpFsmStageName_Type = CfprSysdebugLogControlEpFsmStageName
_CfprSysdebugLogControlEpFsmStageName_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageName = _CfprSysdebugLogControlEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1, 6),
    _CfprSysdebugLogControlEpFsmStageName_Type()
)
cfprSysdebugLogControlEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageName.setDescription("Cisco Firepower sysdebug:LogControlEpFsmStage:name managed object property")
_CfprSysdebugLogControlEpFsmStageOrder_Type = Gauge32
_CfprSysdebugLogControlEpFsmStageOrder_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageOrder = _CfprSysdebugLogControlEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1, 7),
    _CfprSysdebugLogControlEpFsmStageOrder_Type()
)
cfprSysdebugLogControlEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageOrder.setDescription("Cisco Firepower sysdebug:LogControlEpFsmStage:order managed object property")
_CfprSysdebugLogControlEpFsmStageRetry_Type = Gauge32
_CfprSysdebugLogControlEpFsmStageRetry_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageRetry = _CfprSysdebugLogControlEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1, 8),
    _CfprSysdebugLogControlEpFsmStageRetry_Type()
)
cfprSysdebugLogControlEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageRetry.setDescription("Cisco Firepower sysdebug:LogControlEpFsmStage:retry managed object property")
_CfprSysdebugLogControlEpFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugLogControlEpFsmStageStageStatus_Object = MibTableColumn
cfprSysdebugLogControlEpFsmStageStageStatus = _CfprSysdebugLogControlEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 17, 1, 9),
    _CfprSysdebugLogControlEpFsmStageStageStatus_Type()
)
cfprSysdebugLogControlEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmStageStageStatus.setDescription("Cisco Firepower sysdebug:LogControlEpFsmStage:stageStatus managed object property")
_CfprSysdebugLogControlEpFsmTaskTable_Object = MibTable
cfprSysdebugLogControlEpFsmTaskTable = _CfprSysdebugLogControlEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 18)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskTable.setDescription("Cisco Firepower sysdebug:LogControlEpFsmTask managed object table")
_CfprSysdebugLogControlEpFsmTaskEntry_Object = MibTableRow
cfprSysdebugLogControlEpFsmTaskEntry = _CfprSysdebugLogControlEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 18, 1)
)
cfprSysdebugLogControlEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogControlEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskEntry.setDescription("Entry for the cfprSysdebugLogControlEpFsmTaskTable table.")
_CfprSysdebugLogControlEpFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogControlEpFsmTaskInstanceId_Object = MibTableColumn
cfprSysdebugLogControlEpFsmTaskInstanceId = _CfprSysdebugLogControlEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 18, 1, 1),
    _CfprSysdebugLogControlEpFsmTaskInstanceId_Type()
)
cfprSysdebugLogControlEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogControlEpFsmTaskDn_Type = CfprManagedObjectDn
_CfprSysdebugLogControlEpFsmTaskDn_Object = MibTableColumn
cfprSysdebugLogControlEpFsmTaskDn = _CfprSysdebugLogControlEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 18, 1, 2),
    _CfprSysdebugLogControlEpFsmTaskDn_Type()
)
cfprSysdebugLogControlEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskDn.setDescription("Cisco Firepower sysdebug:LogControlEpFsmTask:dn managed object property")
_CfprSysdebugLogControlEpFsmTaskRn_Type = SnmpAdminString
_CfprSysdebugLogControlEpFsmTaskRn_Object = MibTableColumn
cfprSysdebugLogControlEpFsmTaskRn = _CfprSysdebugLogControlEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 18, 1, 3),
    _CfprSysdebugLogControlEpFsmTaskRn_Type()
)
cfprSysdebugLogControlEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskRn.setDescription("Cisco Firepower sysdebug:LogControlEpFsmTask:rn managed object property")
_CfprSysdebugLogControlEpFsmTaskCompletion_Type = CfprFsmCompletion
_CfprSysdebugLogControlEpFsmTaskCompletion_Object = MibTableColumn
cfprSysdebugLogControlEpFsmTaskCompletion = _CfprSysdebugLogControlEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 18, 1, 4),
    _CfprSysdebugLogControlEpFsmTaskCompletion_Type()
)
cfprSysdebugLogControlEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskCompletion.setDescription("Cisco Firepower sysdebug:LogControlEpFsmTask:completion managed object property")
_CfprSysdebugLogControlEpFsmTaskFlags_Type = CfprFsmFlags
_CfprSysdebugLogControlEpFsmTaskFlags_Object = MibTableColumn
cfprSysdebugLogControlEpFsmTaskFlags = _CfprSysdebugLogControlEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 18, 1, 5),
    _CfprSysdebugLogControlEpFsmTaskFlags_Type()
)
cfprSysdebugLogControlEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskFlags.setDescription("Cisco Firepower sysdebug:LogControlEpFsmTask:flags managed object property")
_CfprSysdebugLogControlEpFsmTaskItem_Type = CfprSysdebugLogControlEpFsmTaskItem
_CfprSysdebugLogControlEpFsmTaskItem_Object = MibTableColumn
cfprSysdebugLogControlEpFsmTaskItem = _CfprSysdebugLogControlEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 18, 1, 6),
    _CfprSysdebugLogControlEpFsmTaskItem_Type()
)
cfprSysdebugLogControlEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskItem.setDescription("Cisco Firepower sysdebug:LogControlEpFsmTask:item managed object property")
_CfprSysdebugLogControlEpFsmTaskSeqId_Type = Gauge32
_CfprSysdebugLogControlEpFsmTaskSeqId_Object = MibTableColumn
cfprSysdebugLogControlEpFsmTaskSeqId = _CfprSysdebugLogControlEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 18, 1, 7),
    _CfprSysdebugLogControlEpFsmTaskSeqId_Type()
)
cfprSysdebugLogControlEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlEpFsmTaskSeqId.setDescription("Cisco Firepower sysdebug:LogControlEpFsmTask:seqId managed object property")
_CfprSysdebugLogControlModuleTable_Object = MibTable
cfprSysdebugLogControlModuleTable = _CfprSysdebugLogControlModuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 19)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleTable.setDescription("Cisco Firepower sysdebug:LogControlModule managed object table")
_CfprSysdebugLogControlModuleEntry_Object = MibTableRow
cfprSysdebugLogControlModuleEntry = _CfprSysdebugLogControlModuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 19, 1)
)
cfprSysdebugLogControlModuleEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogControlModuleInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleEntry.setDescription("Entry for the cfprSysdebugLogControlModuleTable table.")
_CfprSysdebugLogControlModuleInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogControlModuleInstanceId_Object = MibTableColumn
cfprSysdebugLogControlModuleInstanceId = _CfprSysdebugLogControlModuleInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 19, 1, 1),
    _CfprSysdebugLogControlModuleInstanceId_Type()
)
cfprSysdebugLogControlModuleInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogControlModuleDn_Type = CfprManagedObjectDn
_CfprSysdebugLogControlModuleDn_Object = MibTableColumn
cfprSysdebugLogControlModuleDn = _CfprSysdebugLogControlModuleDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 19, 1, 2),
    _CfprSysdebugLogControlModuleDn_Type()
)
cfprSysdebugLogControlModuleDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleDn.setDescription("Cisco Firepower sysdebug:LogControlModule:dn managed object property")
_CfprSysdebugLogControlModuleRn_Type = SnmpAdminString
_CfprSysdebugLogControlModuleRn_Object = MibTableColumn
cfprSysdebugLogControlModuleRn = _CfprSysdebugLogControlModuleRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 19, 1, 3),
    _CfprSysdebugLogControlModuleRn_Type()
)
cfprSysdebugLogControlModuleRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleRn.setDescription("Cisco Firepower sysdebug:LogControlModule:rn managed object property")
_CfprSysdebugLogControlModuleDefaultLevel_Type = CfprSysdebugLogControlLevel
_CfprSysdebugLogControlModuleDefaultLevel_Object = MibTableColumn
cfprSysdebugLogControlModuleDefaultLevel = _CfprSysdebugLogControlModuleDefaultLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 19, 1, 4),
    _CfprSysdebugLogControlModuleDefaultLevel_Type()
)
cfprSysdebugLogControlModuleDefaultLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleDefaultLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleDefaultLevel.setDescription("Cisco Firepower sysdebug:LogControlModule:defaultLevel managed object property")
_CfprSysdebugLogControlModuleLevel_Type = CfprSysdebugLogControlLevel
_CfprSysdebugLogControlModuleLevel_Object = MibTableColumn
cfprSysdebugLogControlModuleLevel = _CfprSysdebugLogControlModuleLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 19, 1, 5),
    _CfprSysdebugLogControlModuleLevel_Type()
)
cfprSysdebugLogControlModuleLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleLevel.setDescription("Cisco Firepower sysdebug:LogControlModule:level managed object property")
_CfprSysdebugLogControlModuleName_Type = SnmpAdminString
_CfprSysdebugLogControlModuleName_Object = MibTableColumn
cfprSysdebugLogControlModuleName = _CfprSysdebugLogControlModuleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 19, 1, 6),
    _CfprSysdebugLogControlModuleName_Type()
)
cfprSysdebugLogControlModuleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleName.setDescription("Cisco Firepower sysdebug:LogControlModule:name managed object property")
_CfprSysdebugLogControlModuleReset_Type = TruthValue
_CfprSysdebugLogControlModuleReset_Object = MibTableColumn
cfprSysdebugLogControlModuleReset = _CfprSysdebugLogControlModuleReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 19, 1, 7),
    _CfprSysdebugLogControlModuleReset_Type()
)
cfprSysdebugLogControlModuleReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleReset.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogControlModuleReset.setDescription("Cisco Firepower sysdebug:LogControlModule:reset managed object property")
_CfprSysdebugLogExportPolicyTable_Object = MibTable
cfprSysdebugLogExportPolicyTable = _CfprSysdebugLogExportPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyTable.setDescription("Cisco Firepower sysdebug:LogExportPolicy managed object table")
_CfprSysdebugLogExportPolicyEntry_Object = MibTableRow
cfprSysdebugLogExportPolicyEntry = _CfprSysdebugLogExportPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1)
)
cfprSysdebugLogExportPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogExportPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyEntry.setDescription("Entry for the cfprSysdebugLogExportPolicyTable table.")
_CfprSysdebugLogExportPolicyInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogExportPolicyInstanceId_Object = MibTableColumn
cfprSysdebugLogExportPolicyInstanceId = _CfprSysdebugLogExportPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 1),
    _CfprSysdebugLogExportPolicyInstanceId_Type()
)
cfprSysdebugLogExportPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogExportPolicyDn_Type = CfprManagedObjectDn
_CfprSysdebugLogExportPolicyDn_Object = MibTableColumn
cfprSysdebugLogExportPolicyDn = _CfprSysdebugLogExportPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 2),
    _CfprSysdebugLogExportPolicyDn_Type()
)
cfprSysdebugLogExportPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyDn.setDescription("Cisco Firepower sysdebug:LogExportPolicy:dn managed object property")
_CfprSysdebugLogExportPolicyRn_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyRn_Object = MibTableColumn
cfprSysdebugLogExportPolicyRn = _CfprSysdebugLogExportPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 3),
    _CfprSysdebugLogExportPolicyRn_Type()
)
cfprSysdebugLogExportPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyRn.setDescription("Cisco Firepower sysdebug:LogExportPolicy:rn managed object property")
_CfprSysdebugLogExportPolicyAdminState_Type = CfprCommClientAdminState
_CfprSysdebugLogExportPolicyAdminState_Object = MibTableColumn
cfprSysdebugLogExportPolicyAdminState = _CfprSysdebugLogExportPolicyAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 4),
    _CfprSysdebugLogExportPolicyAdminState_Type()
)
cfprSysdebugLogExportPolicyAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyAdminState.setDescription("Cisco Firepower sysdebug:LogExportPolicy:adminState managed object property")
_CfprSysdebugLogExportPolicyDescr_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyDescr_Object = MibTableColumn
cfprSysdebugLogExportPolicyDescr = _CfprSysdebugLogExportPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 5),
    _CfprSysdebugLogExportPolicyDescr_Type()
)
cfprSysdebugLogExportPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyDescr.setDescription("Cisco Firepower sysdebug:LogExportPolicy:descr managed object property")
_CfprSysdebugLogExportPolicyFsmDescr_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmDescr_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmDescr = _CfprSysdebugLogExportPolicyFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 6),
    _CfprSysdebugLogExportPolicyFsmDescr_Type()
)
cfprSysdebugLogExportPolicyFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmDescr.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmDescr managed object property")
_CfprSysdebugLogExportPolicyFsmPrev_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmPrev_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmPrev = _CfprSysdebugLogExportPolicyFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 7),
    _CfprSysdebugLogExportPolicyFsmPrev_Type()
)
cfprSysdebugLogExportPolicyFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmPrev.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmPrev managed object property")
_CfprSysdebugLogExportPolicyFsmProgr_Type = Gauge32
_CfprSysdebugLogExportPolicyFsmProgr_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmProgr = _CfprSysdebugLogExportPolicyFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 8),
    _CfprSysdebugLogExportPolicyFsmProgr_Type()
)
cfprSysdebugLogExportPolicyFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmProgr.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmProgr managed object property")
_CfprSysdebugLogExportPolicyFsmRmtInvErrCode_Type = Gauge32
_CfprSysdebugLogExportPolicyFsmRmtInvErrCode_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmRmtInvErrCode = _CfprSysdebugLogExportPolicyFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 9),
    _CfprSysdebugLogExportPolicyFsmRmtInvErrCode_Type()
)
cfprSysdebugLogExportPolicyFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtInvErrCode.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmRmtInvErrCode managed object property")
_CfprSysdebugLogExportPolicyFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmRmtInvErrDescr_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmRmtInvErrDescr = _CfprSysdebugLogExportPolicyFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 10),
    _CfprSysdebugLogExportPolicyFsmRmtInvErrDescr_Type()
)
cfprSysdebugLogExportPolicyFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtInvErrDescr.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmRmtInvErrDescr managed object property")
_CfprSysdebugLogExportPolicyFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugLogExportPolicyFsmRmtInvRslt_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmRmtInvRslt = _CfprSysdebugLogExportPolicyFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 11),
    _CfprSysdebugLogExportPolicyFsmRmtInvRslt_Type()
)
cfprSysdebugLogExportPolicyFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtInvRslt.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmRmtInvRslt managed object property")
_CfprSysdebugLogExportPolicyFsmStageDescr_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmStageDescr_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageDescr = _CfprSysdebugLogExportPolicyFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 12),
    _CfprSysdebugLogExportPolicyFsmStageDescr_Type()
)
cfprSysdebugLogExportPolicyFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageDescr.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmStageDescr managed object property")
_CfprSysdebugLogExportPolicyFsmStamp_Type = DateAndTime
_CfprSysdebugLogExportPolicyFsmStamp_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStamp = _CfprSysdebugLogExportPolicyFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 13),
    _CfprSysdebugLogExportPolicyFsmStamp_Type()
)
cfprSysdebugLogExportPolicyFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStamp.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmStamp managed object property")
_CfprSysdebugLogExportPolicyFsmStatus_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmStatus_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStatus = _CfprSysdebugLogExportPolicyFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 14),
    _CfprSysdebugLogExportPolicyFsmStatus_Type()
)
cfprSysdebugLogExportPolicyFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStatus.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmStatus managed object property")
_CfprSysdebugLogExportPolicyFsmTry_Type = Gauge32
_CfprSysdebugLogExportPolicyFsmTry_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmTry = _CfprSysdebugLogExportPolicyFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 15),
    _CfprSysdebugLogExportPolicyFsmTry_Type()
)
cfprSysdebugLogExportPolicyFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTry.setDescription("Cisco Firepower sysdebug:LogExportPolicy:fsmTry managed object property")
_CfprSysdebugLogExportPolicyHostname_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyHostname_Object = MibTableColumn
cfprSysdebugLogExportPolicyHostname = _CfprSysdebugLogExportPolicyHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 16),
    _CfprSysdebugLogExportPolicyHostname_Type()
)
cfprSysdebugLogExportPolicyHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyHostname.setDescription("Cisco Firepower sysdebug:LogExportPolicy:hostname managed object property")
_CfprSysdebugLogExportPolicyIntId_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyIntId_Object = MibTableColumn
cfprSysdebugLogExportPolicyIntId = _CfprSysdebugLogExportPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 17),
    _CfprSysdebugLogExportPolicyIntId_Type()
)
cfprSysdebugLogExportPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyIntId.setDescription("Cisco Firepower sysdebug:LogExportPolicy:intId managed object property")
_CfprSysdebugLogExportPolicyName_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyName_Object = MibTableColumn
cfprSysdebugLogExportPolicyName = _CfprSysdebugLogExportPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 18),
    _CfprSysdebugLogExportPolicyName_Type()
)
cfprSysdebugLogExportPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyName.setDescription("Cisco Firepower sysdebug:LogExportPolicy:name managed object property")
_CfprSysdebugLogExportPolicyPasswordlessSsh_Type = TruthValue
_CfprSysdebugLogExportPolicyPasswordlessSsh_Object = MibTableColumn
cfprSysdebugLogExportPolicyPasswordlessSsh = _CfprSysdebugLogExportPolicyPasswordlessSsh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 19),
    _CfprSysdebugLogExportPolicyPasswordlessSsh_Type()
)
cfprSysdebugLogExportPolicyPasswordlessSsh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPasswordlessSsh.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPasswordlessSsh.setDescription("Cisco Firepower sysdebug:LogExportPolicy:passwordlessSsh managed object property")
_CfprSysdebugLogExportPolicyPath_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyPath_Object = MibTableColumn
cfprSysdebugLogExportPolicyPath = _CfprSysdebugLogExportPolicyPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 20),
    _CfprSysdebugLogExportPolicyPath_Type()
)
cfprSysdebugLogExportPolicyPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPath.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPath.setDescription("Cisco Firepower sysdebug:LogExportPolicy:path managed object property")
_CfprSysdebugLogExportPolicyPolicyLevel_Type = Gauge32
_CfprSysdebugLogExportPolicyPolicyLevel_Object = MibTableColumn
cfprSysdebugLogExportPolicyPolicyLevel = _CfprSysdebugLogExportPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 21),
    _CfprSysdebugLogExportPolicyPolicyLevel_Type()
)
cfprSysdebugLogExportPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPolicyLevel.setDescription("Cisco Firepower sysdebug:LogExportPolicy:policyLevel managed object property")
_CfprSysdebugLogExportPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprSysdebugLogExportPolicyPolicyOwner_Object = MibTableColumn
cfprSysdebugLogExportPolicyPolicyOwner = _CfprSysdebugLogExportPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 22),
    _CfprSysdebugLogExportPolicyPolicyOwner_Type()
)
cfprSysdebugLogExportPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPolicyOwner.setDescription("Cisco Firepower sysdebug:LogExportPolicy:policyOwner managed object property")
_CfprSysdebugLogExportPolicyPostAction_Type = CfprSysfileExporterPostAction
_CfprSysdebugLogExportPolicyPostAction_Object = MibTableColumn
cfprSysdebugLogExportPolicyPostAction = _CfprSysdebugLogExportPolicyPostAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 23),
    _CfprSysdebugLogExportPolicyPostAction_Type()
)
cfprSysdebugLogExportPolicyPostAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPostAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPostAction.setDescription("Cisco Firepower sysdebug:LogExportPolicy:postAction managed object property")
_CfprSysdebugLogExportPolicyProto_Type = CfprSysdebugLogExportPolicyProto
_CfprSysdebugLogExportPolicyProto_Object = MibTableColumn
cfprSysdebugLogExportPolicyProto = _CfprSysdebugLogExportPolicyProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 24),
    _CfprSysdebugLogExportPolicyProto_Type()
)
cfprSysdebugLogExportPolicyProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyProto.setDescription("Cisco Firepower sysdebug:LogExportPolicy:proto managed object property")
_CfprSysdebugLogExportPolicyPwd_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyPwd_Object = MibTableColumn
cfprSysdebugLogExportPolicyPwd = _CfprSysdebugLogExportPolicyPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 25),
    _CfprSysdebugLogExportPolicyPwd_Type()
)
cfprSysdebugLogExportPolicyPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyPwd.setDescription("Cisco Firepower sysdebug:LogExportPolicy:pwd managed object property")
_CfprSysdebugLogExportPolicyUser_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyUser_Object = MibTableColumn
cfprSysdebugLogExportPolicyUser = _CfprSysdebugLogExportPolicyUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 20, 1, 26),
    _CfprSysdebugLogExportPolicyUser_Type()
)
cfprSysdebugLogExportPolicyUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyUser.setDescription("Cisco Firepower sysdebug:LogExportPolicy:user managed object property")
_CfprSysdebugLogExportPolicyFsmTable_Object = MibTable
cfprSysdebugLogExportPolicyFsmTable = _CfprSysdebugLogExportPolicyFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTable.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm managed object table")
_CfprSysdebugLogExportPolicyFsmEntry_Object = MibTableRow
cfprSysdebugLogExportPolicyFsmEntry = _CfprSysdebugLogExportPolicyFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1)
)
cfprSysdebugLogExportPolicyFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogExportPolicyFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmEntry.setDescription("Entry for the cfprSysdebugLogExportPolicyFsmTable table.")
_CfprSysdebugLogExportPolicyFsmInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogExportPolicyFsmInstanceId_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmInstanceId = _CfprSysdebugLogExportPolicyFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 1),
    _CfprSysdebugLogExportPolicyFsmInstanceId_Type()
)
cfprSysdebugLogExportPolicyFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogExportPolicyFsmDn_Type = CfprManagedObjectDn
_CfprSysdebugLogExportPolicyFsmDn_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmDn = _CfprSysdebugLogExportPolicyFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 2),
    _CfprSysdebugLogExportPolicyFsmDn_Type()
)
cfprSysdebugLogExportPolicyFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmDn.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:dn managed object property")
_CfprSysdebugLogExportPolicyFsmRn_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmRn_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmRn = _CfprSysdebugLogExportPolicyFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 3),
    _CfprSysdebugLogExportPolicyFsmRn_Type()
)
cfprSysdebugLogExportPolicyFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRn.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:rn managed object property")
_CfprSysdebugLogExportPolicyFsmCompletionTime_Type = DateAndTime
_CfprSysdebugLogExportPolicyFsmCompletionTime_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmCompletionTime = _CfprSysdebugLogExportPolicyFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 4),
    _CfprSysdebugLogExportPolicyFsmCompletionTime_Type()
)
cfprSysdebugLogExportPolicyFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmCompletionTime.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:completionTime managed object property")
_CfprSysdebugLogExportPolicyFsmCurrentFsm_Type = CfprSysdebugLogExportPolicyFsmCurrentFsm
_CfprSysdebugLogExportPolicyFsmCurrentFsm_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmCurrentFsm = _CfprSysdebugLogExportPolicyFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 5),
    _CfprSysdebugLogExportPolicyFsmCurrentFsm_Type()
)
cfprSysdebugLogExportPolicyFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmCurrentFsm.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:currentFsm managed object property")
_CfprSysdebugLogExportPolicyFsmDescrData_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmDescrData_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmDescrData = _CfprSysdebugLogExportPolicyFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 6),
    _CfprSysdebugLogExportPolicyFsmDescrData_Type()
)
cfprSysdebugLogExportPolicyFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmDescrData.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:descr managed object property")
_CfprSysdebugLogExportPolicyFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugLogExportPolicyFsmFsmStatus_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmFsmStatus = _CfprSysdebugLogExportPolicyFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 7),
    _CfprSysdebugLogExportPolicyFsmFsmStatus_Type()
)
cfprSysdebugLogExportPolicyFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmFsmStatus.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:fsmStatus managed object property")
_CfprSysdebugLogExportPolicyFsmProgress_Type = Gauge32
_CfprSysdebugLogExportPolicyFsmProgress_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmProgress = _CfprSysdebugLogExportPolicyFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 8),
    _CfprSysdebugLogExportPolicyFsmProgress_Type()
)
cfprSysdebugLogExportPolicyFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmProgress.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:progress managed object property")
_CfprSysdebugLogExportPolicyFsmRmtErrCode_Type = Gauge32
_CfprSysdebugLogExportPolicyFsmRmtErrCode_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmRmtErrCode = _CfprSysdebugLogExportPolicyFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 9),
    _CfprSysdebugLogExportPolicyFsmRmtErrCode_Type()
)
cfprSysdebugLogExportPolicyFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtErrCode.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:rmtErrCode managed object property")
_CfprSysdebugLogExportPolicyFsmRmtErrDescr_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmRmtErrDescr_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmRmtErrDescr = _CfprSysdebugLogExportPolicyFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 10),
    _CfprSysdebugLogExportPolicyFsmRmtErrDescr_Type()
)
cfprSysdebugLogExportPolicyFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtErrDescr.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:rmtErrDescr managed object property")
_CfprSysdebugLogExportPolicyFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugLogExportPolicyFsmRmtRslt_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmRmtRslt = _CfprSysdebugLogExportPolicyFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 21, 1, 11),
    _CfprSysdebugLogExportPolicyFsmRmtRslt_Type()
)
cfprSysdebugLogExportPolicyFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmRmtRslt.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsm:rmtRslt managed object property")
_CfprSysdebugLogExportPolicyFsmStageTable_Object = MibTable
cfprSysdebugLogExportPolicyFsmStageTable = _CfprSysdebugLogExportPolicyFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageTable.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmStage managed object table")
_CfprSysdebugLogExportPolicyFsmStageEntry_Object = MibTableRow
cfprSysdebugLogExportPolicyFsmStageEntry = _CfprSysdebugLogExportPolicyFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1)
)
cfprSysdebugLogExportPolicyFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogExportPolicyFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageEntry.setDescription("Entry for the cfprSysdebugLogExportPolicyFsmStageTable table.")
_CfprSysdebugLogExportPolicyFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogExportPolicyFsmStageInstanceId_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageInstanceId = _CfprSysdebugLogExportPolicyFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1, 1),
    _CfprSysdebugLogExportPolicyFsmStageInstanceId_Type()
)
cfprSysdebugLogExportPolicyFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogExportPolicyFsmStageDn_Type = CfprManagedObjectDn
_CfprSysdebugLogExportPolicyFsmStageDn_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageDn = _CfprSysdebugLogExportPolicyFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1, 2),
    _CfprSysdebugLogExportPolicyFsmStageDn_Type()
)
cfprSysdebugLogExportPolicyFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageDn.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmStage:dn managed object property")
_CfprSysdebugLogExportPolicyFsmStageRn_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmStageRn_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageRn = _CfprSysdebugLogExportPolicyFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1, 3),
    _CfprSysdebugLogExportPolicyFsmStageRn_Type()
)
cfprSysdebugLogExportPolicyFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageRn.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmStage:rn managed object property")
_CfprSysdebugLogExportPolicyFsmStageDescrData_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmStageDescrData_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageDescrData = _CfprSysdebugLogExportPolicyFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1, 4),
    _CfprSysdebugLogExportPolicyFsmStageDescrData_Type()
)
cfprSysdebugLogExportPolicyFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageDescrData.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmStage:descr managed object property")
_CfprSysdebugLogExportPolicyFsmStageLastUpdateTime_Type = DateAndTime
_CfprSysdebugLogExportPolicyFsmStageLastUpdateTime_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageLastUpdateTime = _CfprSysdebugLogExportPolicyFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1, 5),
    _CfprSysdebugLogExportPolicyFsmStageLastUpdateTime_Type()
)
cfprSysdebugLogExportPolicyFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageLastUpdateTime.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmStage:lastUpdateTime managed object property")
_CfprSysdebugLogExportPolicyFsmStageName_Type = CfprSysdebugLogExportPolicyFsmStageName
_CfprSysdebugLogExportPolicyFsmStageName_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageName = _CfprSysdebugLogExportPolicyFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1, 6),
    _CfprSysdebugLogExportPolicyFsmStageName_Type()
)
cfprSysdebugLogExportPolicyFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageName.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmStage:name managed object property")
_CfprSysdebugLogExportPolicyFsmStageOrder_Type = Gauge32
_CfprSysdebugLogExportPolicyFsmStageOrder_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageOrder = _CfprSysdebugLogExportPolicyFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1, 7),
    _CfprSysdebugLogExportPolicyFsmStageOrder_Type()
)
cfprSysdebugLogExportPolicyFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageOrder.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmStage:order managed object property")
_CfprSysdebugLogExportPolicyFsmStageRetry_Type = Gauge32
_CfprSysdebugLogExportPolicyFsmStageRetry_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageRetry = _CfprSysdebugLogExportPolicyFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1, 8),
    _CfprSysdebugLogExportPolicyFsmStageRetry_Type()
)
cfprSysdebugLogExportPolicyFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageRetry.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmStage:retry managed object property")
_CfprSysdebugLogExportPolicyFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugLogExportPolicyFsmStageStageStatus_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmStageStageStatus = _CfprSysdebugLogExportPolicyFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 22, 1, 9),
    _CfprSysdebugLogExportPolicyFsmStageStageStatus_Type()
)
cfprSysdebugLogExportPolicyFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmStageStageStatus.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmStage:stageStatus managed object property")
_CfprSysdebugLogExportPolicyFsmTaskTable_Object = MibTable
cfprSysdebugLogExportPolicyFsmTaskTable = _CfprSysdebugLogExportPolicyFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 23)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskTable.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmTask managed object table")
_CfprSysdebugLogExportPolicyFsmTaskEntry_Object = MibTableRow
cfprSysdebugLogExportPolicyFsmTaskEntry = _CfprSysdebugLogExportPolicyFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 23, 1)
)
cfprSysdebugLogExportPolicyFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogExportPolicyFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskEntry.setDescription("Entry for the cfprSysdebugLogExportPolicyFsmTaskTable table.")
_CfprSysdebugLogExportPolicyFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogExportPolicyFsmTaskInstanceId_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmTaskInstanceId = _CfprSysdebugLogExportPolicyFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 23, 1, 1),
    _CfprSysdebugLogExportPolicyFsmTaskInstanceId_Type()
)
cfprSysdebugLogExportPolicyFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogExportPolicyFsmTaskDn_Type = CfprManagedObjectDn
_CfprSysdebugLogExportPolicyFsmTaskDn_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmTaskDn = _CfprSysdebugLogExportPolicyFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 23, 1, 2),
    _CfprSysdebugLogExportPolicyFsmTaskDn_Type()
)
cfprSysdebugLogExportPolicyFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskDn.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmTask:dn managed object property")
_CfprSysdebugLogExportPolicyFsmTaskRn_Type = SnmpAdminString
_CfprSysdebugLogExportPolicyFsmTaskRn_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmTaskRn = _CfprSysdebugLogExportPolicyFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 23, 1, 3),
    _CfprSysdebugLogExportPolicyFsmTaskRn_Type()
)
cfprSysdebugLogExportPolicyFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskRn.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmTask:rn managed object property")
_CfprSysdebugLogExportPolicyFsmTaskCompletion_Type = CfprFsmCompletion
_CfprSysdebugLogExportPolicyFsmTaskCompletion_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmTaskCompletion = _CfprSysdebugLogExportPolicyFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 23, 1, 4),
    _CfprSysdebugLogExportPolicyFsmTaskCompletion_Type()
)
cfprSysdebugLogExportPolicyFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskCompletion.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmTask:completion managed object property")
_CfprSysdebugLogExportPolicyFsmTaskFlags_Type = CfprFsmFlags
_CfprSysdebugLogExportPolicyFsmTaskFlags_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmTaskFlags = _CfprSysdebugLogExportPolicyFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 23, 1, 5),
    _CfprSysdebugLogExportPolicyFsmTaskFlags_Type()
)
cfprSysdebugLogExportPolicyFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskFlags.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmTask:flags managed object property")
_CfprSysdebugLogExportPolicyFsmTaskItem_Type = CfprSysdebugLogExportPolicyFsmTaskItem
_CfprSysdebugLogExportPolicyFsmTaskItem_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmTaskItem = _CfprSysdebugLogExportPolicyFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 23, 1, 6),
    _CfprSysdebugLogExportPolicyFsmTaskItem_Type()
)
cfprSysdebugLogExportPolicyFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskItem.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmTask:item managed object property")
_CfprSysdebugLogExportPolicyFsmTaskSeqId_Type = Gauge32
_CfprSysdebugLogExportPolicyFsmTaskSeqId_Object = MibTableColumn
cfprSysdebugLogExportPolicyFsmTaskSeqId = _CfprSysdebugLogExportPolicyFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 23, 1, 7),
    _CfprSysdebugLogExportPolicyFsmTaskSeqId_Type()
)
cfprSysdebugLogExportPolicyFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportPolicyFsmTaskSeqId.setDescription("Cisco Firepower sysdebug:LogExportPolicyFsmTask:seqId managed object property")
_CfprSysdebugLogExportStatusTable_Object = MibTable
cfprSysdebugLogExportStatusTable = _CfprSysdebugLogExportStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 24)
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusTable.setDescription("Cisco Firepower sysdebug:LogExportStatus managed object table")
_CfprSysdebugLogExportStatusEntry_Object = MibTableRow
cfprSysdebugLogExportStatusEntry = _CfprSysdebugLogExportStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 24, 1)
)
cfprSysdebugLogExportStatusEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugLogExportStatusInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusEntry.setDescription("Entry for the cfprSysdebugLogExportStatusTable table.")
_CfprSysdebugLogExportStatusInstanceId_Type = CfprManagedObjectId
_CfprSysdebugLogExportStatusInstanceId_Object = MibTableColumn
cfprSysdebugLogExportStatusInstanceId = _CfprSysdebugLogExportStatusInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 24, 1, 1),
    _CfprSysdebugLogExportStatusInstanceId_Type()
)
cfprSysdebugLogExportStatusInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugLogExportStatusDn_Type = CfprManagedObjectDn
_CfprSysdebugLogExportStatusDn_Object = MibTableColumn
cfprSysdebugLogExportStatusDn = _CfprSysdebugLogExportStatusDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 24, 1, 2),
    _CfprSysdebugLogExportStatusDn_Type()
)
cfprSysdebugLogExportStatusDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusDn.setDescription("Cisco Firepower sysdebug:LogExportStatus:dn managed object property")
_CfprSysdebugLogExportStatusRn_Type = SnmpAdminString
_CfprSysdebugLogExportStatusRn_Object = MibTableColumn
cfprSysdebugLogExportStatusRn = _CfprSysdebugLogExportStatusRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 24, 1, 3),
    _CfprSysdebugLogExportStatusRn_Type()
)
cfprSysdebugLogExportStatusRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusRn.setDescription("Cisco Firepower sysdebug:LogExportStatus:rn managed object property")
_CfprSysdebugLogExportStatusExportFailureReason_Type = SnmpAdminString
_CfprSysdebugLogExportStatusExportFailureReason_Object = MibTableColumn
cfprSysdebugLogExportStatusExportFailureReason = _CfprSysdebugLogExportStatusExportFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 24, 1, 4),
    _CfprSysdebugLogExportStatusExportFailureReason_Type()
)
cfprSysdebugLogExportStatusExportFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusExportFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusExportFailureReason.setDescription("Cisco Firepower sysdebug:LogExportStatus:exportFailureReason managed object property")
_CfprSysdebugLogExportStatusExportStatus_Type = CfprSysdebugExportStatus
_CfprSysdebugLogExportStatusExportStatus_Object = MibTableColumn
cfprSysdebugLogExportStatusExportStatus = _CfprSysdebugLogExportStatusExportStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 24, 1, 5),
    _CfprSysdebugLogExportStatusExportStatus_Type()
)
cfprSysdebugLogExportStatusExportStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusExportStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusExportStatus.setDescription("Cisco Firepower sysdebug:LogExportStatus:exportStatus managed object property")
_CfprSysdebugLogExportStatusSwitchId_Type = CfprNetworkSwitchId
_CfprSysdebugLogExportStatusSwitchId_Object = MibTableColumn
cfprSysdebugLogExportStatusSwitchId = _CfprSysdebugLogExportStatusSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 24, 1, 6),
    _CfprSysdebugLogExportStatusSwitchId_Type()
)
cfprSysdebugLogExportStatusSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugLogExportStatusSwitchId.setDescription("Cisco Firepower sysdebug:LogExportStatus:switchId managed object property")
_CfprSysdebugMEpLogTable_Object = MibTable
cfprSysdebugMEpLogTable = _CfprSysdebugMEpLogTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25)
)
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogTable.setDescription("Cisco Firepower sysdebug:MEpLog managed object table")
_CfprSysdebugMEpLogEntry_Object = MibTableRow
cfprSysdebugMEpLogEntry = _CfprSysdebugMEpLogEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1)
)
cfprSysdebugMEpLogEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugMEpLogInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogEntry.setDescription("Entry for the cfprSysdebugMEpLogTable table.")
_CfprSysdebugMEpLogInstanceId_Type = CfprManagedObjectId
_CfprSysdebugMEpLogInstanceId_Object = MibTableColumn
cfprSysdebugMEpLogInstanceId = _CfprSysdebugMEpLogInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1, 1),
    _CfprSysdebugMEpLogInstanceId_Type()
)
cfprSysdebugMEpLogInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugMEpLogDn_Type = CfprManagedObjectDn
_CfprSysdebugMEpLogDn_Object = MibTableColumn
cfprSysdebugMEpLogDn = _CfprSysdebugMEpLogDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1, 2),
    _CfprSysdebugMEpLogDn_Type()
)
cfprSysdebugMEpLogDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogDn.setDescription("Cisco Firepower sysdebug:MEpLog:dn managed object property")
_CfprSysdebugMEpLogRn_Type = SnmpAdminString
_CfprSysdebugMEpLogRn_Object = MibTableColumn
cfprSysdebugMEpLogRn = _CfprSysdebugMEpLogRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1, 3),
    _CfprSysdebugMEpLogRn_Type()
)
cfprSysdebugMEpLogRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogRn.setDescription("Cisco Firepower sysdebug:MEpLog:rn managed object property")
_CfprSysdebugMEpLogAdminState_Type = CfprSysdebugEpLogAdminState
_CfprSysdebugMEpLogAdminState_Object = MibTableColumn
cfprSysdebugMEpLogAdminState = _CfprSysdebugMEpLogAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1, 4),
    _CfprSysdebugMEpLogAdminState_Type()
)
cfprSysdebugMEpLogAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogAdminState.setDescription("Cisco Firepower sysdebug:MEpLog:adminState managed object property")
_CfprSysdebugMEpLogCapacity_Type = CfprSysdebugEpLogCapacity
_CfprSysdebugMEpLogCapacity_Object = MibTableColumn
cfprSysdebugMEpLogCapacity = _CfprSysdebugMEpLogCapacity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1, 5),
    _CfprSysdebugMEpLogCapacity_Type()
)
cfprSysdebugMEpLogCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogCapacity.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogCapacity.setDescription("Cisco Firepower sysdebug:MEpLog:capacity managed object property")
_CfprSysdebugMEpLogId_Type = Gauge32
_CfprSysdebugMEpLogId_Object = MibTableColumn
cfprSysdebugMEpLogId = _CfprSysdebugMEpLogId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1, 6),
    _CfprSysdebugMEpLogId_Type()
)
cfprSysdebugMEpLogId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogId.setDescription("Cisco Firepower sysdebug:MEpLog:id managed object property")
_CfprSysdebugMEpLogLastUpdate_Type = DateAndTime
_CfprSysdebugMEpLogLastUpdate_Object = MibTableColumn
cfprSysdebugMEpLogLastUpdate = _CfprSysdebugMEpLogLastUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1, 7),
    _CfprSysdebugMEpLogLastUpdate_Type()
)
cfprSysdebugMEpLogLastUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogLastUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogLastUpdate.setDescription("Cisco Firepower sysdebug:MEpLog:lastUpdate managed object property")
_CfprSysdebugMEpLogOperState_Type = CfprSysdebugMEpLogOperState
_CfprSysdebugMEpLogOperState_Object = MibTableColumn
cfprSysdebugMEpLogOperState = _CfprSysdebugMEpLogOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1, 8),
    _CfprSysdebugMEpLogOperState_Type()
)
cfprSysdebugMEpLogOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogOperState.setDescription("Cisco Firepower sysdebug:MEpLog:operState managed object property")
_CfprSysdebugMEpLogType_Type = CfprSysdebugEpLogType
_CfprSysdebugMEpLogType_Object = MibTableColumn
cfprSysdebugMEpLogType = _CfprSysdebugMEpLogType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 25, 1, 9),
    _CfprSysdebugMEpLogType_Type()
)
cfprSysdebugMEpLogType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogType.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogType.setDescription("Cisco Firepower sysdebug:MEpLog:type managed object property")
_CfprSysdebugMEpLogPolicyTable_Object = MibTable
cfprSysdebugMEpLogPolicyTable = _CfprSysdebugMEpLogPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26)
)
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyTable.setDescription("Cisco Firepower sysdebug:MEpLogPolicy managed object table")
_CfprSysdebugMEpLogPolicyEntry_Object = MibTableRow
cfprSysdebugMEpLogPolicyEntry = _CfprSysdebugMEpLogPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1)
)
cfprSysdebugMEpLogPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugMEpLogPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyEntry.setDescription("Entry for the cfprSysdebugMEpLogPolicyTable table.")
_CfprSysdebugMEpLogPolicyInstanceId_Type = CfprManagedObjectId
_CfprSysdebugMEpLogPolicyInstanceId_Object = MibTableColumn
cfprSysdebugMEpLogPolicyInstanceId = _CfprSysdebugMEpLogPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1, 1),
    _CfprSysdebugMEpLogPolicyInstanceId_Type()
)
cfprSysdebugMEpLogPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugMEpLogPolicyDn_Type = CfprManagedObjectDn
_CfprSysdebugMEpLogPolicyDn_Object = MibTableColumn
cfprSysdebugMEpLogPolicyDn = _CfprSysdebugMEpLogPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1, 2),
    _CfprSysdebugMEpLogPolicyDn_Type()
)
cfprSysdebugMEpLogPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyDn.setDescription("Cisco Firepower sysdebug:MEpLogPolicy:dn managed object property")
_CfprSysdebugMEpLogPolicyRn_Type = SnmpAdminString
_CfprSysdebugMEpLogPolicyRn_Object = MibTableColumn
cfprSysdebugMEpLogPolicyRn = _CfprSysdebugMEpLogPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1, 3),
    _CfprSysdebugMEpLogPolicyRn_Type()
)
cfprSysdebugMEpLogPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyRn.setDescription("Cisco Firepower sysdebug:MEpLogPolicy:rn managed object property")
_CfprSysdebugMEpLogPolicyDescr_Type = SnmpAdminString
_CfprSysdebugMEpLogPolicyDescr_Object = MibTableColumn
cfprSysdebugMEpLogPolicyDescr = _CfprSysdebugMEpLogPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1, 4),
    _CfprSysdebugMEpLogPolicyDescr_Type()
)
cfprSysdebugMEpLogPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyDescr.setDescription("Cisco Firepower sysdebug:MEpLogPolicy:descr managed object property")
_CfprSysdebugMEpLogPolicyIntId_Type = SnmpAdminString
_CfprSysdebugMEpLogPolicyIntId_Object = MibTableColumn
cfprSysdebugMEpLogPolicyIntId = _CfprSysdebugMEpLogPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1, 5),
    _CfprSysdebugMEpLogPolicyIntId_Type()
)
cfprSysdebugMEpLogPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyIntId.setDescription("Cisco Firepower sysdebug:MEpLogPolicy:intId managed object property")
_CfprSysdebugMEpLogPolicyName_Type = SnmpAdminString
_CfprSysdebugMEpLogPolicyName_Object = MibTableColumn
cfprSysdebugMEpLogPolicyName = _CfprSysdebugMEpLogPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1, 6),
    _CfprSysdebugMEpLogPolicyName_Type()
)
cfprSysdebugMEpLogPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyName.setDescription("Cisco Firepower sysdebug:MEpLogPolicy:name managed object property")
_CfprSysdebugMEpLogPolicyPolicyLevel_Type = Gauge32
_CfprSysdebugMEpLogPolicyPolicyLevel_Object = MibTableColumn
cfprSysdebugMEpLogPolicyPolicyLevel = _CfprSysdebugMEpLogPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1, 7),
    _CfprSysdebugMEpLogPolicyPolicyLevel_Type()
)
cfprSysdebugMEpLogPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyPolicyLevel.setDescription("Cisco Firepower sysdebug:MEpLogPolicy:policyLevel managed object property")
_CfprSysdebugMEpLogPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprSysdebugMEpLogPolicyPolicyOwner_Object = MibTableColumn
cfprSysdebugMEpLogPolicyPolicyOwner = _CfprSysdebugMEpLogPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1, 8),
    _CfprSysdebugMEpLogPolicyPolicyOwner_Type()
)
cfprSysdebugMEpLogPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyPolicyOwner.setDescription("Cisco Firepower sysdebug:MEpLogPolicy:policyOwner managed object property")
_CfprSysdebugMEpLogPolicyType_Type = CfprSysdebugEpLogType
_CfprSysdebugMEpLogPolicyType_Object = MibTableColumn
cfprSysdebugMEpLogPolicyType = _CfprSysdebugMEpLogPolicyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 26, 1, 9),
    _CfprSysdebugMEpLogPolicyType_Type()
)
cfprSysdebugMEpLogPolicyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyType.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMEpLogPolicyType.setDescription("Cisco Firepower sysdebug:MEpLogPolicy:type managed object property")
_CfprSysdebugManualCoreFileExportTargetTable_Object = MibTable
cfprSysdebugManualCoreFileExportTargetTable = _CfprSysdebugManualCoreFileExportTargetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27)
)
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetTable.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget managed object table")
_CfprSysdebugManualCoreFileExportTargetEntry_Object = MibTableRow
cfprSysdebugManualCoreFileExportTargetEntry = _CfprSysdebugManualCoreFileExportTargetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1)
)
cfprSysdebugManualCoreFileExportTargetEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugManualCoreFileExportTargetInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetEntry.setDescription("Entry for the cfprSysdebugManualCoreFileExportTargetTable table.")
_CfprSysdebugManualCoreFileExportTargetInstanceId_Type = CfprManagedObjectId
_CfprSysdebugManualCoreFileExportTargetInstanceId_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetInstanceId = _CfprSysdebugManualCoreFileExportTargetInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 1),
    _CfprSysdebugManualCoreFileExportTargetInstanceId_Type()
)
cfprSysdebugManualCoreFileExportTargetInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugManualCoreFileExportTargetDn_Type = CfprManagedObjectDn
_CfprSysdebugManualCoreFileExportTargetDn_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetDn = _CfprSysdebugManualCoreFileExportTargetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 2),
    _CfprSysdebugManualCoreFileExportTargetDn_Type()
)
cfprSysdebugManualCoreFileExportTargetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetDn.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:dn managed object property")
_CfprSysdebugManualCoreFileExportTargetRn_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetRn_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetRn = _CfprSysdebugManualCoreFileExportTargetRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 3),
    _CfprSysdebugManualCoreFileExportTargetRn_Type()
)
cfprSysdebugManualCoreFileExportTargetRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetRn.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:rn managed object property")
_CfprSysdebugManualCoreFileExportTargetAdminState_Type = CfprSysdebugManualCoreFileExportTargetAdminState
_CfprSysdebugManualCoreFileExportTargetAdminState_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetAdminState = _CfprSysdebugManualCoreFileExportTargetAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 4),
    _CfprSysdebugManualCoreFileExportTargetAdminState_Type()
)
cfprSysdebugManualCoreFileExportTargetAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetAdminState.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:adminState managed object property")
_CfprSysdebugManualCoreFileExportTargetDescr_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetDescr_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetDescr = _CfprSysdebugManualCoreFileExportTargetDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 5),
    _CfprSysdebugManualCoreFileExportTargetDescr_Type()
)
cfprSysdebugManualCoreFileExportTargetDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetDescr.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:descr managed object property")
_CfprSysdebugManualCoreFileExportTargetExportFailureReason_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetExportFailureReason_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetExportFailureReason = _CfprSysdebugManualCoreFileExportTargetExportFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 6),
    _CfprSysdebugManualCoreFileExportTargetExportFailureReason_Type()
)
cfprSysdebugManualCoreFileExportTargetExportFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetExportFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetExportFailureReason.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:exportFailure Reason managed object property")
_CfprSysdebugManualCoreFileExportTargetExportStatus_Type = CfprSysdebugCoreExportStatus
_CfprSysdebugManualCoreFileExportTargetExportStatus_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetExportStatus = _CfprSysdebugManualCoreFileExportTargetExportStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 7),
    _CfprSysdebugManualCoreFileExportTargetExportStatus_Type()
)
cfprSysdebugManualCoreFileExportTargetExportStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetExportStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetExportStatus.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:exportStatus managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmDescr_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmDescr_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmDescr = _CfprSysdebugManualCoreFileExportTargetFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 8),
    _CfprSysdebugManualCoreFileExportTargetFsmDescr_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmDescr.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmDescr managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmPrev_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmPrev_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmPrev = _CfprSysdebugManualCoreFileExportTargetFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 9),
    _CfprSysdebugManualCoreFileExportTargetFsmPrev_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmPrev.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmPrev managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmProgr_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetFsmProgr_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmProgr = _CfprSysdebugManualCoreFileExportTargetFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 10),
    _CfprSysdebugManualCoreFileExportTargetFsmProgr_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmProgr.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmProgr managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode = _CfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 11),
    _CfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmRmtInvErrC ode managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr = _CfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 12),
    _CfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmRmtInvErrD escr managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt = _CfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 13),
    _CfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmRmtInvRslt managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStageDescr_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmStageDescr_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageDescr = _CfprSysdebugManualCoreFileExportTargetFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 14),
    _CfprSysdebugManualCoreFileExportTargetFsmStageDescr_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageDescr.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmStageDescr managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStamp_Type = DateAndTime
_CfprSysdebugManualCoreFileExportTargetFsmStamp_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStamp = _CfprSysdebugManualCoreFileExportTargetFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 15),
    _CfprSysdebugManualCoreFileExportTargetFsmStamp_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStamp.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmStamp managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStatus_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmStatus_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStatus = _CfprSysdebugManualCoreFileExportTargetFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 16),
    _CfprSysdebugManualCoreFileExportTargetFsmStatus_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStatus.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmStatus managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmTry_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetFsmTry_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmTry = _CfprSysdebugManualCoreFileExportTargetFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 17),
    _CfprSysdebugManualCoreFileExportTargetFsmTry_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTry.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:fsmTry managed object property")
_CfprSysdebugManualCoreFileExportTargetHostname_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetHostname_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetHostname = _CfprSysdebugManualCoreFileExportTargetHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 18),
    _CfprSysdebugManualCoreFileExportTargetHostname_Type()
)
cfprSysdebugManualCoreFileExportTargetHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetHostname.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:hostname managed object property")
_CfprSysdebugManualCoreFileExportTargetIntId_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetIntId_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetIntId = _CfprSysdebugManualCoreFileExportTargetIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 19),
    _CfprSysdebugManualCoreFileExportTargetIntId_Type()
)
cfprSysdebugManualCoreFileExportTargetIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetIntId.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:intId managed object property")
_CfprSysdebugManualCoreFileExportTargetName_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetName_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetName = _CfprSysdebugManualCoreFileExportTargetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 20),
    _CfprSysdebugManualCoreFileExportTargetName_Type()
)
cfprSysdebugManualCoreFileExportTargetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetName.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:name managed object property")
_CfprSysdebugManualCoreFileExportTargetPath_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetPath_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetPath = _CfprSysdebugManualCoreFileExportTargetPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 21),
    _CfprSysdebugManualCoreFileExportTargetPath_Type()
)
cfprSysdebugManualCoreFileExportTargetPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPath.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPath.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:path managed object property")
_CfprSysdebugManualCoreFileExportTargetPolicyLevel_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetPolicyLevel_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetPolicyLevel = _CfprSysdebugManualCoreFileExportTargetPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 22),
    _CfprSysdebugManualCoreFileExportTargetPolicyLevel_Type()
)
cfprSysdebugManualCoreFileExportTargetPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPolicyLevel.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:policyLevel managed object property")
_CfprSysdebugManualCoreFileExportTargetPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprSysdebugManualCoreFileExportTargetPolicyOwner_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetPolicyOwner = _CfprSysdebugManualCoreFileExportTargetPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 23),
    _CfprSysdebugManualCoreFileExportTargetPolicyOwner_Type()
)
cfprSysdebugManualCoreFileExportTargetPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPolicyOwner.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:policyOwner managed object property")
_CfprSysdebugManualCoreFileExportTargetPort_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetPort_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetPort = _CfprSysdebugManualCoreFileExportTargetPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 24),
    _CfprSysdebugManualCoreFileExportTargetPort_Type()
)
cfprSysdebugManualCoreFileExportTargetPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPort.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:port managed object property")
_CfprSysdebugManualCoreFileExportTargetPostAction_Type = CfprSysfileExporterPostAction
_CfprSysdebugManualCoreFileExportTargetPostAction_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetPostAction = _CfprSysdebugManualCoreFileExportTargetPostAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 25),
    _CfprSysdebugManualCoreFileExportTargetPostAction_Type()
)
cfprSysdebugManualCoreFileExportTargetPostAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPostAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetPostAction.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:postAction managed object property")
_CfprSysdebugManualCoreFileExportTargetProto_Type = CfprSysdebugManualCoreFileExportTargetProto
_CfprSysdebugManualCoreFileExportTargetProto_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetProto = _CfprSysdebugManualCoreFileExportTargetProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 27, 1, 26),
    _CfprSysdebugManualCoreFileExportTargetProto_Type()
)
cfprSysdebugManualCoreFileExportTargetProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetProto.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTarget:proto managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmTable_Object = MibTable
cfprSysdebugManualCoreFileExportTargetFsmTable = _CfprSysdebugManualCoreFileExportTargetFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28)
)
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTable.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm managed object table")
_CfprSysdebugManualCoreFileExportTargetFsmEntry_Object = MibTableRow
cfprSysdebugManualCoreFileExportTargetFsmEntry = _CfprSysdebugManualCoreFileExportTargetFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1)
)
cfprSysdebugManualCoreFileExportTargetFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugManualCoreFileExportTargetFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmEntry.setDescription("Entry for the cfprSysdebugManualCoreFileExportTargetFsmTable table.")
_CfprSysdebugManualCoreFileExportTargetFsmInstanceId_Type = CfprManagedObjectId
_CfprSysdebugManualCoreFileExportTargetFsmInstanceId_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmInstanceId = _CfprSysdebugManualCoreFileExportTargetFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 1),
    _CfprSysdebugManualCoreFileExportTargetFsmInstanceId_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugManualCoreFileExportTargetFsmDn_Type = CfprManagedObjectDn
_CfprSysdebugManualCoreFileExportTargetFsmDn_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmDn = _CfprSysdebugManualCoreFileExportTargetFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 2),
    _CfprSysdebugManualCoreFileExportTargetFsmDn_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmDn.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:dn managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmRn_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmRn_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmRn = _CfprSysdebugManualCoreFileExportTargetFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 3),
    _CfprSysdebugManualCoreFileExportTargetFsmRn_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRn.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:rn managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmCompletionTime_Type = DateAndTime
_CfprSysdebugManualCoreFileExportTargetFsmCompletionTime_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmCompletionTime = _CfprSysdebugManualCoreFileExportTargetFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 4),
    _CfprSysdebugManualCoreFileExportTargetFsmCompletionTime_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmCompletionTime.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:completion Time managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmCurrentFsm_Type = CfprSysdebugManualCoreFileExportTargetFsmCurrentFsm
_CfprSysdebugManualCoreFileExportTargetFsmCurrentFsm_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmCurrentFsm = _CfprSysdebugManualCoreFileExportTargetFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 5),
    _CfprSysdebugManualCoreFileExportTargetFsmCurrentFsm_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmCurrentFsm.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:currentFsm managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmDescrData_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmDescrData_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmDescrData = _CfprSysdebugManualCoreFileExportTargetFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 6),
    _CfprSysdebugManualCoreFileExportTargetFsmDescrData_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmDescrData.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:descr managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugManualCoreFileExportTargetFsmFsmStatus_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmFsmStatus = _CfprSysdebugManualCoreFileExportTargetFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 7),
    _CfprSysdebugManualCoreFileExportTargetFsmFsmStatus_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmFsmStatus.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:fsmStatus managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmProgress_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetFsmProgress_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmProgress = _CfprSysdebugManualCoreFileExportTargetFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 8),
    _CfprSysdebugManualCoreFileExportTargetFsmProgress_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmProgress.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:progress managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmRmtErrCode_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetFsmRmtErrCode_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmRmtErrCode = _CfprSysdebugManualCoreFileExportTargetFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 9),
    _CfprSysdebugManualCoreFileExportTargetFsmRmtErrCode_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtErrCode.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:rmtErrCode managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr = _CfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 10),
    _CfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:rmtErrDesc r managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugManualCoreFileExportTargetFsmRmtRslt_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmRmtRslt = _CfprSysdebugManualCoreFileExportTargetFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 28, 1, 11),
    _CfprSysdebugManualCoreFileExportTargetFsmRmtRslt_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmRmtRslt.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsm:rmtRslt managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStageTable_Object = MibTable
cfprSysdebugManualCoreFileExportTargetFsmStageTable = _CfprSysdebugManualCoreFileExportTargetFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29)
)
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageTable.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmStage managed object table")
_CfprSysdebugManualCoreFileExportTargetFsmStageEntry_Object = MibTableRow
cfprSysdebugManualCoreFileExportTargetFsmStageEntry = _CfprSysdebugManualCoreFileExportTargetFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1)
)
cfprSysdebugManualCoreFileExportTargetFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugManualCoreFileExportTargetFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageEntry.setDescription("Entry for the cfprSysdebugManualCoreFileExportTargetFsmStageTable table.")
_CfprSysdebugManualCoreFileExportTargetFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSysdebugManualCoreFileExportTargetFsmStageInstanceId_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageInstanceId = _CfprSysdebugManualCoreFileExportTargetFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1, 1),
    _CfprSysdebugManualCoreFileExportTargetFsmStageInstanceId_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugManualCoreFileExportTargetFsmStageDn_Type = CfprManagedObjectDn
_CfprSysdebugManualCoreFileExportTargetFsmStageDn_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageDn = _CfprSysdebugManualCoreFileExportTargetFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1, 2),
    _CfprSysdebugManualCoreFileExportTargetFsmStageDn_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageDn.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmStage:dn managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStageRn_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmStageRn_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageRn = _CfprSysdebugManualCoreFileExportTargetFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1, 3),
    _CfprSysdebugManualCoreFileExportTargetFsmStageRn_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageRn.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmStage:rn managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStageDescrData_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmStageDescrData_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageDescrData = _CfprSysdebugManualCoreFileExportTargetFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1, 4),
    _CfprSysdebugManualCoreFileExportTargetFsmStageDescrData_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageDescrData.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmStage:descr managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime_Type = DateAndTime
_CfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime = _CfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1, 5),
    _CfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmStage:lastU pdateTime managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStageName_Type = CfprSysdebugManualCoreFileExportTargetFsmStageName
_CfprSysdebugManualCoreFileExportTargetFsmStageName_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageName = _CfprSysdebugManualCoreFileExportTargetFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1, 6),
    _CfprSysdebugManualCoreFileExportTargetFsmStageName_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageName.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmStage:name managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStageOrder_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetFsmStageOrder_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageOrder = _CfprSysdebugManualCoreFileExportTargetFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1, 7),
    _CfprSysdebugManualCoreFileExportTargetFsmStageOrder_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageOrder.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmStage:order managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStageRetry_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetFsmStageRetry_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageRetry = _CfprSysdebugManualCoreFileExportTargetFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1, 8),
    _CfprSysdebugManualCoreFileExportTargetFsmStageRetry_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageRetry.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmStage:retry managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugManualCoreFileExportTargetFsmStageStageStatus_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmStageStageStatus = _CfprSysdebugManualCoreFileExportTargetFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 29, 1, 9),
    _CfprSysdebugManualCoreFileExportTargetFsmStageStageStatus_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmStageStageStatus.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmStage:stage Status managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmTaskTable_Object = MibTable
cfprSysdebugManualCoreFileExportTargetFsmTaskTable = _CfprSysdebugManualCoreFileExportTargetFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 30)
)
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskTable.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmTask managed object table")
_CfprSysdebugManualCoreFileExportTargetFsmTaskEntry_Object = MibTableRow
cfprSysdebugManualCoreFileExportTargetFsmTaskEntry = _CfprSysdebugManualCoreFileExportTargetFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 30, 1)
)
cfprSysdebugManualCoreFileExportTargetFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskEntry.setDescription("Entry for the cfprSysdebugManualCoreFileExportTargetFsmTaskTable table.")
_CfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId = _CfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 30, 1, 1),
    _CfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugManualCoreFileExportTargetFsmTaskDn_Type = CfprManagedObjectDn
_CfprSysdebugManualCoreFileExportTargetFsmTaskDn_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmTaskDn = _CfprSysdebugManualCoreFileExportTargetFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 30, 1, 2),
    _CfprSysdebugManualCoreFileExportTargetFsmTaskDn_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskDn.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmTask:dn managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmTaskRn_Type = SnmpAdminString
_CfprSysdebugManualCoreFileExportTargetFsmTaskRn_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmTaskRn = _CfprSysdebugManualCoreFileExportTargetFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 30, 1, 3),
    _CfprSysdebugManualCoreFileExportTargetFsmTaskRn_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskRn.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmTask:rn managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmTaskCompletion_Type = CfprFsmCompletion
_CfprSysdebugManualCoreFileExportTargetFsmTaskCompletion_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmTaskCompletion = _CfprSysdebugManualCoreFileExportTargetFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 30, 1, 4),
    _CfprSysdebugManualCoreFileExportTargetFsmTaskCompletion_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskCompletion.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmTask:comple tion managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmTaskFlags_Type = CfprFsmFlags
_CfprSysdebugManualCoreFileExportTargetFsmTaskFlags_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmTaskFlags = _CfprSysdebugManualCoreFileExportTargetFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 30, 1, 5),
    _CfprSysdebugManualCoreFileExportTargetFsmTaskFlags_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskFlags.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmTask:flags managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmTaskItem_Type = CfprSysdebugManualCoreFileExportTargetFsmTaskItem
_CfprSysdebugManualCoreFileExportTargetFsmTaskItem_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmTaskItem = _CfprSysdebugManualCoreFileExportTargetFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 30, 1, 6),
    _CfprSysdebugManualCoreFileExportTargetFsmTaskItem_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskItem.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmTask:item managed object property")
_CfprSysdebugManualCoreFileExportTargetFsmTaskSeqId_Type = Gauge32
_CfprSysdebugManualCoreFileExportTargetFsmTaskSeqId_Object = MibTableColumn
cfprSysdebugManualCoreFileExportTargetFsmTaskSeqId = _CfprSysdebugManualCoreFileExportTargetFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 30, 1, 7),
    _CfprSysdebugManualCoreFileExportTargetFsmTaskSeqId_Type()
)
cfprSysdebugManualCoreFileExportTargetFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugManualCoreFileExportTargetFsmTaskSeqId.setDescription("Cisco Firepower sysdebug:ManualCoreFileExportTargetFsmTask:seqId managed object property")
_CfprSysdebugTechSupFileRepositoryTable_Object = MibTable
cfprSysdebugTechSupFileRepositoryTable = _CfprSysdebugTechSupFileRepositoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 31)
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryTable.setDescription("Cisco Firepower sysdebug:TechSupFileRepository managed object table")
_CfprSysdebugTechSupFileRepositoryEntry_Object = MibTableRow
cfprSysdebugTechSupFileRepositoryEntry = _CfprSysdebugTechSupFileRepositoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 31, 1)
)
cfprSysdebugTechSupFileRepositoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugTechSupFileRepositoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryEntry.setDescription("Entry for the cfprSysdebugTechSupFileRepositoryTable table.")
_CfprSysdebugTechSupFileRepositoryInstanceId_Type = CfprManagedObjectId
_CfprSysdebugTechSupFileRepositoryInstanceId_Object = MibTableColumn
cfprSysdebugTechSupFileRepositoryInstanceId = _CfprSysdebugTechSupFileRepositoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 31, 1, 1),
    _CfprSysdebugTechSupFileRepositoryInstanceId_Type()
)
cfprSysdebugTechSupFileRepositoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugTechSupFileRepositoryDn_Type = CfprManagedObjectDn
_CfprSysdebugTechSupFileRepositoryDn_Object = MibTableColumn
cfprSysdebugTechSupFileRepositoryDn = _CfprSysdebugTechSupFileRepositoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 31, 1, 2),
    _CfprSysdebugTechSupFileRepositoryDn_Type()
)
cfprSysdebugTechSupFileRepositoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryDn.setDescription("Cisco Firepower sysdebug:TechSupFileRepository:dn managed object property")
_CfprSysdebugTechSupFileRepositoryRn_Type = SnmpAdminString
_CfprSysdebugTechSupFileRepositoryRn_Object = MibTableColumn
cfprSysdebugTechSupFileRepositoryRn = _CfprSysdebugTechSupFileRepositoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 31, 1, 3),
    _CfprSysdebugTechSupFileRepositoryRn_Type()
)
cfprSysdebugTechSupFileRepositoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupFileRepositoryRn.setDescription("Cisco Firepower sysdebug:TechSupFileRepository:rn managed object property")
_CfprSysdebugTechSupportTable_Object = MibTable
cfprSysdebugTechSupportTable = _CfprSysdebugTechSupportTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32)
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportTable.setDescription("Cisco Firepower sysdebug:TechSupport managed object table")
_CfprSysdebugTechSupportEntry_Object = MibTableRow
cfprSysdebugTechSupportEntry = _CfprSysdebugTechSupportEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1)
)
cfprSysdebugTechSupportEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugTechSupportInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportEntry.setDescription("Entry for the cfprSysdebugTechSupportTable table.")
_CfprSysdebugTechSupportInstanceId_Type = CfprManagedObjectId
_CfprSysdebugTechSupportInstanceId_Object = MibTableColumn
cfprSysdebugTechSupportInstanceId = _CfprSysdebugTechSupportInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 1),
    _CfprSysdebugTechSupportInstanceId_Type()
)
cfprSysdebugTechSupportInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugTechSupportDn_Type = CfprManagedObjectDn
_CfprSysdebugTechSupportDn_Object = MibTableColumn
cfprSysdebugTechSupportDn = _CfprSysdebugTechSupportDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 2),
    _CfprSysdebugTechSupportDn_Type()
)
cfprSysdebugTechSupportDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportDn.setDescription("Cisco Firepower sysdebug:TechSupport:dn managed object property")
_CfprSysdebugTechSupportRn_Type = SnmpAdminString
_CfprSysdebugTechSupportRn_Object = MibTableColumn
cfprSysdebugTechSupportRn = _CfprSysdebugTechSupportRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 3),
    _CfprSysdebugTechSupportRn_Type()
)
cfprSysdebugTechSupportRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportRn.setDescription("Cisco Firepower sysdebug:TechSupport:rn managed object property")
_CfprSysdebugTechSupportAdminState_Type = CfprSysdebugTechSupportAdminState
_CfprSysdebugTechSupportAdminState_Object = MibTableColumn
cfprSysdebugTechSupportAdminState = _CfprSysdebugTechSupportAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 4),
    _CfprSysdebugTechSupportAdminState_Type()
)
cfprSysdebugTechSupportAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportAdminState.setDescription("Cisco Firepower sysdebug:TechSupport:adminState managed object property")
_CfprSysdebugTechSupportCreationTS_Type = Unsigned64
_CfprSysdebugTechSupportCreationTS_Object = MibTableColumn
cfprSysdebugTechSupportCreationTS = _CfprSysdebugTechSupportCreationTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 5),
    _CfprSysdebugTechSupportCreationTS_Type()
)
cfprSysdebugTechSupportCreationTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCreationTS.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCreationTS.setDescription("Cisco Firepower sysdebug:TechSupport:creationTS managed object property")
_CfprSysdebugTechSupportDescr_Type = SnmpAdminString
_CfprSysdebugTechSupportDescr_Object = MibTableColumn
cfprSysdebugTechSupportDescr = _CfprSysdebugTechSupportDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 6),
    _CfprSysdebugTechSupportDescr_Type()
)
cfprSysdebugTechSupportDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportDescr.setDescription("Cisco Firepower sysdebug:TechSupport:descr managed object property")
_CfprSysdebugTechSupportFsmDescr_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmDescr_Object = MibTableColumn
cfprSysdebugTechSupportFsmDescr = _CfprSysdebugTechSupportFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 7),
    _CfprSysdebugTechSupportFsmDescr_Type()
)
cfprSysdebugTechSupportFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmDescr.setDescription("Cisco Firepower sysdebug:TechSupport:fsmDescr managed object property")
_CfprSysdebugTechSupportFsmPrev_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmPrev_Object = MibTableColumn
cfprSysdebugTechSupportFsmPrev = _CfprSysdebugTechSupportFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 8),
    _CfprSysdebugTechSupportFsmPrev_Type()
)
cfprSysdebugTechSupportFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmPrev.setDescription("Cisco Firepower sysdebug:TechSupport:fsmPrev managed object property")
_CfprSysdebugTechSupportFsmProgr_Type = Gauge32
_CfprSysdebugTechSupportFsmProgr_Object = MibTableColumn
cfprSysdebugTechSupportFsmProgr = _CfprSysdebugTechSupportFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 9),
    _CfprSysdebugTechSupportFsmProgr_Type()
)
cfprSysdebugTechSupportFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmProgr.setDescription("Cisco Firepower sysdebug:TechSupport:fsmProgr managed object property")
_CfprSysdebugTechSupportFsmRmtInvErrCode_Type = Gauge32
_CfprSysdebugTechSupportFsmRmtInvErrCode_Object = MibTableColumn
cfprSysdebugTechSupportFsmRmtInvErrCode = _CfprSysdebugTechSupportFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 10),
    _CfprSysdebugTechSupportFsmRmtInvErrCode_Type()
)
cfprSysdebugTechSupportFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtInvErrCode.setDescription("Cisco Firepower sysdebug:TechSupport:fsmRmtInvErrCode managed object property")
_CfprSysdebugTechSupportFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmRmtInvErrDescr_Object = MibTableColumn
cfprSysdebugTechSupportFsmRmtInvErrDescr = _CfprSysdebugTechSupportFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 11),
    _CfprSysdebugTechSupportFsmRmtInvErrDescr_Type()
)
cfprSysdebugTechSupportFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtInvErrDescr.setDescription("Cisco Firepower sysdebug:TechSupport:fsmRmtInvErrDescr managed object property")
_CfprSysdebugTechSupportFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugTechSupportFsmRmtInvRslt_Object = MibTableColumn
cfprSysdebugTechSupportFsmRmtInvRslt = _CfprSysdebugTechSupportFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 12),
    _CfprSysdebugTechSupportFsmRmtInvRslt_Type()
)
cfprSysdebugTechSupportFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtInvRslt.setDescription("Cisco Firepower sysdebug:TechSupport:fsmRmtInvRslt managed object property")
_CfprSysdebugTechSupportFsmStageDescr_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmStageDescr_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageDescr = _CfprSysdebugTechSupportFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 13),
    _CfprSysdebugTechSupportFsmStageDescr_Type()
)
cfprSysdebugTechSupportFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageDescr.setDescription("Cisco Firepower sysdebug:TechSupport:fsmStageDescr managed object property")
_CfprSysdebugTechSupportFsmStamp_Type = DateAndTime
_CfprSysdebugTechSupportFsmStamp_Object = MibTableColumn
cfprSysdebugTechSupportFsmStamp = _CfprSysdebugTechSupportFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 14),
    _CfprSysdebugTechSupportFsmStamp_Type()
)
cfprSysdebugTechSupportFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStamp.setDescription("Cisco Firepower sysdebug:TechSupport:fsmStamp managed object property")
_CfprSysdebugTechSupportFsmStatus_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmStatus_Object = MibTableColumn
cfprSysdebugTechSupportFsmStatus = _CfprSysdebugTechSupportFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 15),
    _CfprSysdebugTechSupportFsmStatus_Type()
)
cfprSysdebugTechSupportFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStatus.setDescription("Cisco Firepower sysdebug:TechSupport:fsmStatus managed object property")
_CfprSysdebugTechSupportFsmTry_Type = Gauge32
_CfprSysdebugTechSupportFsmTry_Object = MibTableColumn
cfprSysdebugTechSupportFsmTry = _CfprSysdebugTechSupportFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 16),
    _CfprSysdebugTechSupportFsmTry_Type()
)
cfprSysdebugTechSupportFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTry.setDescription("Cisco Firepower sysdebug:TechSupport:fsmTry managed object property")
_CfprSysdebugTechSupportName_Type = SnmpAdminString
_CfprSysdebugTechSupportName_Object = MibTableColumn
cfprSysdebugTechSupportName = _CfprSysdebugTechSupportName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 17),
    _CfprSysdebugTechSupportName_Type()
)
cfprSysdebugTechSupportName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportName.setDescription("Cisco Firepower sysdebug:TechSupport:name managed object property")
_CfprSysdebugTechSupportOperState_Type = CfprSysdebugTechSupportOperState
_CfprSysdebugTechSupportOperState_Object = MibTableColumn
cfprSysdebugTechSupportOperState = _CfprSysdebugTechSupportOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 18),
    _CfprSysdebugTechSupportOperState_Type()
)
cfprSysdebugTechSupportOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportOperState.setDescription("Cisco Firepower sysdebug:TechSupport:operState managed object property")
_CfprSysdebugTechSupportSize_Type = Gauge32
_CfprSysdebugTechSupportSize_Object = MibTableColumn
cfprSysdebugTechSupportSize = _CfprSysdebugTechSupportSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 19),
    _CfprSysdebugTechSupportSize_Type()
)
cfprSysdebugTechSupportSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportSize.setDescription("Cisco Firepower sysdebug:TechSupport:size managed object property")
_CfprSysdebugTechSupportSwitchId_Type = CfprNetworkSwitchId
_CfprSysdebugTechSupportSwitchId_Object = MibTableColumn
cfprSysdebugTechSupportSwitchId = _CfprSysdebugTechSupportSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 20),
    _CfprSysdebugTechSupportSwitchId_Type()
)
cfprSysdebugTechSupportSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportSwitchId.setDescription("Cisco Firepower sysdebug:TechSupport:switchId managed object property")
_CfprSysdebugTechSupportTs_Type = DateAndTime
_CfprSysdebugTechSupportTs_Object = MibTableColumn
cfprSysdebugTechSupportTs = _CfprSysdebugTechSupportTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 21),
    _CfprSysdebugTechSupportTs_Type()
)
cfprSysdebugTechSupportTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportTs.setDescription("Cisco Firepower sysdebug:TechSupport:ts managed object property")
_CfprSysdebugTechSupportUri_Type = SnmpAdminString
_CfprSysdebugTechSupportUri_Object = MibTableColumn
cfprSysdebugTechSupportUri = _CfprSysdebugTechSupportUri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 32, 1, 22),
    _CfprSysdebugTechSupportUri_Type()
)
cfprSysdebugTechSupportUri.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportUri.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportUri.setDescription("Cisco Firepower sysdebug:TechSupport:uri managed object property")
_CfprSysdebugTechSupportCmdOptTable_Object = MibTable
cfprSysdebugTechSupportCmdOptTable = _CfprSysdebugTechSupportCmdOptTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33)
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptTable.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt managed object table")
_CfprSysdebugTechSupportCmdOptEntry_Object = MibTableRow
cfprSysdebugTechSupportCmdOptEntry = _CfprSysdebugTechSupportCmdOptEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1)
)
cfprSysdebugTechSupportCmdOptEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugTechSupportCmdOptInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptEntry.setDescription("Entry for the cfprSysdebugTechSupportCmdOptTable table.")
_CfprSysdebugTechSupportCmdOptInstanceId_Type = CfprManagedObjectId
_CfprSysdebugTechSupportCmdOptInstanceId_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptInstanceId = _CfprSysdebugTechSupportCmdOptInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 1),
    _CfprSysdebugTechSupportCmdOptInstanceId_Type()
)
cfprSysdebugTechSupportCmdOptInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugTechSupportCmdOptDn_Type = CfprManagedObjectDn
_CfprSysdebugTechSupportCmdOptDn_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptDn = _CfprSysdebugTechSupportCmdOptDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 2),
    _CfprSysdebugTechSupportCmdOptDn_Type()
)
cfprSysdebugTechSupportCmdOptDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptDn.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:dn managed object property")
_CfprSysdebugTechSupportCmdOptRn_Type = SnmpAdminString
_CfprSysdebugTechSupportCmdOptRn_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptRn = _CfprSysdebugTechSupportCmdOptRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 3),
    _CfprSysdebugTechSupportCmdOptRn_Type()
)
cfprSysdebugTechSupportCmdOptRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptRn.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:rn managed object property")
_CfprSysdebugTechSupportCmdOptChassisCimcId_Type = Gauge32
_CfprSysdebugTechSupportCmdOptChassisCimcId_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptChassisCimcId = _CfprSysdebugTechSupportCmdOptChassisCimcId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 4),
    _CfprSysdebugTechSupportCmdOptChassisCimcId_Type()
)
cfprSysdebugTechSupportCmdOptChassisCimcId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptChassisCimcId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptChassisCimcId.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:chassisCimcId managed object property")
_CfprSysdebugTechSupportCmdOptChassisId_Type = Gauge32
_CfprSysdebugTechSupportCmdOptChassisId_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptChassisId = _CfprSysdebugTechSupportCmdOptChassisId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 5),
    _CfprSysdebugTechSupportCmdOptChassisId_Type()
)
cfprSysdebugTechSupportCmdOptChassisId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptChassisId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptChassisId.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:chassisId managed object property")
_CfprSysdebugTechSupportCmdOptChassisIomId_Type = Gauge32
_CfprSysdebugTechSupportCmdOptChassisIomId_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptChassisIomId = _CfprSysdebugTechSupportCmdOptChassisIomId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 6),
    _CfprSysdebugTechSupportCmdOptChassisIomId_Type()
)
cfprSysdebugTechSupportCmdOptChassisIomId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptChassisIomId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptChassisIomId.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:chassisIomId managed object property")
_CfprSysdebugTechSupportCmdOptCimcAdapterId_Type = Gauge32
_CfprSysdebugTechSupportCmdOptCimcAdapterId_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptCimcAdapterId = _CfprSysdebugTechSupportCmdOptCimcAdapterId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 7),
    _CfprSysdebugTechSupportCmdOptCimcAdapterId_Type()
)
cfprSysdebugTechSupportCmdOptCimcAdapterId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptCimcAdapterId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptCimcAdapterId.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:cimcAdapterId managed object property")
_CfprSysdebugTechSupportCmdOptFabExtId_Type = Gauge32
_CfprSysdebugTechSupportCmdOptFabExtId_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptFabExtId = _CfprSysdebugTechSupportCmdOptFabExtId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 8),
    _CfprSysdebugTechSupportCmdOptFabExtId_Type()
)
cfprSysdebugTechSupportCmdOptFabExtId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptFabExtId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptFabExtId.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:fabExtId managed object property")
_CfprSysdebugTechSupportCmdOptMajorOptType_Type = CfprSysdebugTSCmdOptMajorType
_CfprSysdebugTechSupportCmdOptMajorOptType_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptMajorOptType = _CfprSysdebugTechSupportCmdOptMajorOptType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 9),
    _CfprSysdebugTechSupportCmdOptMajorOptType_Type()
)
cfprSysdebugTechSupportCmdOptMajorOptType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptMajorOptType.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptMajorOptType.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:majorOptType managed object property")
_CfprSysdebugTechSupportCmdOptRackServerAdapterId_Type = Gauge32
_CfprSysdebugTechSupportCmdOptRackServerAdapterId_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptRackServerAdapterId = _CfprSysdebugTechSupportCmdOptRackServerAdapterId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 10),
    _CfprSysdebugTechSupportCmdOptRackServerAdapterId_Type()
)
cfprSysdebugTechSupportCmdOptRackServerAdapterId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptRackServerAdapterId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptRackServerAdapterId.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:rackServerAdapterId managed object property")
_CfprSysdebugTechSupportCmdOptRackServerId_Type = Gauge32
_CfprSysdebugTechSupportCmdOptRackServerId_Object = MibTableColumn
cfprSysdebugTechSupportCmdOptRackServerId = _CfprSysdebugTechSupportCmdOptRackServerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 33, 1, 11),
    _CfprSysdebugTechSupportCmdOptRackServerId_Type()
)
cfprSysdebugTechSupportCmdOptRackServerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptRackServerId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportCmdOptRackServerId.setDescription("Cisco Firepower sysdebug:TechSupportCmdOpt:rackServerId managed object property")
_CfprSysdebugTechSupportFsmTable_Object = MibTable
cfprSysdebugTechSupportFsmTable = _CfprSysdebugTechSupportFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34)
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTable.setDescription("Cisco Firepower sysdebug:TechSupportFsm managed object table")
_CfprSysdebugTechSupportFsmEntry_Object = MibTableRow
cfprSysdebugTechSupportFsmEntry = _CfprSysdebugTechSupportFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1)
)
cfprSysdebugTechSupportFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugTechSupportFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmEntry.setDescription("Entry for the cfprSysdebugTechSupportFsmTable table.")
_CfprSysdebugTechSupportFsmInstanceId_Type = CfprManagedObjectId
_CfprSysdebugTechSupportFsmInstanceId_Object = MibTableColumn
cfprSysdebugTechSupportFsmInstanceId = _CfprSysdebugTechSupportFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 1),
    _CfprSysdebugTechSupportFsmInstanceId_Type()
)
cfprSysdebugTechSupportFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugTechSupportFsmDn_Type = CfprManagedObjectDn
_CfprSysdebugTechSupportFsmDn_Object = MibTableColumn
cfprSysdebugTechSupportFsmDn = _CfprSysdebugTechSupportFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 2),
    _CfprSysdebugTechSupportFsmDn_Type()
)
cfprSysdebugTechSupportFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmDn.setDescription("Cisco Firepower sysdebug:TechSupportFsm:dn managed object property")
_CfprSysdebugTechSupportFsmRn_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmRn_Object = MibTableColumn
cfprSysdebugTechSupportFsmRn = _CfprSysdebugTechSupportFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 3),
    _CfprSysdebugTechSupportFsmRn_Type()
)
cfprSysdebugTechSupportFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRn.setDescription("Cisco Firepower sysdebug:TechSupportFsm:rn managed object property")
_CfprSysdebugTechSupportFsmCompletionTime_Type = DateAndTime
_CfprSysdebugTechSupportFsmCompletionTime_Object = MibTableColumn
cfprSysdebugTechSupportFsmCompletionTime = _CfprSysdebugTechSupportFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 4),
    _CfprSysdebugTechSupportFsmCompletionTime_Type()
)
cfprSysdebugTechSupportFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmCompletionTime.setDescription("Cisco Firepower sysdebug:TechSupportFsm:completionTime managed object property")
_CfprSysdebugTechSupportFsmCurrentFsm_Type = CfprSysdebugTechSupportFsmCurrentFsm
_CfprSysdebugTechSupportFsmCurrentFsm_Object = MibTableColumn
cfprSysdebugTechSupportFsmCurrentFsm = _CfprSysdebugTechSupportFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 5),
    _CfprSysdebugTechSupportFsmCurrentFsm_Type()
)
cfprSysdebugTechSupportFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmCurrentFsm.setDescription("Cisco Firepower sysdebug:TechSupportFsm:currentFsm managed object property")
_CfprSysdebugTechSupportFsmDescrData_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmDescrData_Object = MibTableColumn
cfprSysdebugTechSupportFsmDescrData = _CfprSysdebugTechSupportFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 6),
    _CfprSysdebugTechSupportFsmDescrData_Type()
)
cfprSysdebugTechSupportFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmDescrData.setDescription("Cisco Firepower sysdebug:TechSupportFsm:descr managed object property")
_CfprSysdebugTechSupportFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugTechSupportFsmFsmStatus_Object = MibTableColumn
cfprSysdebugTechSupportFsmFsmStatus = _CfprSysdebugTechSupportFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 7),
    _CfprSysdebugTechSupportFsmFsmStatus_Type()
)
cfprSysdebugTechSupportFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmFsmStatus.setDescription("Cisco Firepower sysdebug:TechSupportFsm:fsmStatus managed object property")
_CfprSysdebugTechSupportFsmProgress_Type = Gauge32
_CfprSysdebugTechSupportFsmProgress_Object = MibTableColumn
cfprSysdebugTechSupportFsmProgress = _CfprSysdebugTechSupportFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 8),
    _CfprSysdebugTechSupportFsmProgress_Type()
)
cfprSysdebugTechSupportFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmProgress.setDescription("Cisco Firepower sysdebug:TechSupportFsm:progress managed object property")
_CfprSysdebugTechSupportFsmRmtErrCode_Type = Gauge32
_CfprSysdebugTechSupportFsmRmtErrCode_Object = MibTableColumn
cfprSysdebugTechSupportFsmRmtErrCode = _CfprSysdebugTechSupportFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 9),
    _CfprSysdebugTechSupportFsmRmtErrCode_Type()
)
cfprSysdebugTechSupportFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtErrCode.setDescription("Cisco Firepower sysdebug:TechSupportFsm:rmtErrCode managed object property")
_CfprSysdebugTechSupportFsmRmtErrDescr_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmRmtErrDescr_Object = MibTableColumn
cfprSysdebugTechSupportFsmRmtErrDescr = _CfprSysdebugTechSupportFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 10),
    _CfprSysdebugTechSupportFsmRmtErrDescr_Type()
)
cfprSysdebugTechSupportFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtErrDescr.setDescription("Cisco Firepower sysdebug:TechSupportFsm:rmtErrDescr managed object property")
_CfprSysdebugTechSupportFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugTechSupportFsmRmtRslt_Object = MibTableColumn
cfprSysdebugTechSupportFsmRmtRslt = _CfprSysdebugTechSupportFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 34, 1, 11),
    _CfprSysdebugTechSupportFsmRmtRslt_Type()
)
cfprSysdebugTechSupportFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmRmtRslt.setDescription("Cisco Firepower sysdebug:TechSupportFsm:rmtRslt managed object property")
_CfprSysdebugTechSupportFsmStageTable_Object = MibTable
cfprSysdebugTechSupportFsmStageTable = _CfprSysdebugTechSupportFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35)
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageTable.setDescription("Cisco Firepower sysdebug:TechSupportFsmStage managed object table")
_CfprSysdebugTechSupportFsmStageEntry_Object = MibTableRow
cfprSysdebugTechSupportFsmStageEntry = _CfprSysdebugTechSupportFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1)
)
cfprSysdebugTechSupportFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugTechSupportFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageEntry.setDescription("Entry for the cfprSysdebugTechSupportFsmStageTable table.")
_CfprSysdebugTechSupportFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSysdebugTechSupportFsmStageInstanceId_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageInstanceId = _CfprSysdebugTechSupportFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1, 1),
    _CfprSysdebugTechSupportFsmStageInstanceId_Type()
)
cfprSysdebugTechSupportFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugTechSupportFsmStageDn_Type = CfprManagedObjectDn
_CfprSysdebugTechSupportFsmStageDn_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageDn = _CfprSysdebugTechSupportFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1, 2),
    _CfprSysdebugTechSupportFsmStageDn_Type()
)
cfprSysdebugTechSupportFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageDn.setDescription("Cisco Firepower sysdebug:TechSupportFsmStage:dn managed object property")
_CfprSysdebugTechSupportFsmStageRn_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmStageRn_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageRn = _CfprSysdebugTechSupportFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1, 3),
    _CfprSysdebugTechSupportFsmStageRn_Type()
)
cfprSysdebugTechSupportFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageRn.setDescription("Cisco Firepower sysdebug:TechSupportFsmStage:rn managed object property")
_CfprSysdebugTechSupportFsmStageDescrData_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmStageDescrData_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageDescrData = _CfprSysdebugTechSupportFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1, 4),
    _CfprSysdebugTechSupportFsmStageDescrData_Type()
)
cfprSysdebugTechSupportFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageDescrData.setDescription("Cisco Firepower sysdebug:TechSupportFsmStage:descr managed object property")
_CfprSysdebugTechSupportFsmStageLastUpdateTime_Type = DateAndTime
_CfprSysdebugTechSupportFsmStageLastUpdateTime_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageLastUpdateTime = _CfprSysdebugTechSupportFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1, 5),
    _CfprSysdebugTechSupportFsmStageLastUpdateTime_Type()
)
cfprSysdebugTechSupportFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageLastUpdateTime.setDescription("Cisco Firepower sysdebug:TechSupportFsmStage:lastUpdateTime managed object property")
_CfprSysdebugTechSupportFsmStageName_Type = CfprSysdebugTechSupportFsmStageName
_CfprSysdebugTechSupportFsmStageName_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageName = _CfprSysdebugTechSupportFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1, 6),
    _CfprSysdebugTechSupportFsmStageName_Type()
)
cfprSysdebugTechSupportFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageName.setDescription("Cisco Firepower sysdebug:TechSupportFsmStage:name managed object property")
_CfprSysdebugTechSupportFsmStageOrder_Type = Gauge32
_CfprSysdebugTechSupportFsmStageOrder_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageOrder = _CfprSysdebugTechSupportFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1, 7),
    _CfprSysdebugTechSupportFsmStageOrder_Type()
)
cfprSysdebugTechSupportFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageOrder.setDescription("Cisco Firepower sysdebug:TechSupportFsmStage:order managed object property")
_CfprSysdebugTechSupportFsmStageRetry_Type = Gauge32
_CfprSysdebugTechSupportFsmStageRetry_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageRetry = _CfprSysdebugTechSupportFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1, 8),
    _CfprSysdebugTechSupportFsmStageRetry_Type()
)
cfprSysdebugTechSupportFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageRetry.setDescription("Cisco Firepower sysdebug:TechSupportFsmStage:retry managed object property")
_CfprSysdebugTechSupportFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugTechSupportFsmStageStageStatus_Object = MibTableColumn
cfprSysdebugTechSupportFsmStageStageStatus = _CfprSysdebugTechSupportFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 35, 1, 9),
    _CfprSysdebugTechSupportFsmStageStageStatus_Type()
)
cfprSysdebugTechSupportFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmStageStageStatus.setDescription("Cisco Firepower sysdebug:TechSupportFsmStage:stageStatus managed object property")
_CfprSysdebugTechSupportFsmTaskTable_Object = MibTable
cfprSysdebugTechSupportFsmTaskTable = _CfprSysdebugTechSupportFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 36)
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskTable.setDescription("Cisco Firepower sysdebug:TechSupportFsmTask managed object table")
_CfprSysdebugTechSupportFsmTaskEntry_Object = MibTableRow
cfprSysdebugTechSupportFsmTaskEntry = _CfprSysdebugTechSupportFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 36, 1)
)
cfprSysdebugTechSupportFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugTechSupportFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskEntry.setDescription("Entry for the cfprSysdebugTechSupportFsmTaskTable table.")
_CfprSysdebugTechSupportFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSysdebugTechSupportFsmTaskInstanceId_Object = MibTableColumn
cfprSysdebugTechSupportFsmTaskInstanceId = _CfprSysdebugTechSupportFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 36, 1, 1),
    _CfprSysdebugTechSupportFsmTaskInstanceId_Type()
)
cfprSysdebugTechSupportFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugTechSupportFsmTaskDn_Type = CfprManagedObjectDn
_CfprSysdebugTechSupportFsmTaskDn_Object = MibTableColumn
cfprSysdebugTechSupportFsmTaskDn = _CfprSysdebugTechSupportFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 36, 1, 2),
    _CfprSysdebugTechSupportFsmTaskDn_Type()
)
cfprSysdebugTechSupportFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskDn.setDescription("Cisco Firepower sysdebug:TechSupportFsmTask:dn managed object property")
_CfprSysdebugTechSupportFsmTaskRn_Type = SnmpAdminString
_CfprSysdebugTechSupportFsmTaskRn_Object = MibTableColumn
cfprSysdebugTechSupportFsmTaskRn = _CfprSysdebugTechSupportFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 36, 1, 3),
    _CfprSysdebugTechSupportFsmTaskRn_Type()
)
cfprSysdebugTechSupportFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskRn.setDescription("Cisco Firepower sysdebug:TechSupportFsmTask:rn managed object property")
_CfprSysdebugTechSupportFsmTaskCompletion_Type = CfprFsmCompletion
_CfprSysdebugTechSupportFsmTaskCompletion_Object = MibTableColumn
cfprSysdebugTechSupportFsmTaskCompletion = _CfprSysdebugTechSupportFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 36, 1, 4),
    _CfprSysdebugTechSupportFsmTaskCompletion_Type()
)
cfprSysdebugTechSupportFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskCompletion.setDescription("Cisco Firepower sysdebug:TechSupportFsmTask:completion managed object property")
_CfprSysdebugTechSupportFsmTaskFlags_Type = CfprFsmFlags
_CfprSysdebugTechSupportFsmTaskFlags_Object = MibTableColumn
cfprSysdebugTechSupportFsmTaskFlags = _CfprSysdebugTechSupportFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 36, 1, 5),
    _CfprSysdebugTechSupportFsmTaskFlags_Type()
)
cfprSysdebugTechSupportFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskFlags.setDescription("Cisco Firepower sysdebug:TechSupportFsmTask:flags managed object property")
_CfprSysdebugTechSupportFsmTaskItem_Type = CfprSysdebugTechSupportFsmTaskItem
_CfprSysdebugTechSupportFsmTaskItem_Object = MibTableColumn
cfprSysdebugTechSupportFsmTaskItem = _CfprSysdebugTechSupportFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 36, 1, 6),
    _CfprSysdebugTechSupportFsmTaskItem_Type()
)
cfprSysdebugTechSupportFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskItem.setDescription("Cisco Firepower sysdebug:TechSupportFsmTask:item managed object property")
_CfprSysdebugTechSupportFsmTaskSeqId_Type = Gauge32
_CfprSysdebugTechSupportFsmTaskSeqId_Object = MibTableColumn
cfprSysdebugTechSupportFsmTaskSeqId = _CfprSysdebugTechSupportFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 36, 1, 7),
    _CfprSysdebugTechSupportFsmTaskSeqId_Type()
)
cfprSysdebugTechSupportFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugTechSupportFsmTaskSeqId.setDescription("Cisco Firepower sysdebug:TechSupportFsmTask:seqId managed object property")
_CfprSysdebugAdaptorCoreStatsTable_Object = MibTable
cfprSysdebugAdaptorCoreStatsTable = _CfprSysdebugAdaptorCoreStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 37)
)
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsTable.setDescription("Cisco Firepower sysdebug:AdaptorCoreStats managed object table")
_CfprSysdebugAdaptorCoreStatsEntry_Object = MibTableRow
cfprSysdebugAdaptorCoreStatsEntry = _CfprSysdebugAdaptorCoreStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 37, 1)
)
cfprSysdebugAdaptorCoreStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugAdaptorCoreStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsEntry.setDescription("Entry for the cfprSysdebugAdaptorCoreStatsTable table.")
_CfprSysdebugAdaptorCoreStatsInstanceId_Type = CfprManagedObjectId
_CfprSysdebugAdaptorCoreStatsInstanceId_Object = MibTableColumn
cfprSysdebugAdaptorCoreStatsInstanceId = _CfprSysdebugAdaptorCoreStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 37, 1, 1),
    _CfprSysdebugAdaptorCoreStatsInstanceId_Type()
)
cfprSysdebugAdaptorCoreStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugAdaptorCoreStatsDn_Type = CfprManagedObjectDn
_CfprSysdebugAdaptorCoreStatsDn_Object = MibTableColumn
cfprSysdebugAdaptorCoreStatsDn = _CfprSysdebugAdaptorCoreStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 37, 1, 2),
    _CfprSysdebugAdaptorCoreStatsDn_Type()
)
cfprSysdebugAdaptorCoreStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsDn.setDescription("Cisco Firepower sysdebug:AdaptorCoreStats:dn managed object property")
_CfprSysdebugAdaptorCoreStatsRn_Type = SnmpAdminString
_CfprSysdebugAdaptorCoreStatsRn_Object = MibTableColumn
cfprSysdebugAdaptorCoreStatsRn = _CfprSysdebugAdaptorCoreStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 37, 1, 3),
    _CfprSysdebugAdaptorCoreStatsRn_Type()
)
cfprSysdebugAdaptorCoreStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsRn.setDescription("Cisco Firepower sysdebug:AdaptorCoreStats:rn managed object property")
_CfprSysdebugAdaptorCoreStatsAdaptorId_Type = Gauge32
_CfprSysdebugAdaptorCoreStatsAdaptorId_Object = MibTableColumn
cfprSysdebugAdaptorCoreStatsAdaptorId = _CfprSysdebugAdaptorCoreStatsAdaptorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 37, 1, 4),
    _CfprSysdebugAdaptorCoreStatsAdaptorId_Type()
)
cfprSysdebugAdaptorCoreStatsAdaptorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsAdaptorId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsAdaptorId.setDescription("Cisco Firepower sysdebug:AdaptorCoreStats:adaptorId managed object property")
_CfprSysdebugAdaptorCoreStatsExcessiveCore_Type = TruthValue
_CfprSysdebugAdaptorCoreStatsExcessiveCore_Object = MibTableColumn
cfprSysdebugAdaptorCoreStatsExcessiveCore = _CfprSysdebugAdaptorCoreStatsExcessiveCore_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 37, 1, 5),
    _CfprSysdebugAdaptorCoreStatsExcessiveCore_Type()
)
cfprSysdebugAdaptorCoreStatsExcessiveCore.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsExcessiveCore.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsExcessiveCore.setDescription("Cisco Firepower sysdebug:AdaptorCoreStats:excessiveCore managed object property")
_CfprSysdebugAdaptorCoreStatsNumCore_Type = Gauge32
_CfprSysdebugAdaptorCoreStatsNumCore_Object = MibTableColumn
cfprSysdebugAdaptorCoreStatsNumCore = _CfprSysdebugAdaptorCoreStatsNumCore_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 37, 1, 6),
    _CfprSysdebugAdaptorCoreStatsNumCore_Type()
)
cfprSysdebugAdaptorCoreStatsNumCore.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsNumCore.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsNumCore.setDescription("Cisco Firepower sysdebug:AdaptorCoreStats:numCore managed object property")
_CfprSysdebugAdaptorCoreStatsSlotId_Type = Gauge32
_CfprSysdebugAdaptorCoreStatsSlotId_Object = MibTableColumn
cfprSysdebugAdaptorCoreStatsSlotId = _CfprSysdebugAdaptorCoreStatsSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 37, 1, 7),
    _CfprSysdebugAdaptorCoreStatsSlotId_Type()
)
cfprSysdebugAdaptorCoreStatsSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugAdaptorCoreStatsSlotId.setDescription("Cisco Firepower sysdebug:AdaptorCoreStats:slotId managed object property")
_CfprSysdebugCpuOverallTable_Object = MibTable
cfprSysdebugCpuOverallTable = _CfprSysdebugCpuOverallTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38)
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallTable.setDescription("Cisco Firepower sysdebug:CpuOverall managed object table")
_CfprSysdebugCpuOverallEntry_Object = MibTableRow
cfprSysdebugCpuOverallEntry = _CfprSysdebugCpuOverallEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1)
)
cfprSysdebugCpuOverallEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCpuOverallInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallEntry.setDescription("Entry for the cfprSysdebugCpuOverallTable table.")
_CfprSysdebugCpuOverallInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCpuOverallInstanceId_Object = MibTableColumn
cfprSysdebugCpuOverallInstanceId = _CfprSysdebugCpuOverallInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 1),
    _CfprSysdebugCpuOverallInstanceId_Type()
)
cfprSysdebugCpuOverallInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCpuOverallDn_Type = CfprManagedObjectDn
_CfprSysdebugCpuOverallDn_Object = MibTableColumn
cfprSysdebugCpuOverallDn = _CfprSysdebugCpuOverallDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 2),
    _CfprSysdebugCpuOverallDn_Type()
)
cfprSysdebugCpuOverallDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallDn.setDescription("Cisco Firepower sysdebug:CpuOverall:dn managed object property")
_CfprSysdebugCpuOverallRn_Type = SnmpAdminString
_CfprSysdebugCpuOverallRn_Object = MibTableColumn
cfprSysdebugCpuOverallRn = _CfprSysdebugCpuOverallRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 3),
    _CfprSysdebugCpuOverallRn_Type()
)
cfprSysdebugCpuOverallRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallRn.setDescription("Cisco Firepower sysdebug:CpuOverall:rn managed object property")
_CfprSysdebugCpuOverallCpu_Type = SnmpAdminString
_CfprSysdebugCpuOverallCpu_Object = MibTableColumn
cfprSysdebugCpuOverallCpu = _CfprSysdebugCpuOverallCpu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 4),
    _CfprSysdebugCpuOverallCpu_Type()
)
cfprSysdebugCpuOverallCpu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallCpu.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallCpu.setDescription("Cisco Firepower sysdebug:CpuOverall:cpu managed object property")
_CfprSysdebugCpuOverallGenTime_Type = DateAndTime
_CfprSysdebugCpuOverallGenTime_Object = MibTableColumn
cfprSysdebugCpuOverallGenTime = _CfprSysdebugCpuOverallGenTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 5),
    _CfprSysdebugCpuOverallGenTime_Type()
)
cfprSysdebugCpuOverallGenTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallGenTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallGenTime.setDescription("Cisco Firepower sysdebug:CpuOverall:genTime managed object property")
_CfprSysdebugCpuOverallHighUsageDuration_Type = Gauge32
_CfprSysdebugCpuOverallHighUsageDuration_Object = MibTableColumn
cfprSysdebugCpuOverallHighUsageDuration = _CfprSysdebugCpuOverallHighUsageDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 6),
    _CfprSysdebugCpuOverallHighUsageDuration_Type()
)
cfprSysdebugCpuOverallHighUsageDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHighUsageDuration.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHighUsageDuration.setDescription("Cisco Firepower sysdebug:CpuOverall:highUsageDuration managed object property")
_CfprSysdebugCpuOverallIdle_Type = Gauge32
_CfprSysdebugCpuOverallIdle_Object = MibTableColumn
cfprSysdebugCpuOverallIdle = _CfprSysdebugCpuOverallIdle_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 7),
    _CfprSysdebugCpuOverallIdle_Type()
)
cfprSysdebugCpuOverallIdle.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallIdle.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallIdle.setDescription("Cisco Firepower sysdebug:CpuOverall:idle managed object property")
_CfprSysdebugCpuOverallIowait_Type = Gauge32
_CfprSysdebugCpuOverallIowait_Object = MibTableColumn
cfprSysdebugCpuOverallIowait = _CfprSysdebugCpuOverallIowait_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 8),
    _CfprSysdebugCpuOverallIowait_Type()
)
cfprSysdebugCpuOverallIowait.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallIowait.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallIowait.setDescription("Cisco Firepower sysdebug:CpuOverall:iowait managed object property")
_CfprSysdebugCpuOverallIrq_Type = Gauge32
_CfprSysdebugCpuOverallIrq_Object = MibTableColumn
cfprSysdebugCpuOverallIrq = _CfprSysdebugCpuOverallIrq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 9),
    _CfprSysdebugCpuOverallIrq_Type()
)
cfprSysdebugCpuOverallIrq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallIrq.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallIrq.setDescription("Cisco Firepower sysdebug:CpuOverall:irq managed object property")
_CfprSysdebugCpuOverallIsCpuUsageHigh_Type = TruthValue
_CfprSysdebugCpuOverallIsCpuUsageHigh_Object = MibTableColumn
cfprSysdebugCpuOverallIsCpuUsageHigh = _CfprSysdebugCpuOverallIsCpuUsageHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 10),
    _CfprSysdebugCpuOverallIsCpuUsageHigh_Type()
)
cfprSysdebugCpuOverallIsCpuUsageHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallIsCpuUsageHigh.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallIsCpuUsageHigh.setDescription("Cisco Firepower sysdebug:CpuOverall:isCpuUsageHigh managed object property")
_CfprSysdebugCpuOverallNice_Type = Gauge32
_CfprSysdebugCpuOverallNice_Object = MibTableColumn
cfprSysdebugCpuOverallNice = _CfprSysdebugCpuOverallNice_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 11),
    _CfprSysdebugCpuOverallNice_Type()
)
cfprSysdebugCpuOverallNice.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallNice.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallNice.setDescription("Cisco Firepower sysdebug:CpuOverall:nice managed object property")
_CfprSysdebugCpuOverallSoftirqs_Type = Gauge32
_CfprSysdebugCpuOverallSoftirqs_Object = MibTableColumn
cfprSysdebugCpuOverallSoftirqs = _CfprSysdebugCpuOverallSoftirqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 12),
    _CfprSysdebugCpuOverallSoftirqs_Type()
)
cfprSysdebugCpuOverallSoftirqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallSoftirqs.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallSoftirqs.setDescription("Cisco Firepower sysdebug:CpuOverall:softirqs managed object property")
_CfprSysdebugCpuOverallSystem_Type = Gauge32
_CfprSysdebugCpuOverallSystem_Object = MibTableColumn
cfprSysdebugCpuOverallSystem = _CfprSysdebugCpuOverallSystem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 13),
    _CfprSysdebugCpuOverallSystem_Type()
)
cfprSysdebugCpuOverallSystem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallSystem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallSystem.setDescription("Cisco Firepower sysdebug:CpuOverall:system managed object property")
_CfprSysdebugCpuOverallUser_Type = Gauge32
_CfprSysdebugCpuOverallUser_Object = MibTableColumn
cfprSysdebugCpuOverallUser = _CfprSysdebugCpuOverallUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 38, 1, 14),
    _CfprSysdebugCpuOverallUser_Type()
)
cfprSysdebugCpuOverallUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallUser.setDescription("Cisco Firepower sysdebug:CpuOverall:user managed object property")
_CfprSysdebugCpuOverallHeadTable_Object = MibTable
cfprSysdebugCpuOverallHeadTable = _CfprSysdebugCpuOverallHeadTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39)
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadTable.setDescription("Cisco Firepower sysdebug:CpuOverallHead managed object table")
_CfprSysdebugCpuOverallHeadEntry_Object = MibTableRow
cfprSysdebugCpuOverallHeadEntry = _CfprSysdebugCpuOverallHeadEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1)
)
cfprSysdebugCpuOverallHeadEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCpuOverallHeadInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadEntry.setDescription("Entry for the cfprSysdebugCpuOverallHeadTable table.")
_CfprSysdebugCpuOverallHeadInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCpuOverallHeadInstanceId_Object = MibTableColumn
cfprSysdebugCpuOverallHeadInstanceId = _CfprSysdebugCpuOverallHeadInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 1),
    _CfprSysdebugCpuOverallHeadInstanceId_Type()
)
cfprSysdebugCpuOverallHeadInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCpuOverallHeadDn_Type = CfprManagedObjectDn
_CfprSysdebugCpuOverallHeadDn_Object = MibTableColumn
cfprSysdebugCpuOverallHeadDn = _CfprSysdebugCpuOverallHeadDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 2),
    _CfprSysdebugCpuOverallHeadDn_Type()
)
cfprSysdebugCpuOverallHeadDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadDn.setDescription("Cisco Firepower sysdebug:CpuOverallHead:dn managed object property")
_CfprSysdebugCpuOverallHeadRn_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadRn_Object = MibTableColumn
cfprSysdebugCpuOverallHeadRn = _CfprSysdebugCpuOverallHeadRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 3),
    _CfprSysdebugCpuOverallHeadRn_Type()
)
cfprSysdebugCpuOverallHeadRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadRn.setDescription("Cisco Firepower sysdebug:CpuOverallHead:rn managed object property")
_CfprSysdebugCpuOverallHeadAdminState_Type = CfprSysdebugAdminState
_CfprSysdebugCpuOverallHeadAdminState_Object = MibTableColumn
cfprSysdebugCpuOverallHeadAdminState = _CfprSysdebugCpuOverallHeadAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 4),
    _CfprSysdebugCpuOverallHeadAdminState_Type()
)
cfprSysdebugCpuOverallHeadAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadAdminState.setDescription("Cisco Firepower sysdebug:CpuOverallHead:adminState managed object property")
_CfprSysdebugCpuOverallHeadFaultThreshold_Type = CfprSysdebugThresholdLimit
_CfprSysdebugCpuOverallHeadFaultThreshold_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFaultThreshold = _CfprSysdebugCpuOverallHeadFaultThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 5),
    _CfprSysdebugCpuOverallHeadFaultThreshold_Type()
)
cfprSysdebugCpuOverallHeadFaultThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFaultThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFaultThreshold.setDescription("Cisco Firepower sysdebug:CpuOverallHead:faultThreshold managed object property")
_CfprSysdebugCpuOverallHeadFsmDescr_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmDescr_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmDescr = _CfprSysdebugCpuOverallHeadFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 6),
    _CfprSysdebugCpuOverallHeadFsmDescr_Type()
)
cfprSysdebugCpuOverallHeadFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmDescr.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmDescr managed object property")
_CfprSysdebugCpuOverallHeadFsmPrev_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmPrev_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmPrev = _CfprSysdebugCpuOverallHeadFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 7),
    _CfprSysdebugCpuOverallHeadFsmPrev_Type()
)
cfprSysdebugCpuOverallHeadFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmPrev.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmPrev managed object property")
_CfprSysdebugCpuOverallHeadFsmProgr_Type = Gauge32
_CfprSysdebugCpuOverallHeadFsmProgr_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmProgr = _CfprSysdebugCpuOverallHeadFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 8),
    _CfprSysdebugCpuOverallHeadFsmProgr_Type()
)
cfprSysdebugCpuOverallHeadFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmProgr.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmProgr managed object property")
_CfprSysdebugCpuOverallHeadFsmRmtInvErrCode_Type = Gauge32
_CfprSysdebugCpuOverallHeadFsmRmtInvErrCode_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmRmtInvErrCode = _CfprSysdebugCpuOverallHeadFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 9),
    _CfprSysdebugCpuOverallHeadFsmRmtInvErrCode_Type()
)
cfprSysdebugCpuOverallHeadFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtInvErrCode.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmRmtInvErrCode managed object property")
_CfprSysdebugCpuOverallHeadFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmRmtInvErrDescr_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmRmtInvErrDescr = _CfprSysdebugCpuOverallHeadFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 10),
    _CfprSysdebugCpuOverallHeadFsmRmtInvErrDescr_Type()
)
cfprSysdebugCpuOverallHeadFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtInvErrDescr.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmRmtInvErrDescr managed object property")
_CfprSysdebugCpuOverallHeadFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugCpuOverallHeadFsmRmtInvRslt_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmRmtInvRslt = _CfprSysdebugCpuOverallHeadFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 11),
    _CfprSysdebugCpuOverallHeadFsmRmtInvRslt_Type()
)
cfprSysdebugCpuOverallHeadFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtInvRslt.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmRmtInvRslt managed object property")
_CfprSysdebugCpuOverallHeadFsmStageDescr_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmStageDescr_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageDescr = _CfprSysdebugCpuOverallHeadFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 12),
    _CfprSysdebugCpuOverallHeadFsmStageDescr_Type()
)
cfprSysdebugCpuOverallHeadFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageDescr.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmStageDescr managed object property")
_CfprSysdebugCpuOverallHeadFsmStamp_Type = DateAndTime
_CfprSysdebugCpuOverallHeadFsmStamp_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStamp = _CfprSysdebugCpuOverallHeadFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 13),
    _CfprSysdebugCpuOverallHeadFsmStamp_Type()
)
cfprSysdebugCpuOverallHeadFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStamp.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmStamp managed object property")
_CfprSysdebugCpuOverallHeadFsmStatus_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmStatus_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStatus = _CfprSysdebugCpuOverallHeadFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 14),
    _CfprSysdebugCpuOverallHeadFsmStatus_Type()
)
cfprSysdebugCpuOverallHeadFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStatus.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmStatus managed object property")
_CfprSysdebugCpuOverallHeadFsmTry_Type = Gauge32
_CfprSysdebugCpuOverallHeadFsmTry_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmTry = _CfprSysdebugCpuOverallHeadFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 39, 1, 15),
    _CfprSysdebugCpuOverallHeadFsmTry_Type()
)
cfprSysdebugCpuOverallHeadFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTry.setDescription("Cisco Firepower sysdebug:CpuOverallHead:fsmTry managed object property")
_CfprSysdebugCpuOverallHeadFsmTable_Object = MibTable
cfprSysdebugCpuOverallHeadFsmTable = _CfprSysdebugCpuOverallHeadFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40)
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTable.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm managed object table")
_CfprSysdebugCpuOverallHeadFsmEntry_Object = MibTableRow
cfprSysdebugCpuOverallHeadFsmEntry = _CfprSysdebugCpuOverallHeadFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1)
)
cfprSysdebugCpuOverallHeadFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCpuOverallHeadFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmEntry.setDescription("Entry for the cfprSysdebugCpuOverallHeadFsmTable table.")
_CfprSysdebugCpuOverallHeadFsmInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCpuOverallHeadFsmInstanceId_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmInstanceId = _CfprSysdebugCpuOverallHeadFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 1),
    _CfprSysdebugCpuOverallHeadFsmInstanceId_Type()
)
cfprSysdebugCpuOverallHeadFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCpuOverallHeadFsmDn_Type = CfprManagedObjectDn
_CfprSysdebugCpuOverallHeadFsmDn_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmDn = _CfprSysdebugCpuOverallHeadFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 2),
    _CfprSysdebugCpuOverallHeadFsmDn_Type()
)
cfprSysdebugCpuOverallHeadFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmDn.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:dn managed object property")
_CfprSysdebugCpuOverallHeadFsmRn_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmRn_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmRn = _CfprSysdebugCpuOverallHeadFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 3),
    _CfprSysdebugCpuOverallHeadFsmRn_Type()
)
cfprSysdebugCpuOverallHeadFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRn.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:rn managed object property")
_CfprSysdebugCpuOverallHeadFsmCompletionTime_Type = DateAndTime
_CfprSysdebugCpuOverallHeadFsmCompletionTime_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmCompletionTime = _CfprSysdebugCpuOverallHeadFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 4),
    _CfprSysdebugCpuOverallHeadFsmCompletionTime_Type()
)
cfprSysdebugCpuOverallHeadFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmCompletionTime.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:completionTime managed object property")
_CfprSysdebugCpuOverallHeadFsmCurrentFsm_Type = CfprSysdebugCpuOverallHeadFsmCurrentFsm
_CfprSysdebugCpuOverallHeadFsmCurrentFsm_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmCurrentFsm = _CfprSysdebugCpuOverallHeadFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 5),
    _CfprSysdebugCpuOverallHeadFsmCurrentFsm_Type()
)
cfprSysdebugCpuOverallHeadFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmCurrentFsm.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:currentFsm managed object property")
_CfprSysdebugCpuOverallHeadFsmDescrData_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmDescrData_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmDescrData = _CfprSysdebugCpuOverallHeadFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 6),
    _CfprSysdebugCpuOverallHeadFsmDescrData_Type()
)
cfprSysdebugCpuOverallHeadFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmDescrData.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:descr managed object property")
_CfprSysdebugCpuOverallHeadFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugCpuOverallHeadFsmFsmStatus_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmFsmStatus = _CfprSysdebugCpuOverallHeadFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 7),
    _CfprSysdebugCpuOverallHeadFsmFsmStatus_Type()
)
cfprSysdebugCpuOverallHeadFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmFsmStatus.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:fsmStatus managed object property")
_CfprSysdebugCpuOverallHeadFsmProgress_Type = Gauge32
_CfprSysdebugCpuOverallHeadFsmProgress_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmProgress = _CfprSysdebugCpuOverallHeadFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 8),
    _CfprSysdebugCpuOverallHeadFsmProgress_Type()
)
cfprSysdebugCpuOverallHeadFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmProgress.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:progress managed object property")
_CfprSysdebugCpuOverallHeadFsmRmtErrCode_Type = Gauge32
_CfprSysdebugCpuOverallHeadFsmRmtErrCode_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmRmtErrCode = _CfprSysdebugCpuOverallHeadFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 9),
    _CfprSysdebugCpuOverallHeadFsmRmtErrCode_Type()
)
cfprSysdebugCpuOverallHeadFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtErrCode.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:rmtErrCode managed object property")
_CfprSysdebugCpuOverallHeadFsmRmtErrDescr_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmRmtErrDescr_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmRmtErrDescr = _CfprSysdebugCpuOverallHeadFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 10),
    _CfprSysdebugCpuOverallHeadFsmRmtErrDescr_Type()
)
cfprSysdebugCpuOverallHeadFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtErrDescr.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:rmtErrDescr managed object property")
_CfprSysdebugCpuOverallHeadFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugCpuOverallHeadFsmRmtRslt_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmRmtRslt = _CfprSysdebugCpuOverallHeadFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 40, 1, 11),
    _CfprSysdebugCpuOverallHeadFsmRmtRslt_Type()
)
cfprSysdebugCpuOverallHeadFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmRmtRslt.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsm:rmtRslt managed object property")
_CfprSysdebugCpuOverallHeadFsmStageTable_Object = MibTable
cfprSysdebugCpuOverallHeadFsmStageTable = _CfprSysdebugCpuOverallHeadFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41)
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageTable.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmStage managed object table")
_CfprSysdebugCpuOverallHeadFsmStageEntry_Object = MibTableRow
cfprSysdebugCpuOverallHeadFsmStageEntry = _CfprSysdebugCpuOverallHeadFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1)
)
cfprSysdebugCpuOverallHeadFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCpuOverallHeadFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageEntry.setDescription("Entry for the cfprSysdebugCpuOverallHeadFsmStageTable table.")
_CfprSysdebugCpuOverallHeadFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCpuOverallHeadFsmStageInstanceId_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageInstanceId = _CfprSysdebugCpuOverallHeadFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1, 1),
    _CfprSysdebugCpuOverallHeadFsmStageInstanceId_Type()
)
cfprSysdebugCpuOverallHeadFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCpuOverallHeadFsmStageDn_Type = CfprManagedObjectDn
_CfprSysdebugCpuOverallHeadFsmStageDn_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageDn = _CfprSysdebugCpuOverallHeadFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1, 2),
    _CfprSysdebugCpuOverallHeadFsmStageDn_Type()
)
cfprSysdebugCpuOverallHeadFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageDn.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmStage:dn managed object property")
_CfprSysdebugCpuOverallHeadFsmStageRn_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmStageRn_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageRn = _CfprSysdebugCpuOverallHeadFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1, 3),
    _CfprSysdebugCpuOverallHeadFsmStageRn_Type()
)
cfprSysdebugCpuOverallHeadFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageRn.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmStage:rn managed object property")
_CfprSysdebugCpuOverallHeadFsmStageDescrData_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmStageDescrData_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageDescrData = _CfprSysdebugCpuOverallHeadFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1, 4),
    _CfprSysdebugCpuOverallHeadFsmStageDescrData_Type()
)
cfprSysdebugCpuOverallHeadFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageDescrData.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmStage:descr managed object property")
_CfprSysdebugCpuOverallHeadFsmStageLastUpdateTime_Type = DateAndTime
_CfprSysdebugCpuOverallHeadFsmStageLastUpdateTime_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageLastUpdateTime = _CfprSysdebugCpuOverallHeadFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1, 5),
    _CfprSysdebugCpuOverallHeadFsmStageLastUpdateTime_Type()
)
cfprSysdebugCpuOverallHeadFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageLastUpdateTime.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmStage:lastUpdateTime managed object property")
_CfprSysdebugCpuOverallHeadFsmStageName_Type = CfprSysdebugCpuOverallHeadFsmStageName
_CfprSysdebugCpuOverallHeadFsmStageName_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageName = _CfprSysdebugCpuOverallHeadFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1, 6),
    _CfprSysdebugCpuOverallHeadFsmStageName_Type()
)
cfprSysdebugCpuOverallHeadFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageName.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmStage:name managed object property")
_CfprSysdebugCpuOverallHeadFsmStageOrder_Type = Gauge32
_CfprSysdebugCpuOverallHeadFsmStageOrder_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageOrder = _CfprSysdebugCpuOverallHeadFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1, 7),
    _CfprSysdebugCpuOverallHeadFsmStageOrder_Type()
)
cfprSysdebugCpuOverallHeadFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageOrder.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmStage:order managed object property")
_CfprSysdebugCpuOverallHeadFsmStageRetry_Type = Gauge32
_CfprSysdebugCpuOverallHeadFsmStageRetry_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageRetry = _CfprSysdebugCpuOverallHeadFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1, 8),
    _CfprSysdebugCpuOverallHeadFsmStageRetry_Type()
)
cfprSysdebugCpuOverallHeadFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageRetry.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmStage:retry managed object property")
_CfprSysdebugCpuOverallHeadFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugCpuOverallHeadFsmStageStageStatus_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmStageStageStatus = _CfprSysdebugCpuOverallHeadFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 41, 1, 9),
    _CfprSysdebugCpuOverallHeadFsmStageStageStatus_Type()
)
cfprSysdebugCpuOverallHeadFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmStageStageStatus.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmStage:stageStatus managed object property")
_CfprSysdebugCpuOverallHeadFsmTaskTable_Object = MibTable
cfprSysdebugCpuOverallHeadFsmTaskTable = _CfprSysdebugCpuOverallHeadFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 42)
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskTable.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmTask managed object table")
_CfprSysdebugCpuOverallHeadFsmTaskEntry_Object = MibTableRow
cfprSysdebugCpuOverallHeadFsmTaskEntry = _CfprSysdebugCpuOverallHeadFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 42, 1)
)
cfprSysdebugCpuOverallHeadFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCpuOverallHeadFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskEntry.setDescription("Entry for the cfprSysdebugCpuOverallHeadFsmTaskTable table.")
_CfprSysdebugCpuOverallHeadFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCpuOverallHeadFsmTaskInstanceId_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmTaskInstanceId = _CfprSysdebugCpuOverallHeadFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 42, 1, 1),
    _CfprSysdebugCpuOverallHeadFsmTaskInstanceId_Type()
)
cfprSysdebugCpuOverallHeadFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCpuOverallHeadFsmTaskDn_Type = CfprManagedObjectDn
_CfprSysdebugCpuOverallHeadFsmTaskDn_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmTaskDn = _CfprSysdebugCpuOverallHeadFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 42, 1, 2),
    _CfprSysdebugCpuOverallHeadFsmTaskDn_Type()
)
cfprSysdebugCpuOverallHeadFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskDn.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmTask:dn managed object property")
_CfprSysdebugCpuOverallHeadFsmTaskRn_Type = SnmpAdminString
_CfprSysdebugCpuOverallHeadFsmTaskRn_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmTaskRn = _CfprSysdebugCpuOverallHeadFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 42, 1, 3),
    _CfprSysdebugCpuOverallHeadFsmTaskRn_Type()
)
cfprSysdebugCpuOverallHeadFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskRn.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmTask:rn managed object property")
_CfprSysdebugCpuOverallHeadFsmTaskCompletion_Type = CfprFsmCompletion
_CfprSysdebugCpuOverallHeadFsmTaskCompletion_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmTaskCompletion = _CfprSysdebugCpuOverallHeadFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 42, 1, 4),
    _CfprSysdebugCpuOverallHeadFsmTaskCompletion_Type()
)
cfprSysdebugCpuOverallHeadFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskCompletion.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmTask:completion managed object property")
_CfprSysdebugCpuOverallHeadFsmTaskFlags_Type = CfprFsmFlags
_CfprSysdebugCpuOverallHeadFsmTaskFlags_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmTaskFlags = _CfprSysdebugCpuOverallHeadFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 42, 1, 5),
    _CfprSysdebugCpuOverallHeadFsmTaskFlags_Type()
)
cfprSysdebugCpuOverallHeadFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskFlags.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmTask:flags managed object property")
_CfprSysdebugCpuOverallHeadFsmTaskItem_Type = CfprSysdebugCpuOverallHeadFsmTaskItem
_CfprSysdebugCpuOverallHeadFsmTaskItem_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmTaskItem = _CfprSysdebugCpuOverallHeadFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 42, 1, 6),
    _CfprSysdebugCpuOverallHeadFsmTaskItem_Type()
)
cfprSysdebugCpuOverallHeadFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskItem.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmTask:item managed object property")
_CfprSysdebugCpuOverallHeadFsmTaskSeqId_Type = Gauge32
_CfprSysdebugCpuOverallHeadFsmTaskSeqId_Object = MibTableColumn
cfprSysdebugCpuOverallHeadFsmTaskSeqId = _CfprSysdebugCpuOverallHeadFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 42, 1, 7),
    _CfprSysdebugCpuOverallHeadFsmTaskSeqId_Type()
)
cfprSysdebugCpuOverallHeadFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuOverallHeadFsmTaskSeqId.setDescription("Cisco Firepower sysdebug:CpuOverallHeadFsmTask:seqId managed object property")
_CfprSysdebugCpuProcessTable_Object = MibTable
cfprSysdebugCpuProcessTable = _CfprSysdebugCpuProcessTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 43)
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessTable.setDescription("Cisco Firepower sysdebug:CpuProcess managed object table")
_CfprSysdebugCpuProcessEntry_Object = MibTableRow
cfprSysdebugCpuProcessEntry = _CfprSysdebugCpuProcessEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 43, 1)
)
cfprSysdebugCpuProcessEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCpuProcessInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessEntry.setDescription("Entry for the cfprSysdebugCpuProcessTable table.")
_CfprSysdebugCpuProcessInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCpuProcessInstanceId_Object = MibTableColumn
cfprSysdebugCpuProcessInstanceId = _CfprSysdebugCpuProcessInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 43, 1, 1),
    _CfprSysdebugCpuProcessInstanceId_Type()
)
cfprSysdebugCpuProcessInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCpuProcessDn_Type = CfprManagedObjectDn
_CfprSysdebugCpuProcessDn_Object = MibTableColumn
cfprSysdebugCpuProcessDn = _CfprSysdebugCpuProcessDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 43, 1, 2),
    _CfprSysdebugCpuProcessDn_Type()
)
cfprSysdebugCpuProcessDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessDn.setDescription("Cisco Firepower sysdebug:CpuProcess:dn managed object property")
_CfprSysdebugCpuProcessRn_Type = SnmpAdminString
_CfprSysdebugCpuProcessRn_Object = MibTableColumn
cfprSysdebugCpuProcessRn = _CfprSysdebugCpuProcessRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 43, 1, 3),
    _CfprSysdebugCpuProcessRn_Type()
)
cfprSysdebugCpuProcessRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessRn.setDescription("Cisco Firepower sysdebug:CpuProcess:rn managed object property")
_CfprSysdebugCpuProcessGenTime_Type = DateAndTime
_CfprSysdebugCpuProcessGenTime_Object = MibTableColumn
cfprSysdebugCpuProcessGenTime = _CfprSysdebugCpuProcessGenTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 43, 1, 4),
    _CfprSysdebugCpuProcessGenTime_Type()
)
cfprSysdebugCpuProcessGenTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessGenTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessGenTime.setDescription("Cisco Firepower sysdebug:CpuProcess:genTime managed object property")
_CfprSysdebugCpuProcessPid_Type = Gauge32
_CfprSysdebugCpuProcessPid_Object = MibTableColumn
cfprSysdebugCpuProcessPid = _CfprSysdebugCpuProcessPid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 43, 1, 5),
    _CfprSysdebugCpuProcessPid_Type()
)
cfprSysdebugCpuProcessPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessPid.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessPid.setDescription("Cisco Firepower sysdebug:CpuProcess:pid managed object property")
_CfprSysdebugCpuProcessProcess_Type = SnmpAdminString
_CfprSysdebugCpuProcessProcess_Object = MibTableColumn
cfprSysdebugCpuProcessProcess = _CfprSysdebugCpuProcessProcess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 43, 1, 6),
    _CfprSysdebugCpuProcessProcess_Type()
)
cfprSysdebugCpuProcessProcess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessProcess.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessProcess.setDescription("Cisco Firepower sysdebug:CpuProcess:process managed object property")
_CfprSysdebugCpuProcessUsagePct_Type = Gauge32
_CfprSysdebugCpuProcessUsagePct_Object = MibTableColumn
cfprSysdebugCpuProcessUsagePct = _CfprSysdebugCpuProcessUsagePct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 43, 1, 7),
    _CfprSysdebugCpuProcessUsagePct_Type()
)
cfprSysdebugCpuProcessUsagePct.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessUsagePct.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessUsagePct.setDescription("Cisco Firepower sysdebug:CpuProcess:usagePct managed object property")
_CfprSysdebugCpuProcessHeadTable_Object = MibTable
cfprSysdebugCpuProcessHeadTable = _CfprSysdebugCpuProcessHeadTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 44)
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadTable.setDescription("Cisco Firepower sysdebug:CpuProcessHead managed object table")
_CfprSysdebugCpuProcessHeadEntry_Object = MibTableRow
cfprSysdebugCpuProcessHeadEntry = _CfprSysdebugCpuProcessHeadEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 44, 1)
)
cfprSysdebugCpuProcessHeadEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugCpuProcessHeadInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadEntry.setDescription("Entry for the cfprSysdebugCpuProcessHeadTable table.")
_CfprSysdebugCpuProcessHeadInstanceId_Type = CfprManagedObjectId
_CfprSysdebugCpuProcessHeadInstanceId_Object = MibTableColumn
cfprSysdebugCpuProcessHeadInstanceId = _CfprSysdebugCpuProcessHeadInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 44, 1, 1),
    _CfprSysdebugCpuProcessHeadInstanceId_Type()
)
cfprSysdebugCpuProcessHeadInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugCpuProcessHeadDn_Type = CfprManagedObjectDn
_CfprSysdebugCpuProcessHeadDn_Object = MibTableColumn
cfprSysdebugCpuProcessHeadDn = _CfprSysdebugCpuProcessHeadDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 44, 1, 2),
    _CfprSysdebugCpuProcessHeadDn_Type()
)
cfprSysdebugCpuProcessHeadDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadDn.setDescription("Cisco Firepower sysdebug:CpuProcessHead:dn managed object property")
_CfprSysdebugCpuProcessHeadRn_Type = SnmpAdminString
_CfprSysdebugCpuProcessHeadRn_Object = MibTableColumn
cfprSysdebugCpuProcessHeadRn = _CfprSysdebugCpuProcessHeadRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 44, 1, 3),
    _CfprSysdebugCpuProcessHeadRn_Type()
)
cfprSysdebugCpuProcessHeadRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugCpuProcessHeadRn.setDescription("Cisco Firepower sysdebug:CpuProcessHead:rn managed object property")
_CfprSysdebugDebugMemLeakTable_Object = MibTable
cfprSysdebugDebugMemLeakTable = _CfprSysdebugDebugMemLeakTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45)
)
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakTable.setDescription("Cisco Firepower sysdebug:DebugMemLeak managed object table")
_CfprSysdebugDebugMemLeakEntry_Object = MibTableRow
cfprSysdebugDebugMemLeakEntry = _CfprSysdebugDebugMemLeakEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1)
)
cfprSysdebugDebugMemLeakEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugDebugMemLeakInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakEntry.setDescription("Entry for the cfprSysdebugDebugMemLeakTable table.")
_CfprSysdebugDebugMemLeakInstanceId_Type = CfprManagedObjectId
_CfprSysdebugDebugMemLeakInstanceId_Object = MibTableColumn
cfprSysdebugDebugMemLeakInstanceId = _CfprSysdebugDebugMemLeakInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 1),
    _CfprSysdebugDebugMemLeakInstanceId_Type()
)
cfprSysdebugDebugMemLeakInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugDebugMemLeakDn_Type = CfprManagedObjectDn
_CfprSysdebugDebugMemLeakDn_Object = MibTableColumn
cfprSysdebugDebugMemLeakDn = _CfprSysdebugDebugMemLeakDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 2),
    _CfprSysdebugDebugMemLeakDn_Type()
)
cfprSysdebugDebugMemLeakDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakDn.setDescription("Cisco Firepower sysdebug:DebugMemLeak:dn managed object property")
_CfprSysdebugDebugMemLeakRn_Type = SnmpAdminString
_CfprSysdebugDebugMemLeakRn_Object = MibTableColumn
cfprSysdebugDebugMemLeakRn = _CfprSysdebugDebugMemLeakRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 3),
    _CfprSysdebugDebugMemLeakRn_Type()
)
cfprSysdebugDebugMemLeakRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakRn.setDescription("Cisco Firepower sysdebug:DebugMemLeak:rn managed object property")
_CfprSysdebugDebugMemLeakLogStatusAppAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusAppAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusAppAG = _CfprSysdebugDebugMemLeakLogStatusAppAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 4),
    _CfprSysdebugDebugMemLeakLogStatusAppAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusAppAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusAppAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusAppAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusAppAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusBladeAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusBladeAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusBladeAG = _CfprSysdebugDebugMemLeakLogStatusBladeAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 5),
    _CfprSysdebugDebugMemLeakLogStatusBladeAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusBladeAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusBladeAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusBladeAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusBladeAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusDcosAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusDcosAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusDcosAG = _CfprSysdebugDebugMemLeakLogStatusDcosAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 6),
    _CfprSysdebugDebugMemLeakLogStatusDcosAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusDcosAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusDcosAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusDcosAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusDcosAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusDme_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusDme_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusDme = _CfprSysdebugDebugMemLeakLogStatusDme_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 7),
    _CfprSysdebugDebugMemLeakLogStatusDme_Type()
)
cfprSysdebugDebugMemLeakLogStatusDme.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusDme.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusDme.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusDme managed object property")
_CfprSysdebugDebugMemLeakLogStatusExtvmmAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusExtvmmAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusExtvmmAG = _CfprSysdebugDebugMemLeakLogStatusExtvmmAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 8),
    _CfprSysdebugDebugMemLeakLogStatusExtvmmAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusExtvmmAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusExtvmmAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusExtvmmAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusExtvmmAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusHostagentAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusHostagentAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusHostagentAG = _CfprSysdebugDebugMemLeakLogStatusHostagentAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 9),
    _CfprSysdebugDebugMemLeakLogStatusHostagentAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusHostagentAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusHostagentAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusHostagentAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusHostagentAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusLicenseAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusLicenseAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusLicenseAG = _CfprSysdebugDebugMemLeakLogStatusLicenseAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 10),
    _CfprSysdebugDebugMemLeakLogStatusLicenseAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusLicenseAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusLicenseAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusLicenseAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusLicenseAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusNicAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusNicAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusNicAG = _CfprSysdebugDebugMemLeakLogStatusNicAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 11),
    _CfprSysdebugDebugMemLeakLogStatusNicAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusNicAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusNicAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusNicAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusNicAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusPortAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusPortAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusPortAG = _CfprSysdebugDebugMemLeakLogStatusPortAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 12),
    _CfprSysdebugDebugMemLeakLogStatusPortAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusPortAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusPortAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusPortAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusPortAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusRsdAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusRsdAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusRsdAG = _CfprSysdebugDebugMemLeakLogStatusRsdAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 13),
    _CfprSysdebugDebugMemLeakLogStatusRsdAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusRsdAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusRsdAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusRsdAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusRsdAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusServiceOrchAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusServiceOrchAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusServiceOrchAG = _CfprSysdebugDebugMemLeakLogStatusServiceOrchAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 14),
    _CfprSysdebugDebugMemLeakLogStatusServiceOrchAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusServiceOrchAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusServiceOrchAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusServiceOrchAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusServiceOrchAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusSessionmgrAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusSessionmgrAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusSessionmgrAG = _CfprSysdebugDebugMemLeakLogStatusSessionmgrAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 15),
    _CfprSysdebugDebugMemLeakLogStatusSessionmgrAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusSessionmgrAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusSessionmgrAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusSessionmgrAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusSessionmgrAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusStatsAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusStatsAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusStatsAG = _CfprSysdebugDebugMemLeakLogStatusStatsAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 16),
    _CfprSysdebugDebugMemLeakLogStatusStatsAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusStatsAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusStatsAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusStatsAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusStatsAG managed object property")
_CfprSysdebugDebugMemLeakLogStatusSvcmonAG_Type = CfprSysdebugLogState
_CfprSysdebugDebugMemLeakLogStatusSvcmonAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakLogStatusSvcmonAG = _CfprSysdebugDebugMemLeakLogStatusSvcmonAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 17),
    _CfprSysdebugDebugMemLeakLogStatusSvcmonAG_Type()
)
cfprSysdebugDebugMemLeakLogStatusSvcmonAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusSvcmonAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakLogStatusSvcmonAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:logStatusSvcmonAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagAppAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagAppAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagAppAG = _CfprSysdebugDebugMemLeakStackTraceFlagAppAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 18),
    _CfprSysdebugDebugMemLeakStackTraceFlagAppAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagAppAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagAppAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagAppAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagAppAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagBladeAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagBladeAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagBladeAG = _CfprSysdebugDebugMemLeakStackTraceFlagBladeAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 19),
    _CfprSysdebugDebugMemLeakStackTraceFlagBladeAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagBladeAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagBladeAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagBladeAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagBladeAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagDcosAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagDcosAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagDcosAG = _CfprSysdebugDebugMemLeakStackTraceFlagDcosAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 20),
    _CfprSysdebugDebugMemLeakStackTraceFlagDcosAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagDcosAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagDcosAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagDcosAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagDcosAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagDme_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagDme_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagDme = _CfprSysdebugDebugMemLeakStackTraceFlagDme_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 21),
    _CfprSysdebugDebugMemLeakStackTraceFlagDme_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagDme.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagDme.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagDme.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagDme managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG = _CfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 22),
    _CfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagExtvmmAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagHostagentAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagHostagentAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagHostagentAG = _CfprSysdebugDebugMemLeakStackTraceFlagHostagentAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 23),
    _CfprSysdebugDebugMemLeakStackTraceFlagHostagentAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagHostagentAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagHostagentAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagHostagentAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagHostagentAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagLicenseAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagLicenseAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagLicenseAG = _CfprSysdebugDebugMemLeakStackTraceFlagLicenseAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 24),
    _CfprSysdebugDebugMemLeakStackTraceFlagLicenseAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagLicenseAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagLicenseAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagLicenseAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagLicenseAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagNicAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagNicAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagNicAG = _CfprSysdebugDebugMemLeakStackTraceFlagNicAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 25),
    _CfprSysdebugDebugMemLeakStackTraceFlagNicAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagNicAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagNicAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagNicAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagNicAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagPortAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagPortAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagPortAG = _CfprSysdebugDebugMemLeakStackTraceFlagPortAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 26),
    _CfprSysdebugDebugMemLeakStackTraceFlagPortAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagPortAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagPortAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagPortAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagPortAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagRsdAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagRsdAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagRsdAG = _CfprSysdebugDebugMemLeakStackTraceFlagRsdAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 27),
    _CfprSysdebugDebugMemLeakStackTraceFlagRsdAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagRsdAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagRsdAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagRsdAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagRsdAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG = _CfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 28),
    _CfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagServiceOrchAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG = _CfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 29),
    _CfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagSessionmgrAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagStatsAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagStatsAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagStatsAG = _CfprSysdebugDebugMemLeakStackTraceFlagStatsAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 30),
    _CfprSysdebugDebugMemLeakStackTraceFlagStatsAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagStatsAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagStatsAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagStatsAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagStatsAG managed object property")
_CfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG_Type = CfprSysdebugStackFlag
_CfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG_Object = MibTableColumn
cfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG = _CfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 45, 1, 31),
    _CfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG_Type()
)
cfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG.setDescription("Cisco Firepower sysdebug:DebugMemLeak:stackTraceFlagSvcmonAG managed object property")
_CfprSysdebugMemoryHeadTable_Object = MibTable
cfprSysdebugMemoryHeadTable = _CfprSysdebugMemoryHeadTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46)
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadTable.setDescription("Cisco Firepower sysdebug:MemoryHead managed object table")
_CfprSysdebugMemoryHeadEntry_Object = MibTableRow
cfprSysdebugMemoryHeadEntry = _CfprSysdebugMemoryHeadEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1)
)
cfprSysdebugMemoryHeadEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugMemoryHeadInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadEntry.setDescription("Entry for the cfprSysdebugMemoryHeadTable table.")
_CfprSysdebugMemoryHeadInstanceId_Type = CfprManagedObjectId
_CfprSysdebugMemoryHeadInstanceId_Object = MibTableColumn
cfprSysdebugMemoryHeadInstanceId = _CfprSysdebugMemoryHeadInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 1),
    _CfprSysdebugMemoryHeadInstanceId_Type()
)
cfprSysdebugMemoryHeadInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugMemoryHeadDn_Type = CfprManagedObjectDn
_CfprSysdebugMemoryHeadDn_Object = MibTableColumn
cfprSysdebugMemoryHeadDn = _CfprSysdebugMemoryHeadDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 2),
    _CfprSysdebugMemoryHeadDn_Type()
)
cfprSysdebugMemoryHeadDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadDn.setDescription("Cisco Firepower sysdebug:MemoryHead:dn managed object property")
_CfprSysdebugMemoryHeadRn_Type = SnmpAdminString
_CfprSysdebugMemoryHeadRn_Object = MibTableColumn
cfprSysdebugMemoryHeadRn = _CfprSysdebugMemoryHeadRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 3),
    _CfprSysdebugMemoryHeadRn_Type()
)
cfprSysdebugMemoryHeadRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadRn.setDescription("Cisco Firepower sysdebug:MemoryHead:rn managed object property")
_CfprSysdebugMemoryHeadAdminState_Type = CfprSysdebugAdminState
_CfprSysdebugMemoryHeadAdminState_Object = MibTableColumn
cfprSysdebugMemoryHeadAdminState = _CfprSysdebugMemoryHeadAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 4),
    _CfprSysdebugMemoryHeadAdminState_Type()
)
cfprSysdebugMemoryHeadAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadAdminState.setDescription("Cisco Firepower sysdebug:MemoryHead:adminState managed object property")
_CfprSysdebugMemoryHeadFaultThreshold_Type = CfprSysdebugThresholdLimit
_CfprSysdebugMemoryHeadFaultThreshold_Object = MibTableColumn
cfprSysdebugMemoryHeadFaultThreshold = _CfprSysdebugMemoryHeadFaultThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 5),
    _CfprSysdebugMemoryHeadFaultThreshold_Type()
)
cfprSysdebugMemoryHeadFaultThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFaultThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFaultThreshold.setDescription("Cisco Firepower sysdebug:MemoryHead:faultThreshold managed object property")
_CfprSysdebugMemoryHeadFsmDescr_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmDescr_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmDescr = _CfprSysdebugMemoryHeadFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 6),
    _CfprSysdebugMemoryHeadFsmDescr_Type()
)
cfprSysdebugMemoryHeadFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmDescr.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmDescr managed object property")
_CfprSysdebugMemoryHeadFsmPrev_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmPrev_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmPrev = _CfprSysdebugMemoryHeadFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 7),
    _CfprSysdebugMemoryHeadFsmPrev_Type()
)
cfprSysdebugMemoryHeadFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmPrev.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmPrev managed object property")
_CfprSysdebugMemoryHeadFsmProgr_Type = Gauge32
_CfprSysdebugMemoryHeadFsmProgr_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmProgr = _CfprSysdebugMemoryHeadFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 8),
    _CfprSysdebugMemoryHeadFsmProgr_Type()
)
cfprSysdebugMemoryHeadFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmProgr.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmProgr managed object property")
_CfprSysdebugMemoryHeadFsmRmtInvErrCode_Type = Gauge32
_CfprSysdebugMemoryHeadFsmRmtInvErrCode_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmRmtInvErrCode = _CfprSysdebugMemoryHeadFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 9),
    _CfprSysdebugMemoryHeadFsmRmtInvErrCode_Type()
)
cfprSysdebugMemoryHeadFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtInvErrCode.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmRmtInvErrCode managed object property")
_CfprSysdebugMemoryHeadFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmRmtInvErrDescr_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmRmtInvErrDescr = _CfprSysdebugMemoryHeadFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 10),
    _CfprSysdebugMemoryHeadFsmRmtInvErrDescr_Type()
)
cfprSysdebugMemoryHeadFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtInvErrDescr.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmRmtInvErrDescr managed object property")
_CfprSysdebugMemoryHeadFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugMemoryHeadFsmRmtInvRslt_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmRmtInvRslt = _CfprSysdebugMemoryHeadFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 11),
    _CfprSysdebugMemoryHeadFsmRmtInvRslt_Type()
)
cfprSysdebugMemoryHeadFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtInvRslt.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmRmtInvRslt managed object property")
_CfprSysdebugMemoryHeadFsmStageDescr_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmStageDescr_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageDescr = _CfprSysdebugMemoryHeadFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 12),
    _CfprSysdebugMemoryHeadFsmStageDescr_Type()
)
cfprSysdebugMemoryHeadFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageDescr.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmStageDescr managed object property")
_CfprSysdebugMemoryHeadFsmStamp_Type = DateAndTime
_CfprSysdebugMemoryHeadFsmStamp_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStamp = _CfprSysdebugMemoryHeadFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 13),
    _CfprSysdebugMemoryHeadFsmStamp_Type()
)
cfprSysdebugMemoryHeadFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStamp.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmStamp managed object property")
_CfprSysdebugMemoryHeadFsmStatus_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmStatus_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStatus = _CfprSysdebugMemoryHeadFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 14),
    _CfprSysdebugMemoryHeadFsmStatus_Type()
)
cfprSysdebugMemoryHeadFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStatus.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmStatus managed object property")
_CfprSysdebugMemoryHeadFsmTry_Type = Gauge32
_CfprSysdebugMemoryHeadFsmTry_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmTry = _CfprSysdebugMemoryHeadFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 46, 1, 15),
    _CfprSysdebugMemoryHeadFsmTry_Type()
)
cfprSysdebugMemoryHeadFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTry.setDescription("Cisco Firepower sysdebug:MemoryHead:fsmTry managed object property")
_CfprSysdebugMemoryHeadFsmTable_Object = MibTable
cfprSysdebugMemoryHeadFsmTable = _CfprSysdebugMemoryHeadFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47)
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTable.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm managed object table")
_CfprSysdebugMemoryHeadFsmEntry_Object = MibTableRow
cfprSysdebugMemoryHeadFsmEntry = _CfprSysdebugMemoryHeadFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1)
)
cfprSysdebugMemoryHeadFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugMemoryHeadFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmEntry.setDescription("Entry for the cfprSysdebugMemoryHeadFsmTable table.")
_CfprSysdebugMemoryHeadFsmInstanceId_Type = CfprManagedObjectId
_CfprSysdebugMemoryHeadFsmInstanceId_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmInstanceId = _CfprSysdebugMemoryHeadFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 1),
    _CfprSysdebugMemoryHeadFsmInstanceId_Type()
)
cfprSysdebugMemoryHeadFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugMemoryHeadFsmDn_Type = CfprManagedObjectDn
_CfprSysdebugMemoryHeadFsmDn_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmDn = _CfprSysdebugMemoryHeadFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 2),
    _CfprSysdebugMemoryHeadFsmDn_Type()
)
cfprSysdebugMemoryHeadFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmDn.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:dn managed object property")
_CfprSysdebugMemoryHeadFsmRn_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmRn_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmRn = _CfprSysdebugMemoryHeadFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 3),
    _CfprSysdebugMemoryHeadFsmRn_Type()
)
cfprSysdebugMemoryHeadFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRn.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:rn managed object property")
_CfprSysdebugMemoryHeadFsmCompletionTime_Type = DateAndTime
_CfprSysdebugMemoryHeadFsmCompletionTime_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmCompletionTime = _CfprSysdebugMemoryHeadFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 4),
    _CfprSysdebugMemoryHeadFsmCompletionTime_Type()
)
cfprSysdebugMemoryHeadFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmCompletionTime.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:completionTime managed object property")
_CfprSysdebugMemoryHeadFsmCurrentFsm_Type = CfprSysdebugMemoryHeadFsmCurrentFsm
_CfprSysdebugMemoryHeadFsmCurrentFsm_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmCurrentFsm = _CfprSysdebugMemoryHeadFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 5),
    _CfprSysdebugMemoryHeadFsmCurrentFsm_Type()
)
cfprSysdebugMemoryHeadFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmCurrentFsm.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:currentFsm managed object property")
_CfprSysdebugMemoryHeadFsmDescrData_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmDescrData_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmDescrData = _CfprSysdebugMemoryHeadFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 6),
    _CfprSysdebugMemoryHeadFsmDescrData_Type()
)
cfprSysdebugMemoryHeadFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmDescrData.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:descr managed object property")
_CfprSysdebugMemoryHeadFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugMemoryHeadFsmFsmStatus_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmFsmStatus = _CfprSysdebugMemoryHeadFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 7),
    _CfprSysdebugMemoryHeadFsmFsmStatus_Type()
)
cfprSysdebugMemoryHeadFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmFsmStatus.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:fsmStatus managed object property")
_CfprSysdebugMemoryHeadFsmProgress_Type = Gauge32
_CfprSysdebugMemoryHeadFsmProgress_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmProgress = _CfprSysdebugMemoryHeadFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 8),
    _CfprSysdebugMemoryHeadFsmProgress_Type()
)
cfprSysdebugMemoryHeadFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmProgress.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:progress managed object property")
_CfprSysdebugMemoryHeadFsmRmtErrCode_Type = Gauge32
_CfprSysdebugMemoryHeadFsmRmtErrCode_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmRmtErrCode = _CfprSysdebugMemoryHeadFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 9),
    _CfprSysdebugMemoryHeadFsmRmtErrCode_Type()
)
cfprSysdebugMemoryHeadFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtErrCode.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:rmtErrCode managed object property")
_CfprSysdebugMemoryHeadFsmRmtErrDescr_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmRmtErrDescr_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmRmtErrDescr = _CfprSysdebugMemoryHeadFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 10),
    _CfprSysdebugMemoryHeadFsmRmtErrDescr_Type()
)
cfprSysdebugMemoryHeadFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtErrDescr.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:rmtErrDescr managed object property")
_CfprSysdebugMemoryHeadFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprSysdebugMemoryHeadFsmRmtRslt_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmRmtRslt = _CfprSysdebugMemoryHeadFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 47, 1, 11),
    _CfprSysdebugMemoryHeadFsmRmtRslt_Type()
)
cfprSysdebugMemoryHeadFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmRmtRslt.setDescription("Cisco Firepower sysdebug:MemoryHeadFsm:rmtRslt managed object property")
_CfprSysdebugMemoryHeadFsmStageTable_Object = MibTable
cfprSysdebugMemoryHeadFsmStageTable = _CfprSysdebugMemoryHeadFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48)
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageTable.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmStage managed object table")
_CfprSysdebugMemoryHeadFsmStageEntry_Object = MibTableRow
cfprSysdebugMemoryHeadFsmStageEntry = _CfprSysdebugMemoryHeadFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1)
)
cfprSysdebugMemoryHeadFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugMemoryHeadFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageEntry.setDescription("Entry for the cfprSysdebugMemoryHeadFsmStageTable table.")
_CfprSysdebugMemoryHeadFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSysdebugMemoryHeadFsmStageInstanceId_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageInstanceId = _CfprSysdebugMemoryHeadFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1, 1),
    _CfprSysdebugMemoryHeadFsmStageInstanceId_Type()
)
cfprSysdebugMemoryHeadFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugMemoryHeadFsmStageDn_Type = CfprManagedObjectDn
_CfprSysdebugMemoryHeadFsmStageDn_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageDn = _CfprSysdebugMemoryHeadFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1, 2),
    _CfprSysdebugMemoryHeadFsmStageDn_Type()
)
cfprSysdebugMemoryHeadFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageDn.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmStage:dn managed object property")
_CfprSysdebugMemoryHeadFsmStageRn_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmStageRn_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageRn = _CfprSysdebugMemoryHeadFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1, 3),
    _CfprSysdebugMemoryHeadFsmStageRn_Type()
)
cfprSysdebugMemoryHeadFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageRn.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmStage:rn managed object property")
_CfprSysdebugMemoryHeadFsmStageDescrData_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmStageDescrData_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageDescrData = _CfprSysdebugMemoryHeadFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1, 4),
    _CfprSysdebugMemoryHeadFsmStageDescrData_Type()
)
cfprSysdebugMemoryHeadFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageDescrData.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmStage:descr managed object property")
_CfprSysdebugMemoryHeadFsmStageLastUpdateTime_Type = DateAndTime
_CfprSysdebugMemoryHeadFsmStageLastUpdateTime_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageLastUpdateTime = _CfprSysdebugMemoryHeadFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1, 5),
    _CfprSysdebugMemoryHeadFsmStageLastUpdateTime_Type()
)
cfprSysdebugMemoryHeadFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageLastUpdateTime.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmStage:lastUpdateTime managed object property")
_CfprSysdebugMemoryHeadFsmStageName_Type = CfprSysdebugMemoryHeadFsmStageName
_CfprSysdebugMemoryHeadFsmStageName_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageName = _CfprSysdebugMemoryHeadFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1, 6),
    _CfprSysdebugMemoryHeadFsmStageName_Type()
)
cfprSysdebugMemoryHeadFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageName.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmStage:name managed object property")
_CfprSysdebugMemoryHeadFsmStageOrder_Type = Gauge32
_CfprSysdebugMemoryHeadFsmStageOrder_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageOrder = _CfprSysdebugMemoryHeadFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1, 7),
    _CfprSysdebugMemoryHeadFsmStageOrder_Type()
)
cfprSysdebugMemoryHeadFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageOrder.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmStage:order managed object property")
_CfprSysdebugMemoryHeadFsmStageRetry_Type = Gauge32
_CfprSysdebugMemoryHeadFsmStageRetry_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageRetry = _CfprSysdebugMemoryHeadFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1, 8),
    _CfprSysdebugMemoryHeadFsmStageRetry_Type()
)
cfprSysdebugMemoryHeadFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageRetry.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmStage:retry managed object property")
_CfprSysdebugMemoryHeadFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprSysdebugMemoryHeadFsmStageStageStatus_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmStageStageStatus = _CfprSysdebugMemoryHeadFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 48, 1, 9),
    _CfprSysdebugMemoryHeadFsmStageStageStatus_Type()
)
cfprSysdebugMemoryHeadFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmStageStageStatus.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmStage:stageStatus managed object property")
_CfprSysdebugMemoryHeadFsmTaskTable_Object = MibTable
cfprSysdebugMemoryHeadFsmTaskTable = _CfprSysdebugMemoryHeadFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 49)
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskTable.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmTask managed object table")
_CfprSysdebugMemoryHeadFsmTaskEntry_Object = MibTableRow
cfprSysdebugMemoryHeadFsmTaskEntry = _CfprSysdebugMemoryHeadFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 49, 1)
)
cfprSysdebugMemoryHeadFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugMemoryHeadFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskEntry.setDescription("Entry for the cfprSysdebugMemoryHeadFsmTaskTable table.")
_CfprSysdebugMemoryHeadFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSysdebugMemoryHeadFsmTaskInstanceId_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmTaskInstanceId = _CfprSysdebugMemoryHeadFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 49, 1, 1),
    _CfprSysdebugMemoryHeadFsmTaskInstanceId_Type()
)
cfprSysdebugMemoryHeadFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugMemoryHeadFsmTaskDn_Type = CfprManagedObjectDn
_CfprSysdebugMemoryHeadFsmTaskDn_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmTaskDn = _CfprSysdebugMemoryHeadFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 49, 1, 2),
    _CfprSysdebugMemoryHeadFsmTaskDn_Type()
)
cfprSysdebugMemoryHeadFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskDn.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmTask:dn managed object property")
_CfprSysdebugMemoryHeadFsmTaskRn_Type = SnmpAdminString
_CfprSysdebugMemoryHeadFsmTaskRn_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmTaskRn = _CfprSysdebugMemoryHeadFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 49, 1, 3),
    _CfprSysdebugMemoryHeadFsmTaskRn_Type()
)
cfprSysdebugMemoryHeadFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskRn.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmTask:rn managed object property")
_CfprSysdebugMemoryHeadFsmTaskCompletion_Type = CfprFsmCompletion
_CfprSysdebugMemoryHeadFsmTaskCompletion_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmTaskCompletion = _CfprSysdebugMemoryHeadFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 49, 1, 4),
    _CfprSysdebugMemoryHeadFsmTaskCompletion_Type()
)
cfprSysdebugMemoryHeadFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskCompletion.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmTask:completion managed object property")
_CfprSysdebugMemoryHeadFsmTaskFlags_Type = CfprFsmFlags
_CfprSysdebugMemoryHeadFsmTaskFlags_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmTaskFlags = _CfprSysdebugMemoryHeadFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 49, 1, 5),
    _CfprSysdebugMemoryHeadFsmTaskFlags_Type()
)
cfprSysdebugMemoryHeadFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskFlags.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmTask:flags managed object property")
_CfprSysdebugMemoryHeadFsmTaskItem_Type = CfprSysdebugMemoryHeadFsmTaskItem
_CfprSysdebugMemoryHeadFsmTaskItem_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmTaskItem = _CfprSysdebugMemoryHeadFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 49, 1, 6),
    _CfprSysdebugMemoryHeadFsmTaskItem_Type()
)
cfprSysdebugMemoryHeadFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskItem.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmTask:item managed object property")
_CfprSysdebugMemoryHeadFsmTaskSeqId_Type = Gauge32
_CfprSysdebugMemoryHeadFsmTaskSeqId_Object = MibTableColumn
cfprSysdebugMemoryHeadFsmTaskSeqId = _CfprSysdebugMemoryHeadFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 49, 1, 7),
    _CfprSysdebugMemoryHeadFsmTaskSeqId_Type()
)
cfprSysdebugMemoryHeadFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryHeadFsmTaskSeqId.setDescription("Cisco Firepower sysdebug:MemoryHeadFsmTask:seqId managed object property")
_CfprSysdebugMemoryOverallTable_Object = MibTable
cfprSysdebugMemoryOverallTable = _CfprSysdebugMemoryOverallTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50)
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallTable.setDescription("Cisco Firepower sysdebug:MemoryOverall managed object table")
_CfprSysdebugMemoryOverallEntry_Object = MibTableRow
cfprSysdebugMemoryOverallEntry = _CfprSysdebugMemoryOverallEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1)
)
cfprSysdebugMemoryOverallEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugMemoryOverallInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallEntry.setDescription("Entry for the cfprSysdebugMemoryOverallTable table.")
_CfprSysdebugMemoryOverallInstanceId_Type = CfprManagedObjectId
_CfprSysdebugMemoryOverallInstanceId_Object = MibTableColumn
cfprSysdebugMemoryOverallInstanceId = _CfprSysdebugMemoryOverallInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1, 1),
    _CfprSysdebugMemoryOverallInstanceId_Type()
)
cfprSysdebugMemoryOverallInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugMemoryOverallDn_Type = CfprManagedObjectDn
_CfprSysdebugMemoryOverallDn_Object = MibTableColumn
cfprSysdebugMemoryOverallDn = _CfprSysdebugMemoryOverallDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1, 2),
    _CfprSysdebugMemoryOverallDn_Type()
)
cfprSysdebugMemoryOverallDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallDn.setDescription("Cisco Firepower sysdebug:MemoryOverall:dn managed object property")
_CfprSysdebugMemoryOverallRn_Type = SnmpAdminString
_CfprSysdebugMemoryOverallRn_Object = MibTableColumn
cfprSysdebugMemoryOverallRn = _CfprSysdebugMemoryOverallRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1, 3),
    _CfprSysdebugMemoryOverallRn_Type()
)
cfprSysdebugMemoryOverallRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallRn.setDescription("Cisco Firepower sysdebug:MemoryOverall:rn managed object property")
_CfprSysdebugMemoryOverallHighRamMemDuration_Type = Gauge32
_CfprSysdebugMemoryOverallHighRamMemDuration_Object = MibTableColumn
cfprSysdebugMemoryOverallHighRamMemDuration = _CfprSysdebugMemoryOverallHighRamMemDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1, 4),
    _CfprSysdebugMemoryOverallHighRamMemDuration_Type()
)
cfprSysdebugMemoryOverallHighRamMemDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallHighRamMemDuration.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallHighRamMemDuration.setDescription("Cisco Firepower sysdebug:MemoryOverall:highRamMemDuration managed object property")
_CfprSysdebugMemoryOverallIsRamMemHigh_Type = TruthValue
_CfprSysdebugMemoryOverallIsRamMemHigh_Object = MibTableColumn
cfprSysdebugMemoryOverallIsRamMemHigh = _CfprSysdebugMemoryOverallIsRamMemHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1, 5),
    _CfprSysdebugMemoryOverallIsRamMemHigh_Type()
)
cfprSysdebugMemoryOverallIsRamMemHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallIsRamMemHigh.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallIsRamMemHigh.setDescription("Cisco Firepower sysdebug:MemoryOverall:isRamMemHigh managed object property")
_CfprSysdebugMemoryOverallRamMemPct_Type = Gauge32
_CfprSysdebugMemoryOverallRamMemPct_Object = MibTableColumn
cfprSysdebugMemoryOverallRamMemPct = _CfprSysdebugMemoryOverallRamMemPct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1, 6),
    _CfprSysdebugMemoryOverallRamMemPct_Type()
)
cfprSysdebugMemoryOverallRamMemPct.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallRamMemPct.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallRamMemPct.setDescription("Cisco Firepower sysdebug:MemoryOverall:ramMemPct managed object property")
_CfprSysdebugMemoryOverallRamMemoryTotal_Type = Gauge32
_CfprSysdebugMemoryOverallRamMemoryTotal_Object = MibTableColumn
cfprSysdebugMemoryOverallRamMemoryTotal = _CfprSysdebugMemoryOverallRamMemoryTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1, 7),
    _CfprSysdebugMemoryOverallRamMemoryTotal_Type()
)
cfprSysdebugMemoryOverallRamMemoryTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallRamMemoryTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallRamMemoryTotal.setDescription("Cisco Firepower sysdebug:MemoryOverall:ramMemoryTotal managed object property")
_CfprSysdebugMemoryOverallRamMemoryUsed_Type = Gauge32
_CfprSysdebugMemoryOverallRamMemoryUsed_Object = MibTableColumn
cfprSysdebugMemoryOverallRamMemoryUsed = _CfprSysdebugMemoryOverallRamMemoryUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1, 8),
    _CfprSysdebugMemoryOverallRamMemoryUsed_Type()
)
cfprSysdebugMemoryOverallRamMemoryUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallRamMemoryUsed.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallRamMemoryUsed.setDescription("Cisco Firepower sysdebug:MemoryOverall:ramMemoryUsed managed object property")
_CfprSysdebugMemoryOverallSystem_Type = SnmpAdminString
_CfprSysdebugMemoryOverallSystem_Object = MibTableColumn
cfprSysdebugMemoryOverallSystem = _CfprSysdebugMemoryOverallSystem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 50, 1, 9),
    _CfprSysdebugMemoryOverallSystem_Type()
)
cfprSysdebugMemoryOverallSystem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallSystem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryOverallSystem.setDescription("Cisco Firepower sysdebug:MemoryOverall:system managed object property")
_CfprSysdebugMemoryProcessTable_Object = MibTable
cfprSysdebugMemoryProcessTable = _CfprSysdebugMemoryProcessTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51)
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessTable.setDescription("Cisco Firepower sysdebug:MemoryProcess managed object table")
_CfprSysdebugMemoryProcessEntry_Object = MibTableRow
cfprSysdebugMemoryProcessEntry = _CfprSysdebugMemoryProcessEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1)
)
cfprSysdebugMemoryProcessEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SYSDEBUG-MIB", "cfprSysdebugMemoryProcessInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessEntry.setDescription("Entry for the cfprSysdebugMemoryProcessTable table.")
_CfprSysdebugMemoryProcessInstanceId_Type = CfprManagedObjectId
_CfprSysdebugMemoryProcessInstanceId_Object = MibTableColumn
cfprSysdebugMemoryProcessInstanceId = _CfprSysdebugMemoryProcessInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 1),
    _CfprSysdebugMemoryProcessInstanceId_Type()
)
cfprSysdebugMemoryProcessInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSysdebugMemoryProcessDn_Type = CfprManagedObjectDn
_CfprSysdebugMemoryProcessDn_Object = MibTableColumn
cfprSysdebugMemoryProcessDn = _CfprSysdebugMemoryProcessDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 2),
    _CfprSysdebugMemoryProcessDn_Type()
)
cfprSysdebugMemoryProcessDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessDn.setDescription("Cisco Firepower sysdebug:MemoryProcess:dn managed object property")
_CfprSysdebugMemoryProcessRn_Type = SnmpAdminString
_CfprSysdebugMemoryProcessRn_Object = MibTableColumn
cfprSysdebugMemoryProcessRn = _CfprSysdebugMemoryProcessRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 3),
    _CfprSysdebugMemoryProcessRn_Type()
)
cfprSysdebugMemoryProcessRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessRn.setDescription("Cisco Firepower sysdebug:MemoryProcess:rn managed object property")
_CfprSysdebugMemoryProcessGenTime_Type = DateAndTime
_CfprSysdebugMemoryProcessGenTime_Object = MibTableColumn
cfprSysdebugMemoryProcessGenTime = _CfprSysdebugMemoryProcessGenTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 4),
    _CfprSysdebugMemoryProcessGenTime_Type()
)
cfprSysdebugMemoryProcessGenTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessGenTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessGenTime.setDescription("Cisco Firepower sysdebug:MemoryProcess:genTime managed object property")
_CfprSysdebugMemoryProcessHeapMemLimit_Type = Gauge32
_CfprSysdebugMemoryProcessHeapMemLimit_Object = MibTableColumn
cfprSysdebugMemoryProcessHeapMemLimit = _CfprSysdebugMemoryProcessHeapMemLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 5),
    _CfprSysdebugMemoryProcessHeapMemLimit_Type()
)
cfprSysdebugMemoryProcessHeapMemLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHeapMemLimit.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHeapMemLimit.setDescription("Cisco Firepower sysdebug:MemoryProcess:heapMemLimit managed object property")
_CfprSysdebugMemoryProcessHeapMemPct_Type = Gauge32
_CfprSysdebugMemoryProcessHeapMemPct_Object = MibTableColumn
cfprSysdebugMemoryProcessHeapMemPct = _CfprSysdebugMemoryProcessHeapMemPct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 6),
    _CfprSysdebugMemoryProcessHeapMemPct_Type()
)
cfprSysdebugMemoryProcessHeapMemPct.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHeapMemPct.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHeapMemPct.setDescription("Cisco Firepower sysdebug:MemoryProcess:heapMemPct managed object property")
_CfprSysdebugMemoryProcessHeapMemUsed_Type = Gauge32
_CfprSysdebugMemoryProcessHeapMemUsed_Object = MibTableColumn
cfprSysdebugMemoryProcessHeapMemUsed = _CfprSysdebugMemoryProcessHeapMemUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 7),
    _CfprSysdebugMemoryProcessHeapMemUsed_Type()
)
cfprSysdebugMemoryProcessHeapMemUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHeapMemUsed.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHeapMemUsed.setDescription("Cisco Firepower sysdebug:MemoryProcess:heapMemUsed managed object property")
_CfprSysdebugMemoryProcessHighHeapMemDuration_Type = Gauge32
_CfprSysdebugMemoryProcessHighHeapMemDuration_Object = MibTableColumn
cfprSysdebugMemoryProcessHighHeapMemDuration = _CfprSysdebugMemoryProcessHighHeapMemDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 8),
    _CfprSysdebugMemoryProcessHighHeapMemDuration_Type()
)
cfprSysdebugMemoryProcessHighHeapMemDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHighHeapMemDuration.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHighHeapMemDuration.setDescription("Cisco Firepower sysdebug:MemoryProcess:highHeapMemDuration managed object property")
_CfprSysdebugMemoryProcessHighStackMemDuration_Type = Gauge32
_CfprSysdebugMemoryProcessHighStackMemDuration_Object = MibTableColumn
cfprSysdebugMemoryProcessHighStackMemDuration = _CfprSysdebugMemoryProcessHighStackMemDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 9),
    _CfprSysdebugMemoryProcessHighStackMemDuration_Type()
)
cfprSysdebugMemoryProcessHighStackMemDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHighStackMemDuration.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessHighStackMemDuration.setDescription("Cisco Firepower sysdebug:MemoryProcess:highStackMemDuration managed object property")
_CfprSysdebugMemoryProcessIsHeapMemHigh_Type = TruthValue
_CfprSysdebugMemoryProcessIsHeapMemHigh_Object = MibTableColumn
cfprSysdebugMemoryProcessIsHeapMemHigh = _CfprSysdebugMemoryProcessIsHeapMemHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 10),
    _CfprSysdebugMemoryProcessIsHeapMemHigh_Type()
)
cfprSysdebugMemoryProcessIsHeapMemHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessIsHeapMemHigh.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessIsHeapMemHigh.setDescription("Cisco Firepower sysdebug:MemoryProcess:isHeapMemHigh managed object property")
_CfprSysdebugMemoryProcessIsStackMemHigh_Type = TruthValue
_CfprSysdebugMemoryProcessIsStackMemHigh_Object = MibTableColumn
cfprSysdebugMemoryProcessIsStackMemHigh = _CfprSysdebugMemoryProcessIsStackMemHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 11),
    _CfprSysdebugMemoryProcessIsStackMemHigh_Type()
)
cfprSysdebugMemoryProcessIsStackMemHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessIsStackMemHigh.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessIsStackMemHigh.setDescription("Cisco Firepower sysdebug:MemoryProcess:isStackMemHigh managed object property")
_CfprSysdebugMemoryProcessPid_Type = Gauge32
_CfprSysdebugMemoryProcessPid_Object = MibTableColumn
cfprSysdebugMemoryProcessPid = _CfprSysdebugMemoryProcessPid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 12),
    _CfprSysdebugMemoryProcessPid_Type()
)
cfprSysdebugMemoryProcessPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessPid.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessPid.setDescription("Cisco Firepower sysdebug:MemoryProcess:pid managed object property")
_CfprSysdebugMemoryProcessProcess_Type = SnmpAdminString
_CfprSysdebugMemoryProcessProcess_Object = MibTableColumn
cfprSysdebugMemoryProcessProcess = _CfprSysdebugMemoryProcessProcess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 13),
    _CfprSysdebugMemoryProcessProcess_Type()
)
cfprSysdebugMemoryProcessProcess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessProcess.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessProcess.setDescription("Cisco Firepower sysdebug:MemoryProcess:process managed object property")
_CfprSysdebugMemoryProcessStackMemLimit_Type = Gauge32
_CfprSysdebugMemoryProcessStackMemLimit_Object = MibTableColumn
cfprSysdebugMemoryProcessStackMemLimit = _CfprSysdebugMemoryProcessStackMemLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 14),
    _CfprSysdebugMemoryProcessStackMemLimit_Type()
)
cfprSysdebugMemoryProcessStackMemLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessStackMemLimit.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessStackMemLimit.setDescription("Cisco Firepower sysdebug:MemoryProcess:stackMemLimit managed object property")
_CfprSysdebugMemoryProcessStackMemPct_Type = Gauge32
_CfprSysdebugMemoryProcessStackMemPct_Object = MibTableColumn
cfprSysdebugMemoryProcessStackMemPct = _CfprSysdebugMemoryProcessStackMemPct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 15),
    _CfprSysdebugMemoryProcessStackMemPct_Type()
)
cfprSysdebugMemoryProcessStackMemPct.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessStackMemPct.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessStackMemPct.setDescription("Cisco Firepower sysdebug:MemoryProcess:stackMemPct managed object property")
_CfprSysdebugMemoryProcessStackMemUsed_Type = Gauge32
_CfprSysdebugMemoryProcessStackMemUsed_Object = MibTableColumn
cfprSysdebugMemoryProcessStackMemUsed = _CfprSysdebugMemoryProcessStackMemUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 76, 51, 1, 16),
    _CfprSysdebugMemoryProcessStackMemUsed_Type()
)
cfprSysdebugMemoryProcessStackMemUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessStackMemUsed.setStatus("current")
if mibBuilder.loadTexts:
    cfprSysdebugMemoryProcessStackMemUsed.setDescription("Cisco Firepower sysdebug:MemoryProcess:stackMemUsed managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-SYSDEBUG-MIB",
    **{"cfprSysdebugObjects": cfprSysdebugObjects,
       "cfprSysdebugAutoCoreFileExportTargetTable": cfprSysdebugAutoCoreFileExportTargetTable,
       "cfprSysdebugAutoCoreFileExportTargetEntry": cfprSysdebugAutoCoreFileExportTargetEntry,
       "cfprSysdebugAutoCoreFileExportTargetInstanceId": cfprSysdebugAutoCoreFileExportTargetInstanceId,
       "cfprSysdebugAutoCoreFileExportTargetDn": cfprSysdebugAutoCoreFileExportTargetDn,
       "cfprSysdebugAutoCoreFileExportTargetRn": cfprSysdebugAutoCoreFileExportTargetRn,
       "cfprSysdebugAutoCoreFileExportTargetAdminState": cfprSysdebugAutoCoreFileExportTargetAdminState,
       "cfprSysdebugAutoCoreFileExportTargetDescr": cfprSysdebugAutoCoreFileExportTargetDescr,
       "cfprSysdebugAutoCoreFileExportTargetExportFailureReason": cfprSysdebugAutoCoreFileExportTargetExportFailureReason,
       "cfprSysdebugAutoCoreFileExportTargetExportStatus": cfprSysdebugAutoCoreFileExportTargetExportStatus,
       "cfprSysdebugAutoCoreFileExportTargetFsmDescr": cfprSysdebugAutoCoreFileExportTargetFsmDescr,
       "cfprSysdebugAutoCoreFileExportTargetFsmPrev": cfprSysdebugAutoCoreFileExportTargetFsmPrev,
       "cfprSysdebugAutoCoreFileExportTargetFsmProgr": cfprSysdebugAutoCoreFileExportTargetFsmProgr,
       "cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode": cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrCode,
       "cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr": cfprSysdebugAutoCoreFileExportTargetFsmRmtInvErrDescr,
       "cfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt": cfprSysdebugAutoCoreFileExportTargetFsmRmtInvRslt,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageDescr": cfprSysdebugAutoCoreFileExportTargetFsmStageDescr,
       "cfprSysdebugAutoCoreFileExportTargetFsmStamp": cfprSysdebugAutoCoreFileExportTargetFsmStamp,
       "cfprSysdebugAutoCoreFileExportTargetFsmStatus": cfprSysdebugAutoCoreFileExportTargetFsmStatus,
       "cfprSysdebugAutoCoreFileExportTargetFsmTry": cfprSysdebugAutoCoreFileExportTargetFsmTry,
       "cfprSysdebugAutoCoreFileExportTargetHostname": cfprSysdebugAutoCoreFileExportTargetHostname,
       "cfprSysdebugAutoCoreFileExportTargetIntId": cfprSysdebugAutoCoreFileExportTargetIntId,
       "cfprSysdebugAutoCoreFileExportTargetName": cfprSysdebugAutoCoreFileExportTargetName,
       "cfprSysdebugAutoCoreFileExportTargetPath": cfprSysdebugAutoCoreFileExportTargetPath,
       "cfprSysdebugAutoCoreFileExportTargetPolicyLevel": cfprSysdebugAutoCoreFileExportTargetPolicyLevel,
       "cfprSysdebugAutoCoreFileExportTargetPolicyOwner": cfprSysdebugAutoCoreFileExportTargetPolicyOwner,
       "cfprSysdebugAutoCoreFileExportTargetPort": cfprSysdebugAutoCoreFileExportTargetPort,
       "cfprSysdebugAutoCoreFileExportTargetPostAction": cfprSysdebugAutoCoreFileExportTargetPostAction,
       "cfprSysdebugAutoCoreFileExportTargetProto": cfprSysdebugAutoCoreFileExportTargetProto,
       "cfprSysdebugAutoCoreFileExportTargetFsmTable": cfprSysdebugAutoCoreFileExportTargetFsmTable,
       "cfprSysdebugAutoCoreFileExportTargetFsmEntry": cfprSysdebugAutoCoreFileExportTargetFsmEntry,
       "cfprSysdebugAutoCoreFileExportTargetFsmInstanceId": cfprSysdebugAutoCoreFileExportTargetFsmInstanceId,
       "cfprSysdebugAutoCoreFileExportTargetFsmDn": cfprSysdebugAutoCoreFileExportTargetFsmDn,
       "cfprSysdebugAutoCoreFileExportTargetFsmRn": cfprSysdebugAutoCoreFileExportTargetFsmRn,
       "cfprSysdebugAutoCoreFileExportTargetFsmCompletionTime": cfprSysdebugAutoCoreFileExportTargetFsmCompletionTime,
       "cfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm": cfprSysdebugAutoCoreFileExportTargetFsmCurrentFsm,
       "cfprSysdebugAutoCoreFileExportTargetFsmDescrData": cfprSysdebugAutoCoreFileExportTargetFsmDescrData,
       "cfprSysdebugAutoCoreFileExportTargetFsmFsmStatus": cfprSysdebugAutoCoreFileExportTargetFsmFsmStatus,
       "cfprSysdebugAutoCoreFileExportTargetFsmProgress": cfprSysdebugAutoCoreFileExportTargetFsmProgress,
       "cfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode": cfprSysdebugAutoCoreFileExportTargetFsmRmtErrCode,
       "cfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr": cfprSysdebugAutoCoreFileExportTargetFsmRmtErrDescr,
       "cfprSysdebugAutoCoreFileExportTargetFsmRmtRslt": cfprSysdebugAutoCoreFileExportTargetFsmRmtRslt,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageTable": cfprSysdebugAutoCoreFileExportTargetFsmStageTable,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageEntry": cfprSysdebugAutoCoreFileExportTargetFsmStageEntry,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId": cfprSysdebugAutoCoreFileExportTargetFsmStageInstanceId,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageDn": cfprSysdebugAutoCoreFileExportTargetFsmStageDn,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageRn": cfprSysdebugAutoCoreFileExportTargetFsmStageRn,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageDescrData": cfprSysdebugAutoCoreFileExportTargetFsmStageDescrData,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime": cfprSysdebugAutoCoreFileExportTargetFsmStageLastUpdateTime,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageName": cfprSysdebugAutoCoreFileExportTargetFsmStageName,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageOrder": cfprSysdebugAutoCoreFileExportTargetFsmStageOrder,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageRetry": cfprSysdebugAutoCoreFileExportTargetFsmStageRetry,
       "cfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus": cfprSysdebugAutoCoreFileExportTargetFsmStageStageStatus,
       "cfprSysdebugAutoCoreFileExportTargetFsmTaskTable": cfprSysdebugAutoCoreFileExportTargetFsmTaskTable,
       "cfprSysdebugAutoCoreFileExportTargetFsmTaskEntry": cfprSysdebugAutoCoreFileExportTargetFsmTaskEntry,
       "cfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId": cfprSysdebugAutoCoreFileExportTargetFsmTaskInstanceId,
       "cfprSysdebugAutoCoreFileExportTargetFsmTaskDn": cfprSysdebugAutoCoreFileExportTargetFsmTaskDn,
       "cfprSysdebugAutoCoreFileExportTargetFsmTaskRn": cfprSysdebugAutoCoreFileExportTargetFsmTaskRn,
       "cfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion": cfprSysdebugAutoCoreFileExportTargetFsmTaskCompletion,
       "cfprSysdebugAutoCoreFileExportTargetFsmTaskFlags": cfprSysdebugAutoCoreFileExportTargetFsmTaskFlags,
       "cfprSysdebugAutoCoreFileExportTargetFsmTaskItem": cfprSysdebugAutoCoreFileExportTargetFsmTaskItem,
       "cfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId": cfprSysdebugAutoCoreFileExportTargetFsmTaskSeqId,
       "cfprSysdebugBackupBehaviorTable": cfprSysdebugBackupBehaviorTable,
       "cfprSysdebugBackupBehaviorEntry": cfprSysdebugBackupBehaviorEntry,
       "cfprSysdebugBackupBehaviorInstanceId": cfprSysdebugBackupBehaviorInstanceId,
       "cfprSysdebugBackupBehaviorDn": cfprSysdebugBackupBehaviorDn,
       "cfprSysdebugBackupBehaviorRn": cfprSysdebugBackupBehaviorRn,
       "cfprSysdebugBackupBehaviorAction": cfprSysdebugBackupBehaviorAction,
       "cfprSysdebugBackupBehaviorClearOnBackup": cfprSysdebugBackupBehaviorClearOnBackup,
       "cfprSysdebugBackupBehaviorFormat": cfprSysdebugBackupBehaviorFormat,
       "cfprSysdebugBackupBehaviorHostname": cfprSysdebugBackupBehaviorHostname,
       "cfprSysdebugBackupBehaviorInterval": cfprSysdebugBackupBehaviorInterval,
       "cfprSysdebugBackupBehaviorProto": cfprSysdebugBackupBehaviorProto,
       "cfprSysdebugBackupBehaviorPwd": cfprSysdebugBackupBehaviorPwd,
       "cfprSysdebugBackupBehaviorRemotePath": cfprSysdebugBackupBehaviorRemotePath,
       "cfprSysdebugBackupBehaviorUser": cfprSysdebugBackupBehaviorUser,
       "cfprSysdebugCoreTable": cfprSysdebugCoreTable,
       "cfprSysdebugCoreEntry": cfprSysdebugCoreEntry,
       "cfprSysdebugCoreInstanceId": cfprSysdebugCoreInstanceId,
       "cfprSysdebugCoreDn": cfprSysdebugCoreDn,
       "cfprSysdebugCoreRn": cfprSysdebugCoreRn,
       "cfprSysdebugCoreAdminState": cfprSysdebugCoreAdminState,
       "cfprSysdebugCoreDescr": cfprSysdebugCoreDescr,
       "cfprSysdebugCoreFsmDescr": cfprSysdebugCoreFsmDescr,
       "cfprSysdebugCoreFsmPrev": cfprSysdebugCoreFsmPrev,
       "cfprSysdebugCoreFsmProgr": cfprSysdebugCoreFsmProgr,
       "cfprSysdebugCoreFsmRmtInvErrCode": cfprSysdebugCoreFsmRmtInvErrCode,
       "cfprSysdebugCoreFsmRmtInvErrDescr": cfprSysdebugCoreFsmRmtInvErrDescr,
       "cfprSysdebugCoreFsmRmtInvRslt": cfprSysdebugCoreFsmRmtInvRslt,
       "cfprSysdebugCoreFsmStageDescr": cfprSysdebugCoreFsmStageDescr,
       "cfprSysdebugCoreFsmStamp": cfprSysdebugCoreFsmStamp,
       "cfprSysdebugCoreFsmStatus": cfprSysdebugCoreFsmStatus,
       "cfprSysdebugCoreFsmTry": cfprSysdebugCoreFsmTry,
       "cfprSysdebugCoreName": cfprSysdebugCoreName,
       "cfprSysdebugCoreOperState": cfprSysdebugCoreOperState,
       "cfprSysdebugCoreSize": cfprSysdebugCoreSize,
       "cfprSysdebugCoreSwitchId": cfprSysdebugCoreSwitchId,
       "cfprSysdebugCoreTs": cfprSysdebugCoreTs,
       "cfprSysdebugCoreUri": cfprSysdebugCoreUri,
       "cfprSysdebugCoreFileRepositoryTable": cfprSysdebugCoreFileRepositoryTable,
       "cfprSysdebugCoreFileRepositoryEntry": cfprSysdebugCoreFileRepositoryEntry,
       "cfprSysdebugCoreFileRepositoryInstanceId": cfprSysdebugCoreFileRepositoryInstanceId,
       "cfprSysdebugCoreFileRepositoryDn": cfprSysdebugCoreFileRepositoryDn,
       "cfprSysdebugCoreFileRepositoryRn": cfprSysdebugCoreFileRepositoryRn,
       "cfprSysdebugCoreFsmTable": cfprSysdebugCoreFsmTable,
       "cfprSysdebugCoreFsmEntry": cfprSysdebugCoreFsmEntry,
       "cfprSysdebugCoreFsmInstanceId": cfprSysdebugCoreFsmInstanceId,
       "cfprSysdebugCoreFsmDn": cfprSysdebugCoreFsmDn,
       "cfprSysdebugCoreFsmRn": cfprSysdebugCoreFsmRn,
       "cfprSysdebugCoreFsmCompletionTime": cfprSysdebugCoreFsmCompletionTime,
       "cfprSysdebugCoreFsmCurrentFsm": cfprSysdebugCoreFsmCurrentFsm,
       "cfprSysdebugCoreFsmDescrData": cfprSysdebugCoreFsmDescrData,
       "cfprSysdebugCoreFsmFsmStatus": cfprSysdebugCoreFsmFsmStatus,
       "cfprSysdebugCoreFsmProgress": cfprSysdebugCoreFsmProgress,
       "cfprSysdebugCoreFsmRmtErrCode": cfprSysdebugCoreFsmRmtErrCode,
       "cfprSysdebugCoreFsmRmtErrDescr": cfprSysdebugCoreFsmRmtErrDescr,
       "cfprSysdebugCoreFsmRmtRslt": cfprSysdebugCoreFsmRmtRslt,
       "cfprSysdebugCoreFsmStageTable": cfprSysdebugCoreFsmStageTable,
       "cfprSysdebugCoreFsmStageEntry": cfprSysdebugCoreFsmStageEntry,
       "cfprSysdebugCoreFsmStageInstanceId": cfprSysdebugCoreFsmStageInstanceId,
       "cfprSysdebugCoreFsmStageDn": cfprSysdebugCoreFsmStageDn,
       "cfprSysdebugCoreFsmStageRn": cfprSysdebugCoreFsmStageRn,
       "cfprSysdebugCoreFsmStageDescrData": cfprSysdebugCoreFsmStageDescrData,
       "cfprSysdebugCoreFsmStageLastUpdateTime": cfprSysdebugCoreFsmStageLastUpdateTime,
       "cfprSysdebugCoreFsmStageName": cfprSysdebugCoreFsmStageName,
       "cfprSysdebugCoreFsmStageOrder": cfprSysdebugCoreFsmStageOrder,
       "cfprSysdebugCoreFsmStageRetry": cfprSysdebugCoreFsmStageRetry,
       "cfprSysdebugCoreFsmStageStageStatus": cfprSysdebugCoreFsmStageStageStatus,
       "cfprSysdebugCoreFsmTaskTable": cfprSysdebugCoreFsmTaskTable,
       "cfprSysdebugCoreFsmTaskEntry": cfprSysdebugCoreFsmTaskEntry,
       "cfprSysdebugCoreFsmTaskInstanceId": cfprSysdebugCoreFsmTaskInstanceId,
       "cfprSysdebugCoreFsmTaskDn": cfprSysdebugCoreFsmTaskDn,
       "cfprSysdebugCoreFsmTaskRn": cfprSysdebugCoreFsmTaskRn,
       "cfprSysdebugCoreFsmTaskCompletion": cfprSysdebugCoreFsmTaskCompletion,
       "cfprSysdebugCoreFsmTaskFlags": cfprSysdebugCoreFsmTaskFlags,
       "cfprSysdebugCoreFsmTaskItem": cfprSysdebugCoreFsmTaskItem,
       "cfprSysdebugCoreFsmTaskSeqId": cfprSysdebugCoreFsmTaskSeqId,
       "cfprSysdebugEpTable": cfprSysdebugEpTable,
       "cfprSysdebugEpEntry": cfprSysdebugEpEntry,
       "cfprSysdebugEpInstanceId": cfprSysdebugEpInstanceId,
       "cfprSysdebugEpDn": cfprSysdebugEpDn,
       "cfprSysdebugEpRn": cfprSysdebugEpRn,
       "cfprSysdebugLogControlDestinationFileTable": cfprSysdebugLogControlDestinationFileTable,
       "cfprSysdebugLogControlDestinationFileEntry": cfprSysdebugLogControlDestinationFileEntry,
       "cfprSysdebugLogControlDestinationFileInstanceId": cfprSysdebugLogControlDestinationFileInstanceId,
       "cfprSysdebugLogControlDestinationFileDn": cfprSysdebugLogControlDestinationFileDn,
       "cfprSysdebugLogControlDestinationFileRn": cfprSysdebugLogControlDestinationFileRn,
       "cfprSysdebugLogControlDestinationFileBackupCount": cfprSysdebugLogControlDestinationFileBackupCount,
       "cfprSysdebugLogControlDestinationFileDefaultLevel": cfprSysdebugLogControlDestinationFileDefaultLevel,
       "cfprSysdebugLogControlDestinationFileDefaultSize": cfprSysdebugLogControlDestinationFileDefaultSize,
       "cfprSysdebugLogControlDestinationFileLevel": cfprSysdebugLogControlDestinationFileLevel,
       "cfprSysdebugLogControlDestinationFileSize": cfprSysdebugLogControlDestinationFileSize,
       "cfprSysdebugLogControlDestinationSyslogTable": cfprSysdebugLogControlDestinationSyslogTable,
       "cfprSysdebugLogControlDestinationSyslogEntry": cfprSysdebugLogControlDestinationSyslogEntry,
       "cfprSysdebugLogControlDestinationSyslogInstanceId": cfprSysdebugLogControlDestinationSyslogInstanceId,
       "cfprSysdebugLogControlDestinationSyslogDn": cfprSysdebugLogControlDestinationSyslogDn,
       "cfprSysdebugLogControlDestinationSyslogRn": cfprSysdebugLogControlDestinationSyslogRn,
       "cfprSysdebugLogControlDestinationSyslogDefaultLevel": cfprSysdebugLogControlDestinationSyslogDefaultLevel,
       "cfprSysdebugLogControlDestinationSyslogLevel": cfprSysdebugLogControlDestinationSyslogLevel,
       "cfprSysdebugLogControlDomainTable": cfprSysdebugLogControlDomainTable,
       "cfprSysdebugLogControlDomainEntry": cfprSysdebugLogControlDomainEntry,
       "cfprSysdebugLogControlDomainInstanceId": cfprSysdebugLogControlDomainInstanceId,
       "cfprSysdebugLogControlDomainDn": cfprSysdebugLogControlDomainDn,
       "cfprSysdebugLogControlDomainRn": cfprSysdebugLogControlDomainRn,
       "cfprSysdebugLogControlDomainLevel": cfprSysdebugLogControlDomainLevel,
       "cfprSysdebugLogControlDomainLevelFlag": cfprSysdebugLogControlDomainLevelFlag,
       "cfprSysdebugLogControlDomainName": cfprSysdebugLogControlDomainName,
       "cfprSysdebugLogControlDomainPersist": cfprSysdebugLogControlDomainPersist,
       "cfprSysdebugLogControlDomainReset": cfprSysdebugLogControlDomainReset,
       "cfprSysdebugLogControlEpTable": cfprSysdebugLogControlEpTable,
       "cfprSysdebugLogControlEpEntry": cfprSysdebugLogControlEpEntry,
       "cfprSysdebugLogControlEpInstanceId": cfprSysdebugLogControlEpInstanceId,
       "cfprSysdebugLogControlEpDn": cfprSysdebugLogControlEpDn,
       "cfprSysdebugLogControlEpRn": cfprSysdebugLogControlEpRn,
       "cfprSysdebugLogControlEpFsmDescr": cfprSysdebugLogControlEpFsmDescr,
       "cfprSysdebugLogControlEpFsmPrev": cfprSysdebugLogControlEpFsmPrev,
       "cfprSysdebugLogControlEpFsmProgr": cfprSysdebugLogControlEpFsmProgr,
       "cfprSysdebugLogControlEpFsmRmtInvErrCode": cfprSysdebugLogControlEpFsmRmtInvErrCode,
       "cfprSysdebugLogControlEpFsmRmtInvErrDescr": cfprSysdebugLogControlEpFsmRmtInvErrDescr,
       "cfprSysdebugLogControlEpFsmRmtInvRslt": cfprSysdebugLogControlEpFsmRmtInvRslt,
       "cfprSysdebugLogControlEpFsmStageDescr": cfprSysdebugLogControlEpFsmStageDescr,
       "cfprSysdebugLogControlEpFsmStamp": cfprSysdebugLogControlEpFsmStamp,
       "cfprSysdebugLogControlEpFsmStatus": cfprSysdebugLogControlEpFsmStatus,
       "cfprSysdebugLogControlEpFsmTry": cfprSysdebugLogControlEpFsmTry,
       "cfprSysdebugLogControlEpLevel": cfprSysdebugLogControlEpLevel,
       "cfprSysdebugLogControlEpLevelFlag": cfprSysdebugLogControlEpLevelFlag,
       "cfprSysdebugLogControlEpPersist": cfprSysdebugLogControlEpPersist,
       "cfprSysdebugLogControlEpReset": cfprSysdebugLogControlEpReset,
       "cfprSysdebugLogControlEpFsmTable": cfprSysdebugLogControlEpFsmTable,
       "cfprSysdebugLogControlEpFsmEntry": cfprSysdebugLogControlEpFsmEntry,
       "cfprSysdebugLogControlEpFsmInstanceId": cfprSysdebugLogControlEpFsmInstanceId,
       "cfprSysdebugLogControlEpFsmDn": cfprSysdebugLogControlEpFsmDn,
       "cfprSysdebugLogControlEpFsmRn": cfprSysdebugLogControlEpFsmRn,
       "cfprSysdebugLogControlEpFsmCompletionTime": cfprSysdebugLogControlEpFsmCompletionTime,
       "cfprSysdebugLogControlEpFsmCurrentFsm": cfprSysdebugLogControlEpFsmCurrentFsm,
       "cfprSysdebugLogControlEpFsmDescrData": cfprSysdebugLogControlEpFsmDescrData,
       "cfprSysdebugLogControlEpFsmFsmStatus": cfprSysdebugLogControlEpFsmFsmStatus,
       "cfprSysdebugLogControlEpFsmProgress": cfprSysdebugLogControlEpFsmProgress,
       "cfprSysdebugLogControlEpFsmRmtErrCode": cfprSysdebugLogControlEpFsmRmtErrCode,
       "cfprSysdebugLogControlEpFsmRmtErrDescr": cfprSysdebugLogControlEpFsmRmtErrDescr,
       "cfprSysdebugLogControlEpFsmRmtRslt": cfprSysdebugLogControlEpFsmRmtRslt,
       "cfprSysdebugLogControlEpFsmStageTable": cfprSysdebugLogControlEpFsmStageTable,
       "cfprSysdebugLogControlEpFsmStageEntry": cfprSysdebugLogControlEpFsmStageEntry,
       "cfprSysdebugLogControlEpFsmStageInstanceId": cfprSysdebugLogControlEpFsmStageInstanceId,
       "cfprSysdebugLogControlEpFsmStageDn": cfprSysdebugLogControlEpFsmStageDn,
       "cfprSysdebugLogControlEpFsmStageRn": cfprSysdebugLogControlEpFsmStageRn,
       "cfprSysdebugLogControlEpFsmStageDescrData": cfprSysdebugLogControlEpFsmStageDescrData,
       "cfprSysdebugLogControlEpFsmStageLastUpdateTime": cfprSysdebugLogControlEpFsmStageLastUpdateTime,
       "cfprSysdebugLogControlEpFsmStageName": cfprSysdebugLogControlEpFsmStageName,
       "cfprSysdebugLogControlEpFsmStageOrder": cfprSysdebugLogControlEpFsmStageOrder,
       "cfprSysdebugLogControlEpFsmStageRetry": cfprSysdebugLogControlEpFsmStageRetry,
       "cfprSysdebugLogControlEpFsmStageStageStatus": cfprSysdebugLogControlEpFsmStageStageStatus,
       "cfprSysdebugLogControlEpFsmTaskTable": cfprSysdebugLogControlEpFsmTaskTable,
       "cfprSysdebugLogControlEpFsmTaskEntry": cfprSysdebugLogControlEpFsmTaskEntry,
       "cfprSysdebugLogControlEpFsmTaskInstanceId": cfprSysdebugLogControlEpFsmTaskInstanceId,
       "cfprSysdebugLogControlEpFsmTaskDn": cfprSysdebugLogControlEpFsmTaskDn,
       "cfprSysdebugLogControlEpFsmTaskRn": cfprSysdebugLogControlEpFsmTaskRn,
       "cfprSysdebugLogControlEpFsmTaskCompletion": cfprSysdebugLogControlEpFsmTaskCompletion,
       "cfprSysdebugLogControlEpFsmTaskFlags": cfprSysdebugLogControlEpFsmTaskFlags,
       "cfprSysdebugLogControlEpFsmTaskItem": cfprSysdebugLogControlEpFsmTaskItem,
       "cfprSysdebugLogControlEpFsmTaskSeqId": cfprSysdebugLogControlEpFsmTaskSeqId,
       "cfprSysdebugLogControlModuleTable": cfprSysdebugLogControlModuleTable,
       "cfprSysdebugLogControlModuleEntry": cfprSysdebugLogControlModuleEntry,
       "cfprSysdebugLogControlModuleInstanceId": cfprSysdebugLogControlModuleInstanceId,
       "cfprSysdebugLogControlModuleDn": cfprSysdebugLogControlModuleDn,
       "cfprSysdebugLogControlModuleRn": cfprSysdebugLogControlModuleRn,
       "cfprSysdebugLogControlModuleDefaultLevel": cfprSysdebugLogControlModuleDefaultLevel,
       "cfprSysdebugLogControlModuleLevel": cfprSysdebugLogControlModuleLevel,
       "cfprSysdebugLogControlModuleName": cfprSysdebugLogControlModuleName,
       "cfprSysdebugLogControlModuleReset": cfprSysdebugLogControlModuleReset,
       "cfprSysdebugLogExportPolicyTable": cfprSysdebugLogExportPolicyTable,
       "cfprSysdebugLogExportPolicyEntry": cfprSysdebugLogExportPolicyEntry,
       "cfprSysdebugLogExportPolicyInstanceId": cfprSysdebugLogExportPolicyInstanceId,
       "cfprSysdebugLogExportPolicyDn": cfprSysdebugLogExportPolicyDn,
       "cfprSysdebugLogExportPolicyRn": cfprSysdebugLogExportPolicyRn,
       "cfprSysdebugLogExportPolicyAdminState": cfprSysdebugLogExportPolicyAdminState,
       "cfprSysdebugLogExportPolicyDescr": cfprSysdebugLogExportPolicyDescr,
       "cfprSysdebugLogExportPolicyFsmDescr": cfprSysdebugLogExportPolicyFsmDescr,
       "cfprSysdebugLogExportPolicyFsmPrev": cfprSysdebugLogExportPolicyFsmPrev,
       "cfprSysdebugLogExportPolicyFsmProgr": cfprSysdebugLogExportPolicyFsmProgr,
       "cfprSysdebugLogExportPolicyFsmRmtInvErrCode": cfprSysdebugLogExportPolicyFsmRmtInvErrCode,
       "cfprSysdebugLogExportPolicyFsmRmtInvErrDescr": cfprSysdebugLogExportPolicyFsmRmtInvErrDescr,
       "cfprSysdebugLogExportPolicyFsmRmtInvRslt": cfprSysdebugLogExportPolicyFsmRmtInvRslt,
       "cfprSysdebugLogExportPolicyFsmStageDescr": cfprSysdebugLogExportPolicyFsmStageDescr,
       "cfprSysdebugLogExportPolicyFsmStamp": cfprSysdebugLogExportPolicyFsmStamp,
       "cfprSysdebugLogExportPolicyFsmStatus": cfprSysdebugLogExportPolicyFsmStatus,
       "cfprSysdebugLogExportPolicyFsmTry": cfprSysdebugLogExportPolicyFsmTry,
       "cfprSysdebugLogExportPolicyHostname": cfprSysdebugLogExportPolicyHostname,
       "cfprSysdebugLogExportPolicyIntId": cfprSysdebugLogExportPolicyIntId,
       "cfprSysdebugLogExportPolicyName": cfprSysdebugLogExportPolicyName,
       "cfprSysdebugLogExportPolicyPasswordlessSsh": cfprSysdebugLogExportPolicyPasswordlessSsh,
       "cfprSysdebugLogExportPolicyPath": cfprSysdebugLogExportPolicyPath,
       "cfprSysdebugLogExportPolicyPolicyLevel": cfprSysdebugLogExportPolicyPolicyLevel,
       "cfprSysdebugLogExportPolicyPolicyOwner": cfprSysdebugLogExportPolicyPolicyOwner,
       "cfprSysdebugLogExportPolicyPostAction": cfprSysdebugLogExportPolicyPostAction,
       "cfprSysdebugLogExportPolicyProto": cfprSysdebugLogExportPolicyProto,
       "cfprSysdebugLogExportPolicyPwd": cfprSysdebugLogExportPolicyPwd,
       "cfprSysdebugLogExportPolicyUser": cfprSysdebugLogExportPolicyUser,
       "cfprSysdebugLogExportPolicyFsmTable": cfprSysdebugLogExportPolicyFsmTable,
       "cfprSysdebugLogExportPolicyFsmEntry": cfprSysdebugLogExportPolicyFsmEntry,
       "cfprSysdebugLogExportPolicyFsmInstanceId": cfprSysdebugLogExportPolicyFsmInstanceId,
       "cfprSysdebugLogExportPolicyFsmDn": cfprSysdebugLogExportPolicyFsmDn,
       "cfprSysdebugLogExportPolicyFsmRn": cfprSysdebugLogExportPolicyFsmRn,
       "cfprSysdebugLogExportPolicyFsmCompletionTime": cfprSysdebugLogExportPolicyFsmCompletionTime,
       "cfprSysdebugLogExportPolicyFsmCurrentFsm": cfprSysdebugLogExportPolicyFsmCurrentFsm,
       "cfprSysdebugLogExportPolicyFsmDescrData": cfprSysdebugLogExportPolicyFsmDescrData,
       "cfprSysdebugLogExportPolicyFsmFsmStatus": cfprSysdebugLogExportPolicyFsmFsmStatus,
       "cfprSysdebugLogExportPolicyFsmProgress": cfprSysdebugLogExportPolicyFsmProgress,
       "cfprSysdebugLogExportPolicyFsmRmtErrCode": cfprSysdebugLogExportPolicyFsmRmtErrCode,
       "cfprSysdebugLogExportPolicyFsmRmtErrDescr": cfprSysdebugLogExportPolicyFsmRmtErrDescr,
       "cfprSysdebugLogExportPolicyFsmRmtRslt": cfprSysdebugLogExportPolicyFsmRmtRslt,
       "cfprSysdebugLogExportPolicyFsmStageTable": cfprSysdebugLogExportPolicyFsmStageTable,
       "cfprSysdebugLogExportPolicyFsmStageEntry": cfprSysdebugLogExportPolicyFsmStageEntry,
       "cfprSysdebugLogExportPolicyFsmStageInstanceId": cfprSysdebugLogExportPolicyFsmStageInstanceId,
       "cfprSysdebugLogExportPolicyFsmStageDn": cfprSysdebugLogExportPolicyFsmStageDn,
       "cfprSysdebugLogExportPolicyFsmStageRn": cfprSysdebugLogExportPolicyFsmStageRn,
       "cfprSysdebugLogExportPolicyFsmStageDescrData": cfprSysdebugLogExportPolicyFsmStageDescrData,
       "cfprSysdebugLogExportPolicyFsmStageLastUpdateTime": cfprSysdebugLogExportPolicyFsmStageLastUpdateTime,
       "cfprSysdebugLogExportPolicyFsmStageName": cfprSysdebugLogExportPolicyFsmStageName,
       "cfprSysdebugLogExportPolicyFsmStageOrder": cfprSysdebugLogExportPolicyFsmStageOrder,
       "cfprSysdebugLogExportPolicyFsmStageRetry": cfprSysdebugLogExportPolicyFsmStageRetry,
       "cfprSysdebugLogExportPolicyFsmStageStageStatus": cfprSysdebugLogExportPolicyFsmStageStageStatus,
       "cfprSysdebugLogExportPolicyFsmTaskTable": cfprSysdebugLogExportPolicyFsmTaskTable,
       "cfprSysdebugLogExportPolicyFsmTaskEntry": cfprSysdebugLogExportPolicyFsmTaskEntry,
       "cfprSysdebugLogExportPolicyFsmTaskInstanceId": cfprSysdebugLogExportPolicyFsmTaskInstanceId,
       "cfprSysdebugLogExportPolicyFsmTaskDn": cfprSysdebugLogExportPolicyFsmTaskDn,
       "cfprSysdebugLogExportPolicyFsmTaskRn": cfprSysdebugLogExportPolicyFsmTaskRn,
       "cfprSysdebugLogExportPolicyFsmTaskCompletion": cfprSysdebugLogExportPolicyFsmTaskCompletion,
       "cfprSysdebugLogExportPolicyFsmTaskFlags": cfprSysdebugLogExportPolicyFsmTaskFlags,
       "cfprSysdebugLogExportPolicyFsmTaskItem": cfprSysdebugLogExportPolicyFsmTaskItem,
       "cfprSysdebugLogExportPolicyFsmTaskSeqId": cfprSysdebugLogExportPolicyFsmTaskSeqId,
       "cfprSysdebugLogExportStatusTable": cfprSysdebugLogExportStatusTable,
       "cfprSysdebugLogExportStatusEntry": cfprSysdebugLogExportStatusEntry,
       "cfprSysdebugLogExportStatusInstanceId": cfprSysdebugLogExportStatusInstanceId,
       "cfprSysdebugLogExportStatusDn": cfprSysdebugLogExportStatusDn,
       "cfprSysdebugLogExportStatusRn": cfprSysdebugLogExportStatusRn,
       "cfprSysdebugLogExportStatusExportFailureReason": cfprSysdebugLogExportStatusExportFailureReason,
       "cfprSysdebugLogExportStatusExportStatus": cfprSysdebugLogExportStatusExportStatus,
       "cfprSysdebugLogExportStatusSwitchId": cfprSysdebugLogExportStatusSwitchId,
       "cfprSysdebugMEpLogTable": cfprSysdebugMEpLogTable,
       "cfprSysdebugMEpLogEntry": cfprSysdebugMEpLogEntry,
       "cfprSysdebugMEpLogInstanceId": cfprSysdebugMEpLogInstanceId,
       "cfprSysdebugMEpLogDn": cfprSysdebugMEpLogDn,
       "cfprSysdebugMEpLogRn": cfprSysdebugMEpLogRn,
       "cfprSysdebugMEpLogAdminState": cfprSysdebugMEpLogAdminState,
       "cfprSysdebugMEpLogCapacity": cfprSysdebugMEpLogCapacity,
       "cfprSysdebugMEpLogId": cfprSysdebugMEpLogId,
       "cfprSysdebugMEpLogLastUpdate": cfprSysdebugMEpLogLastUpdate,
       "cfprSysdebugMEpLogOperState": cfprSysdebugMEpLogOperState,
       "cfprSysdebugMEpLogType": cfprSysdebugMEpLogType,
       "cfprSysdebugMEpLogPolicyTable": cfprSysdebugMEpLogPolicyTable,
       "cfprSysdebugMEpLogPolicyEntry": cfprSysdebugMEpLogPolicyEntry,
       "cfprSysdebugMEpLogPolicyInstanceId": cfprSysdebugMEpLogPolicyInstanceId,
       "cfprSysdebugMEpLogPolicyDn": cfprSysdebugMEpLogPolicyDn,
       "cfprSysdebugMEpLogPolicyRn": cfprSysdebugMEpLogPolicyRn,
       "cfprSysdebugMEpLogPolicyDescr": cfprSysdebugMEpLogPolicyDescr,
       "cfprSysdebugMEpLogPolicyIntId": cfprSysdebugMEpLogPolicyIntId,
       "cfprSysdebugMEpLogPolicyName": cfprSysdebugMEpLogPolicyName,
       "cfprSysdebugMEpLogPolicyPolicyLevel": cfprSysdebugMEpLogPolicyPolicyLevel,
       "cfprSysdebugMEpLogPolicyPolicyOwner": cfprSysdebugMEpLogPolicyPolicyOwner,
       "cfprSysdebugMEpLogPolicyType": cfprSysdebugMEpLogPolicyType,
       "cfprSysdebugManualCoreFileExportTargetTable": cfprSysdebugManualCoreFileExportTargetTable,
       "cfprSysdebugManualCoreFileExportTargetEntry": cfprSysdebugManualCoreFileExportTargetEntry,
       "cfprSysdebugManualCoreFileExportTargetInstanceId": cfprSysdebugManualCoreFileExportTargetInstanceId,
       "cfprSysdebugManualCoreFileExportTargetDn": cfprSysdebugManualCoreFileExportTargetDn,
       "cfprSysdebugManualCoreFileExportTargetRn": cfprSysdebugManualCoreFileExportTargetRn,
       "cfprSysdebugManualCoreFileExportTargetAdminState": cfprSysdebugManualCoreFileExportTargetAdminState,
       "cfprSysdebugManualCoreFileExportTargetDescr": cfprSysdebugManualCoreFileExportTargetDescr,
       "cfprSysdebugManualCoreFileExportTargetExportFailureReason": cfprSysdebugManualCoreFileExportTargetExportFailureReason,
       "cfprSysdebugManualCoreFileExportTargetExportStatus": cfprSysdebugManualCoreFileExportTargetExportStatus,
       "cfprSysdebugManualCoreFileExportTargetFsmDescr": cfprSysdebugManualCoreFileExportTargetFsmDescr,
       "cfprSysdebugManualCoreFileExportTargetFsmPrev": cfprSysdebugManualCoreFileExportTargetFsmPrev,
       "cfprSysdebugManualCoreFileExportTargetFsmProgr": cfprSysdebugManualCoreFileExportTargetFsmProgr,
       "cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode": cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrCode,
       "cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr": cfprSysdebugManualCoreFileExportTargetFsmRmtInvErrDescr,
       "cfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt": cfprSysdebugManualCoreFileExportTargetFsmRmtInvRslt,
       "cfprSysdebugManualCoreFileExportTargetFsmStageDescr": cfprSysdebugManualCoreFileExportTargetFsmStageDescr,
       "cfprSysdebugManualCoreFileExportTargetFsmStamp": cfprSysdebugManualCoreFileExportTargetFsmStamp,
       "cfprSysdebugManualCoreFileExportTargetFsmStatus": cfprSysdebugManualCoreFileExportTargetFsmStatus,
       "cfprSysdebugManualCoreFileExportTargetFsmTry": cfprSysdebugManualCoreFileExportTargetFsmTry,
       "cfprSysdebugManualCoreFileExportTargetHostname": cfprSysdebugManualCoreFileExportTargetHostname,
       "cfprSysdebugManualCoreFileExportTargetIntId": cfprSysdebugManualCoreFileExportTargetIntId,
       "cfprSysdebugManualCoreFileExportTargetName": cfprSysdebugManualCoreFileExportTargetName,
       "cfprSysdebugManualCoreFileExportTargetPath": cfprSysdebugManualCoreFileExportTargetPath,
       "cfprSysdebugManualCoreFileExportTargetPolicyLevel": cfprSysdebugManualCoreFileExportTargetPolicyLevel,
       "cfprSysdebugManualCoreFileExportTargetPolicyOwner": cfprSysdebugManualCoreFileExportTargetPolicyOwner,
       "cfprSysdebugManualCoreFileExportTargetPort": cfprSysdebugManualCoreFileExportTargetPort,
       "cfprSysdebugManualCoreFileExportTargetPostAction": cfprSysdebugManualCoreFileExportTargetPostAction,
       "cfprSysdebugManualCoreFileExportTargetProto": cfprSysdebugManualCoreFileExportTargetProto,
       "cfprSysdebugManualCoreFileExportTargetFsmTable": cfprSysdebugManualCoreFileExportTargetFsmTable,
       "cfprSysdebugManualCoreFileExportTargetFsmEntry": cfprSysdebugManualCoreFileExportTargetFsmEntry,
       "cfprSysdebugManualCoreFileExportTargetFsmInstanceId": cfprSysdebugManualCoreFileExportTargetFsmInstanceId,
       "cfprSysdebugManualCoreFileExportTargetFsmDn": cfprSysdebugManualCoreFileExportTargetFsmDn,
       "cfprSysdebugManualCoreFileExportTargetFsmRn": cfprSysdebugManualCoreFileExportTargetFsmRn,
       "cfprSysdebugManualCoreFileExportTargetFsmCompletionTime": cfprSysdebugManualCoreFileExportTargetFsmCompletionTime,
       "cfprSysdebugManualCoreFileExportTargetFsmCurrentFsm": cfprSysdebugManualCoreFileExportTargetFsmCurrentFsm,
       "cfprSysdebugManualCoreFileExportTargetFsmDescrData": cfprSysdebugManualCoreFileExportTargetFsmDescrData,
       "cfprSysdebugManualCoreFileExportTargetFsmFsmStatus": cfprSysdebugManualCoreFileExportTargetFsmFsmStatus,
       "cfprSysdebugManualCoreFileExportTargetFsmProgress": cfprSysdebugManualCoreFileExportTargetFsmProgress,
       "cfprSysdebugManualCoreFileExportTargetFsmRmtErrCode": cfprSysdebugManualCoreFileExportTargetFsmRmtErrCode,
       "cfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr": cfprSysdebugManualCoreFileExportTargetFsmRmtErrDescr,
       "cfprSysdebugManualCoreFileExportTargetFsmRmtRslt": cfprSysdebugManualCoreFileExportTargetFsmRmtRslt,
       "cfprSysdebugManualCoreFileExportTargetFsmStageTable": cfprSysdebugManualCoreFileExportTargetFsmStageTable,
       "cfprSysdebugManualCoreFileExportTargetFsmStageEntry": cfprSysdebugManualCoreFileExportTargetFsmStageEntry,
       "cfprSysdebugManualCoreFileExportTargetFsmStageInstanceId": cfprSysdebugManualCoreFileExportTargetFsmStageInstanceId,
       "cfprSysdebugManualCoreFileExportTargetFsmStageDn": cfprSysdebugManualCoreFileExportTargetFsmStageDn,
       "cfprSysdebugManualCoreFileExportTargetFsmStageRn": cfprSysdebugManualCoreFileExportTargetFsmStageRn,
       "cfprSysdebugManualCoreFileExportTargetFsmStageDescrData": cfprSysdebugManualCoreFileExportTargetFsmStageDescrData,
       "cfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime": cfprSysdebugManualCoreFileExportTargetFsmStageLastUpdateTime,
       "cfprSysdebugManualCoreFileExportTargetFsmStageName": cfprSysdebugManualCoreFileExportTargetFsmStageName,
       "cfprSysdebugManualCoreFileExportTargetFsmStageOrder": cfprSysdebugManualCoreFileExportTargetFsmStageOrder,
       "cfprSysdebugManualCoreFileExportTargetFsmStageRetry": cfprSysdebugManualCoreFileExportTargetFsmStageRetry,
       "cfprSysdebugManualCoreFileExportTargetFsmStageStageStatus": cfprSysdebugManualCoreFileExportTargetFsmStageStageStatus,
       "cfprSysdebugManualCoreFileExportTargetFsmTaskTable": cfprSysdebugManualCoreFileExportTargetFsmTaskTable,
       "cfprSysdebugManualCoreFileExportTargetFsmTaskEntry": cfprSysdebugManualCoreFileExportTargetFsmTaskEntry,
       "cfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId": cfprSysdebugManualCoreFileExportTargetFsmTaskInstanceId,
       "cfprSysdebugManualCoreFileExportTargetFsmTaskDn": cfprSysdebugManualCoreFileExportTargetFsmTaskDn,
       "cfprSysdebugManualCoreFileExportTargetFsmTaskRn": cfprSysdebugManualCoreFileExportTargetFsmTaskRn,
       "cfprSysdebugManualCoreFileExportTargetFsmTaskCompletion": cfprSysdebugManualCoreFileExportTargetFsmTaskCompletion,
       "cfprSysdebugManualCoreFileExportTargetFsmTaskFlags": cfprSysdebugManualCoreFileExportTargetFsmTaskFlags,
       "cfprSysdebugManualCoreFileExportTargetFsmTaskItem": cfprSysdebugManualCoreFileExportTargetFsmTaskItem,
       "cfprSysdebugManualCoreFileExportTargetFsmTaskSeqId": cfprSysdebugManualCoreFileExportTargetFsmTaskSeqId,
       "cfprSysdebugTechSupFileRepositoryTable": cfprSysdebugTechSupFileRepositoryTable,
       "cfprSysdebugTechSupFileRepositoryEntry": cfprSysdebugTechSupFileRepositoryEntry,
       "cfprSysdebugTechSupFileRepositoryInstanceId": cfprSysdebugTechSupFileRepositoryInstanceId,
       "cfprSysdebugTechSupFileRepositoryDn": cfprSysdebugTechSupFileRepositoryDn,
       "cfprSysdebugTechSupFileRepositoryRn": cfprSysdebugTechSupFileRepositoryRn,
       "cfprSysdebugTechSupportTable": cfprSysdebugTechSupportTable,
       "cfprSysdebugTechSupportEntry": cfprSysdebugTechSupportEntry,
       "cfprSysdebugTechSupportInstanceId": cfprSysdebugTechSupportInstanceId,
       "cfprSysdebugTechSupportDn": cfprSysdebugTechSupportDn,
       "cfprSysdebugTechSupportRn": cfprSysdebugTechSupportRn,
       "cfprSysdebugTechSupportAdminState": cfprSysdebugTechSupportAdminState,
       "cfprSysdebugTechSupportCreationTS": cfprSysdebugTechSupportCreationTS,
       "cfprSysdebugTechSupportDescr": cfprSysdebugTechSupportDescr,
       "cfprSysdebugTechSupportFsmDescr": cfprSysdebugTechSupportFsmDescr,
       "cfprSysdebugTechSupportFsmPrev": cfprSysdebugTechSupportFsmPrev,
       "cfprSysdebugTechSupportFsmProgr": cfprSysdebugTechSupportFsmProgr,
       "cfprSysdebugTechSupportFsmRmtInvErrCode": cfprSysdebugTechSupportFsmRmtInvErrCode,
       "cfprSysdebugTechSupportFsmRmtInvErrDescr": cfprSysdebugTechSupportFsmRmtInvErrDescr,
       "cfprSysdebugTechSupportFsmRmtInvRslt": cfprSysdebugTechSupportFsmRmtInvRslt,
       "cfprSysdebugTechSupportFsmStageDescr": cfprSysdebugTechSupportFsmStageDescr,
       "cfprSysdebugTechSupportFsmStamp": cfprSysdebugTechSupportFsmStamp,
       "cfprSysdebugTechSupportFsmStatus": cfprSysdebugTechSupportFsmStatus,
       "cfprSysdebugTechSupportFsmTry": cfprSysdebugTechSupportFsmTry,
       "cfprSysdebugTechSupportName": cfprSysdebugTechSupportName,
       "cfprSysdebugTechSupportOperState": cfprSysdebugTechSupportOperState,
       "cfprSysdebugTechSupportSize": cfprSysdebugTechSupportSize,
       "cfprSysdebugTechSupportSwitchId": cfprSysdebugTechSupportSwitchId,
       "cfprSysdebugTechSupportTs": cfprSysdebugTechSupportTs,
       "cfprSysdebugTechSupportUri": cfprSysdebugTechSupportUri,
       "cfprSysdebugTechSupportCmdOptTable": cfprSysdebugTechSupportCmdOptTable,
       "cfprSysdebugTechSupportCmdOptEntry": cfprSysdebugTechSupportCmdOptEntry,
       "cfprSysdebugTechSupportCmdOptInstanceId": cfprSysdebugTechSupportCmdOptInstanceId,
       "cfprSysdebugTechSupportCmdOptDn": cfprSysdebugTechSupportCmdOptDn,
       "cfprSysdebugTechSupportCmdOptRn": cfprSysdebugTechSupportCmdOptRn,
       "cfprSysdebugTechSupportCmdOptChassisCimcId": cfprSysdebugTechSupportCmdOptChassisCimcId,
       "cfprSysdebugTechSupportCmdOptChassisId": cfprSysdebugTechSupportCmdOptChassisId,
       "cfprSysdebugTechSupportCmdOptChassisIomId": cfprSysdebugTechSupportCmdOptChassisIomId,
       "cfprSysdebugTechSupportCmdOptCimcAdapterId": cfprSysdebugTechSupportCmdOptCimcAdapterId,
       "cfprSysdebugTechSupportCmdOptFabExtId": cfprSysdebugTechSupportCmdOptFabExtId,
       "cfprSysdebugTechSupportCmdOptMajorOptType": cfprSysdebugTechSupportCmdOptMajorOptType,
       "cfprSysdebugTechSupportCmdOptRackServerAdapterId": cfprSysdebugTechSupportCmdOptRackServerAdapterId,
       "cfprSysdebugTechSupportCmdOptRackServerId": cfprSysdebugTechSupportCmdOptRackServerId,
       "cfprSysdebugTechSupportFsmTable": cfprSysdebugTechSupportFsmTable,
       "cfprSysdebugTechSupportFsmEntry": cfprSysdebugTechSupportFsmEntry,
       "cfprSysdebugTechSupportFsmInstanceId": cfprSysdebugTechSupportFsmInstanceId,
       "cfprSysdebugTechSupportFsmDn": cfprSysdebugTechSupportFsmDn,
       "cfprSysdebugTechSupportFsmRn": cfprSysdebugTechSupportFsmRn,
       "cfprSysdebugTechSupportFsmCompletionTime": cfprSysdebugTechSupportFsmCompletionTime,
       "cfprSysdebugTechSupportFsmCurrentFsm": cfprSysdebugTechSupportFsmCurrentFsm,
       "cfprSysdebugTechSupportFsmDescrData": cfprSysdebugTechSupportFsmDescrData,
       "cfprSysdebugTechSupportFsmFsmStatus": cfprSysdebugTechSupportFsmFsmStatus,
       "cfprSysdebugTechSupportFsmProgress": cfprSysdebugTechSupportFsmProgress,
       "cfprSysdebugTechSupportFsmRmtErrCode": cfprSysdebugTechSupportFsmRmtErrCode,
       "cfprSysdebugTechSupportFsmRmtErrDescr": cfprSysdebugTechSupportFsmRmtErrDescr,
       "cfprSysdebugTechSupportFsmRmtRslt": cfprSysdebugTechSupportFsmRmtRslt,
       "cfprSysdebugTechSupportFsmStageTable": cfprSysdebugTechSupportFsmStageTable,
       "cfprSysdebugTechSupportFsmStageEntry": cfprSysdebugTechSupportFsmStageEntry,
       "cfprSysdebugTechSupportFsmStageInstanceId": cfprSysdebugTechSupportFsmStageInstanceId,
       "cfprSysdebugTechSupportFsmStageDn": cfprSysdebugTechSupportFsmStageDn,
       "cfprSysdebugTechSupportFsmStageRn": cfprSysdebugTechSupportFsmStageRn,
       "cfprSysdebugTechSupportFsmStageDescrData": cfprSysdebugTechSupportFsmStageDescrData,
       "cfprSysdebugTechSupportFsmStageLastUpdateTime": cfprSysdebugTechSupportFsmStageLastUpdateTime,
       "cfprSysdebugTechSupportFsmStageName": cfprSysdebugTechSupportFsmStageName,
       "cfprSysdebugTechSupportFsmStageOrder": cfprSysdebugTechSupportFsmStageOrder,
       "cfprSysdebugTechSupportFsmStageRetry": cfprSysdebugTechSupportFsmStageRetry,
       "cfprSysdebugTechSupportFsmStageStageStatus": cfprSysdebugTechSupportFsmStageStageStatus,
       "cfprSysdebugTechSupportFsmTaskTable": cfprSysdebugTechSupportFsmTaskTable,
       "cfprSysdebugTechSupportFsmTaskEntry": cfprSysdebugTechSupportFsmTaskEntry,
       "cfprSysdebugTechSupportFsmTaskInstanceId": cfprSysdebugTechSupportFsmTaskInstanceId,
       "cfprSysdebugTechSupportFsmTaskDn": cfprSysdebugTechSupportFsmTaskDn,
       "cfprSysdebugTechSupportFsmTaskRn": cfprSysdebugTechSupportFsmTaskRn,
       "cfprSysdebugTechSupportFsmTaskCompletion": cfprSysdebugTechSupportFsmTaskCompletion,
       "cfprSysdebugTechSupportFsmTaskFlags": cfprSysdebugTechSupportFsmTaskFlags,
       "cfprSysdebugTechSupportFsmTaskItem": cfprSysdebugTechSupportFsmTaskItem,
       "cfprSysdebugTechSupportFsmTaskSeqId": cfprSysdebugTechSupportFsmTaskSeqId,
       "cfprSysdebugAdaptorCoreStatsTable": cfprSysdebugAdaptorCoreStatsTable,
       "cfprSysdebugAdaptorCoreStatsEntry": cfprSysdebugAdaptorCoreStatsEntry,
       "cfprSysdebugAdaptorCoreStatsInstanceId": cfprSysdebugAdaptorCoreStatsInstanceId,
       "cfprSysdebugAdaptorCoreStatsDn": cfprSysdebugAdaptorCoreStatsDn,
       "cfprSysdebugAdaptorCoreStatsRn": cfprSysdebugAdaptorCoreStatsRn,
       "cfprSysdebugAdaptorCoreStatsAdaptorId": cfprSysdebugAdaptorCoreStatsAdaptorId,
       "cfprSysdebugAdaptorCoreStatsExcessiveCore": cfprSysdebugAdaptorCoreStatsExcessiveCore,
       "cfprSysdebugAdaptorCoreStatsNumCore": cfprSysdebugAdaptorCoreStatsNumCore,
       "cfprSysdebugAdaptorCoreStatsSlotId": cfprSysdebugAdaptorCoreStatsSlotId,
       "cfprSysdebugCpuOverallTable": cfprSysdebugCpuOverallTable,
       "cfprSysdebugCpuOverallEntry": cfprSysdebugCpuOverallEntry,
       "cfprSysdebugCpuOverallInstanceId": cfprSysdebugCpuOverallInstanceId,
       "cfprSysdebugCpuOverallDn": cfprSysdebugCpuOverallDn,
       "cfprSysdebugCpuOverallRn": cfprSysdebugCpuOverallRn,
       "cfprSysdebugCpuOverallCpu": cfprSysdebugCpuOverallCpu,
       "cfprSysdebugCpuOverallGenTime": cfprSysdebugCpuOverallGenTime,
       "cfprSysdebugCpuOverallHighUsageDuration": cfprSysdebugCpuOverallHighUsageDuration,
       "cfprSysdebugCpuOverallIdle": cfprSysdebugCpuOverallIdle,
       "cfprSysdebugCpuOverallIowait": cfprSysdebugCpuOverallIowait,
       "cfprSysdebugCpuOverallIrq": cfprSysdebugCpuOverallIrq,
       "cfprSysdebugCpuOverallIsCpuUsageHigh": cfprSysdebugCpuOverallIsCpuUsageHigh,
       "cfprSysdebugCpuOverallNice": cfprSysdebugCpuOverallNice,
       "cfprSysdebugCpuOverallSoftirqs": cfprSysdebugCpuOverallSoftirqs,
       "cfprSysdebugCpuOverallSystem": cfprSysdebugCpuOverallSystem,
       "cfprSysdebugCpuOverallUser": cfprSysdebugCpuOverallUser,
       "cfprSysdebugCpuOverallHeadTable": cfprSysdebugCpuOverallHeadTable,
       "cfprSysdebugCpuOverallHeadEntry": cfprSysdebugCpuOverallHeadEntry,
       "cfprSysdebugCpuOverallHeadInstanceId": cfprSysdebugCpuOverallHeadInstanceId,
       "cfprSysdebugCpuOverallHeadDn": cfprSysdebugCpuOverallHeadDn,
       "cfprSysdebugCpuOverallHeadRn": cfprSysdebugCpuOverallHeadRn,
       "cfprSysdebugCpuOverallHeadAdminState": cfprSysdebugCpuOverallHeadAdminState,
       "cfprSysdebugCpuOverallHeadFaultThreshold": cfprSysdebugCpuOverallHeadFaultThreshold,
       "cfprSysdebugCpuOverallHeadFsmDescr": cfprSysdebugCpuOverallHeadFsmDescr,
       "cfprSysdebugCpuOverallHeadFsmPrev": cfprSysdebugCpuOverallHeadFsmPrev,
       "cfprSysdebugCpuOverallHeadFsmProgr": cfprSysdebugCpuOverallHeadFsmProgr,
       "cfprSysdebugCpuOverallHeadFsmRmtInvErrCode": cfprSysdebugCpuOverallHeadFsmRmtInvErrCode,
       "cfprSysdebugCpuOverallHeadFsmRmtInvErrDescr": cfprSysdebugCpuOverallHeadFsmRmtInvErrDescr,
       "cfprSysdebugCpuOverallHeadFsmRmtInvRslt": cfprSysdebugCpuOverallHeadFsmRmtInvRslt,
       "cfprSysdebugCpuOverallHeadFsmStageDescr": cfprSysdebugCpuOverallHeadFsmStageDescr,
       "cfprSysdebugCpuOverallHeadFsmStamp": cfprSysdebugCpuOverallHeadFsmStamp,
       "cfprSysdebugCpuOverallHeadFsmStatus": cfprSysdebugCpuOverallHeadFsmStatus,
       "cfprSysdebugCpuOverallHeadFsmTry": cfprSysdebugCpuOverallHeadFsmTry,
       "cfprSysdebugCpuOverallHeadFsmTable": cfprSysdebugCpuOverallHeadFsmTable,
       "cfprSysdebugCpuOverallHeadFsmEntry": cfprSysdebugCpuOverallHeadFsmEntry,
       "cfprSysdebugCpuOverallHeadFsmInstanceId": cfprSysdebugCpuOverallHeadFsmInstanceId,
       "cfprSysdebugCpuOverallHeadFsmDn": cfprSysdebugCpuOverallHeadFsmDn,
       "cfprSysdebugCpuOverallHeadFsmRn": cfprSysdebugCpuOverallHeadFsmRn,
       "cfprSysdebugCpuOverallHeadFsmCompletionTime": cfprSysdebugCpuOverallHeadFsmCompletionTime,
       "cfprSysdebugCpuOverallHeadFsmCurrentFsm": cfprSysdebugCpuOverallHeadFsmCurrentFsm,
       "cfprSysdebugCpuOverallHeadFsmDescrData": cfprSysdebugCpuOverallHeadFsmDescrData,
       "cfprSysdebugCpuOverallHeadFsmFsmStatus": cfprSysdebugCpuOverallHeadFsmFsmStatus,
       "cfprSysdebugCpuOverallHeadFsmProgress": cfprSysdebugCpuOverallHeadFsmProgress,
       "cfprSysdebugCpuOverallHeadFsmRmtErrCode": cfprSysdebugCpuOverallHeadFsmRmtErrCode,
       "cfprSysdebugCpuOverallHeadFsmRmtErrDescr": cfprSysdebugCpuOverallHeadFsmRmtErrDescr,
       "cfprSysdebugCpuOverallHeadFsmRmtRslt": cfprSysdebugCpuOverallHeadFsmRmtRslt,
       "cfprSysdebugCpuOverallHeadFsmStageTable": cfprSysdebugCpuOverallHeadFsmStageTable,
       "cfprSysdebugCpuOverallHeadFsmStageEntry": cfprSysdebugCpuOverallHeadFsmStageEntry,
       "cfprSysdebugCpuOverallHeadFsmStageInstanceId": cfprSysdebugCpuOverallHeadFsmStageInstanceId,
       "cfprSysdebugCpuOverallHeadFsmStageDn": cfprSysdebugCpuOverallHeadFsmStageDn,
       "cfprSysdebugCpuOverallHeadFsmStageRn": cfprSysdebugCpuOverallHeadFsmStageRn,
       "cfprSysdebugCpuOverallHeadFsmStageDescrData": cfprSysdebugCpuOverallHeadFsmStageDescrData,
       "cfprSysdebugCpuOverallHeadFsmStageLastUpdateTime": cfprSysdebugCpuOverallHeadFsmStageLastUpdateTime,
       "cfprSysdebugCpuOverallHeadFsmStageName": cfprSysdebugCpuOverallHeadFsmStageName,
       "cfprSysdebugCpuOverallHeadFsmStageOrder": cfprSysdebugCpuOverallHeadFsmStageOrder,
       "cfprSysdebugCpuOverallHeadFsmStageRetry": cfprSysdebugCpuOverallHeadFsmStageRetry,
       "cfprSysdebugCpuOverallHeadFsmStageStageStatus": cfprSysdebugCpuOverallHeadFsmStageStageStatus,
       "cfprSysdebugCpuOverallHeadFsmTaskTable": cfprSysdebugCpuOverallHeadFsmTaskTable,
       "cfprSysdebugCpuOverallHeadFsmTaskEntry": cfprSysdebugCpuOverallHeadFsmTaskEntry,
       "cfprSysdebugCpuOverallHeadFsmTaskInstanceId": cfprSysdebugCpuOverallHeadFsmTaskInstanceId,
       "cfprSysdebugCpuOverallHeadFsmTaskDn": cfprSysdebugCpuOverallHeadFsmTaskDn,
       "cfprSysdebugCpuOverallHeadFsmTaskRn": cfprSysdebugCpuOverallHeadFsmTaskRn,
       "cfprSysdebugCpuOverallHeadFsmTaskCompletion": cfprSysdebugCpuOverallHeadFsmTaskCompletion,
       "cfprSysdebugCpuOverallHeadFsmTaskFlags": cfprSysdebugCpuOverallHeadFsmTaskFlags,
       "cfprSysdebugCpuOverallHeadFsmTaskItem": cfprSysdebugCpuOverallHeadFsmTaskItem,
       "cfprSysdebugCpuOverallHeadFsmTaskSeqId": cfprSysdebugCpuOverallHeadFsmTaskSeqId,
       "cfprSysdebugCpuProcessTable": cfprSysdebugCpuProcessTable,
       "cfprSysdebugCpuProcessEntry": cfprSysdebugCpuProcessEntry,
       "cfprSysdebugCpuProcessInstanceId": cfprSysdebugCpuProcessInstanceId,
       "cfprSysdebugCpuProcessDn": cfprSysdebugCpuProcessDn,
       "cfprSysdebugCpuProcessRn": cfprSysdebugCpuProcessRn,
       "cfprSysdebugCpuProcessGenTime": cfprSysdebugCpuProcessGenTime,
       "cfprSysdebugCpuProcessPid": cfprSysdebugCpuProcessPid,
       "cfprSysdebugCpuProcessProcess": cfprSysdebugCpuProcessProcess,
       "cfprSysdebugCpuProcessUsagePct": cfprSysdebugCpuProcessUsagePct,
       "cfprSysdebugCpuProcessHeadTable": cfprSysdebugCpuProcessHeadTable,
       "cfprSysdebugCpuProcessHeadEntry": cfprSysdebugCpuProcessHeadEntry,
       "cfprSysdebugCpuProcessHeadInstanceId": cfprSysdebugCpuProcessHeadInstanceId,
       "cfprSysdebugCpuProcessHeadDn": cfprSysdebugCpuProcessHeadDn,
       "cfprSysdebugCpuProcessHeadRn": cfprSysdebugCpuProcessHeadRn,
       "cfprSysdebugDebugMemLeakTable": cfprSysdebugDebugMemLeakTable,
       "cfprSysdebugDebugMemLeakEntry": cfprSysdebugDebugMemLeakEntry,
       "cfprSysdebugDebugMemLeakInstanceId": cfprSysdebugDebugMemLeakInstanceId,
       "cfprSysdebugDebugMemLeakDn": cfprSysdebugDebugMemLeakDn,
       "cfprSysdebugDebugMemLeakRn": cfprSysdebugDebugMemLeakRn,
       "cfprSysdebugDebugMemLeakLogStatusAppAG": cfprSysdebugDebugMemLeakLogStatusAppAG,
       "cfprSysdebugDebugMemLeakLogStatusBladeAG": cfprSysdebugDebugMemLeakLogStatusBladeAG,
       "cfprSysdebugDebugMemLeakLogStatusDcosAG": cfprSysdebugDebugMemLeakLogStatusDcosAG,
       "cfprSysdebugDebugMemLeakLogStatusDme": cfprSysdebugDebugMemLeakLogStatusDme,
       "cfprSysdebugDebugMemLeakLogStatusExtvmmAG": cfprSysdebugDebugMemLeakLogStatusExtvmmAG,
       "cfprSysdebugDebugMemLeakLogStatusHostagentAG": cfprSysdebugDebugMemLeakLogStatusHostagentAG,
       "cfprSysdebugDebugMemLeakLogStatusLicenseAG": cfprSysdebugDebugMemLeakLogStatusLicenseAG,
       "cfprSysdebugDebugMemLeakLogStatusNicAG": cfprSysdebugDebugMemLeakLogStatusNicAG,
       "cfprSysdebugDebugMemLeakLogStatusPortAG": cfprSysdebugDebugMemLeakLogStatusPortAG,
       "cfprSysdebugDebugMemLeakLogStatusRsdAG": cfprSysdebugDebugMemLeakLogStatusRsdAG,
       "cfprSysdebugDebugMemLeakLogStatusServiceOrchAG": cfprSysdebugDebugMemLeakLogStatusServiceOrchAG,
       "cfprSysdebugDebugMemLeakLogStatusSessionmgrAG": cfprSysdebugDebugMemLeakLogStatusSessionmgrAG,
       "cfprSysdebugDebugMemLeakLogStatusStatsAG": cfprSysdebugDebugMemLeakLogStatusStatsAG,
       "cfprSysdebugDebugMemLeakLogStatusSvcmonAG": cfprSysdebugDebugMemLeakLogStatusSvcmonAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagAppAG": cfprSysdebugDebugMemLeakStackTraceFlagAppAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagBladeAG": cfprSysdebugDebugMemLeakStackTraceFlagBladeAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagDcosAG": cfprSysdebugDebugMemLeakStackTraceFlagDcosAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagDme": cfprSysdebugDebugMemLeakStackTraceFlagDme,
       "cfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG": cfprSysdebugDebugMemLeakStackTraceFlagExtvmmAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagHostagentAG": cfprSysdebugDebugMemLeakStackTraceFlagHostagentAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagLicenseAG": cfprSysdebugDebugMemLeakStackTraceFlagLicenseAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagNicAG": cfprSysdebugDebugMemLeakStackTraceFlagNicAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagPortAG": cfprSysdebugDebugMemLeakStackTraceFlagPortAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagRsdAG": cfprSysdebugDebugMemLeakStackTraceFlagRsdAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG": cfprSysdebugDebugMemLeakStackTraceFlagServiceOrchAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG": cfprSysdebugDebugMemLeakStackTraceFlagSessionmgrAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagStatsAG": cfprSysdebugDebugMemLeakStackTraceFlagStatsAG,
       "cfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG": cfprSysdebugDebugMemLeakStackTraceFlagSvcmonAG,
       "cfprSysdebugMemoryHeadTable": cfprSysdebugMemoryHeadTable,
       "cfprSysdebugMemoryHeadEntry": cfprSysdebugMemoryHeadEntry,
       "cfprSysdebugMemoryHeadInstanceId": cfprSysdebugMemoryHeadInstanceId,
       "cfprSysdebugMemoryHeadDn": cfprSysdebugMemoryHeadDn,
       "cfprSysdebugMemoryHeadRn": cfprSysdebugMemoryHeadRn,
       "cfprSysdebugMemoryHeadAdminState": cfprSysdebugMemoryHeadAdminState,
       "cfprSysdebugMemoryHeadFaultThreshold": cfprSysdebugMemoryHeadFaultThreshold,
       "cfprSysdebugMemoryHeadFsmDescr": cfprSysdebugMemoryHeadFsmDescr,
       "cfprSysdebugMemoryHeadFsmPrev": cfprSysdebugMemoryHeadFsmPrev,
       "cfprSysdebugMemoryHeadFsmProgr": cfprSysdebugMemoryHeadFsmProgr,
       "cfprSysdebugMemoryHeadFsmRmtInvErrCode": cfprSysdebugMemoryHeadFsmRmtInvErrCode,
       "cfprSysdebugMemoryHeadFsmRmtInvErrDescr": cfprSysdebugMemoryHeadFsmRmtInvErrDescr,
       "cfprSysdebugMemoryHeadFsmRmtInvRslt": cfprSysdebugMemoryHeadFsmRmtInvRslt,
       "cfprSysdebugMemoryHeadFsmStageDescr": cfprSysdebugMemoryHeadFsmStageDescr,
       "cfprSysdebugMemoryHeadFsmStamp": cfprSysdebugMemoryHeadFsmStamp,
       "cfprSysdebugMemoryHeadFsmStatus": cfprSysdebugMemoryHeadFsmStatus,
       "cfprSysdebugMemoryHeadFsmTry": cfprSysdebugMemoryHeadFsmTry,
       "cfprSysdebugMemoryHeadFsmTable": cfprSysdebugMemoryHeadFsmTable,
       "cfprSysdebugMemoryHeadFsmEntry": cfprSysdebugMemoryHeadFsmEntry,
       "cfprSysdebugMemoryHeadFsmInstanceId": cfprSysdebugMemoryHeadFsmInstanceId,
       "cfprSysdebugMemoryHeadFsmDn": cfprSysdebugMemoryHeadFsmDn,
       "cfprSysdebugMemoryHeadFsmRn": cfprSysdebugMemoryHeadFsmRn,
       "cfprSysdebugMemoryHeadFsmCompletionTime": cfprSysdebugMemoryHeadFsmCompletionTime,
       "cfprSysdebugMemoryHeadFsmCurrentFsm": cfprSysdebugMemoryHeadFsmCurrentFsm,
       "cfprSysdebugMemoryHeadFsmDescrData": cfprSysdebugMemoryHeadFsmDescrData,
       "cfprSysdebugMemoryHeadFsmFsmStatus": cfprSysdebugMemoryHeadFsmFsmStatus,
       "cfprSysdebugMemoryHeadFsmProgress": cfprSysdebugMemoryHeadFsmProgress,
       "cfprSysdebugMemoryHeadFsmRmtErrCode": cfprSysdebugMemoryHeadFsmRmtErrCode,
       "cfprSysdebugMemoryHeadFsmRmtErrDescr": cfprSysdebugMemoryHeadFsmRmtErrDescr,
       "cfprSysdebugMemoryHeadFsmRmtRslt": cfprSysdebugMemoryHeadFsmRmtRslt,
       "cfprSysdebugMemoryHeadFsmStageTable": cfprSysdebugMemoryHeadFsmStageTable,
       "cfprSysdebugMemoryHeadFsmStageEntry": cfprSysdebugMemoryHeadFsmStageEntry,
       "cfprSysdebugMemoryHeadFsmStageInstanceId": cfprSysdebugMemoryHeadFsmStageInstanceId,
       "cfprSysdebugMemoryHeadFsmStageDn": cfprSysdebugMemoryHeadFsmStageDn,
       "cfprSysdebugMemoryHeadFsmStageRn": cfprSysdebugMemoryHeadFsmStageRn,
       "cfprSysdebugMemoryHeadFsmStageDescrData": cfprSysdebugMemoryHeadFsmStageDescrData,
       "cfprSysdebugMemoryHeadFsmStageLastUpdateTime": cfprSysdebugMemoryHeadFsmStageLastUpdateTime,
       "cfprSysdebugMemoryHeadFsmStageName": cfprSysdebugMemoryHeadFsmStageName,
       "cfprSysdebugMemoryHeadFsmStageOrder": cfprSysdebugMemoryHeadFsmStageOrder,
       "cfprSysdebugMemoryHeadFsmStageRetry": cfprSysdebugMemoryHeadFsmStageRetry,
       "cfprSysdebugMemoryHeadFsmStageStageStatus": cfprSysdebugMemoryHeadFsmStageStageStatus,
       "cfprSysdebugMemoryHeadFsmTaskTable": cfprSysdebugMemoryHeadFsmTaskTable,
       "cfprSysdebugMemoryHeadFsmTaskEntry": cfprSysdebugMemoryHeadFsmTaskEntry,
       "cfprSysdebugMemoryHeadFsmTaskInstanceId": cfprSysdebugMemoryHeadFsmTaskInstanceId,
       "cfprSysdebugMemoryHeadFsmTaskDn": cfprSysdebugMemoryHeadFsmTaskDn,
       "cfprSysdebugMemoryHeadFsmTaskRn": cfprSysdebugMemoryHeadFsmTaskRn,
       "cfprSysdebugMemoryHeadFsmTaskCompletion": cfprSysdebugMemoryHeadFsmTaskCompletion,
       "cfprSysdebugMemoryHeadFsmTaskFlags": cfprSysdebugMemoryHeadFsmTaskFlags,
       "cfprSysdebugMemoryHeadFsmTaskItem": cfprSysdebugMemoryHeadFsmTaskItem,
       "cfprSysdebugMemoryHeadFsmTaskSeqId": cfprSysdebugMemoryHeadFsmTaskSeqId,
       "cfprSysdebugMemoryOverallTable": cfprSysdebugMemoryOverallTable,
       "cfprSysdebugMemoryOverallEntry": cfprSysdebugMemoryOverallEntry,
       "cfprSysdebugMemoryOverallInstanceId": cfprSysdebugMemoryOverallInstanceId,
       "cfprSysdebugMemoryOverallDn": cfprSysdebugMemoryOverallDn,
       "cfprSysdebugMemoryOverallRn": cfprSysdebugMemoryOverallRn,
       "cfprSysdebugMemoryOverallHighRamMemDuration": cfprSysdebugMemoryOverallHighRamMemDuration,
       "cfprSysdebugMemoryOverallIsRamMemHigh": cfprSysdebugMemoryOverallIsRamMemHigh,
       "cfprSysdebugMemoryOverallRamMemPct": cfprSysdebugMemoryOverallRamMemPct,
       "cfprSysdebugMemoryOverallRamMemoryTotal": cfprSysdebugMemoryOverallRamMemoryTotal,
       "cfprSysdebugMemoryOverallRamMemoryUsed": cfprSysdebugMemoryOverallRamMemoryUsed,
       "cfprSysdebugMemoryOverallSystem": cfprSysdebugMemoryOverallSystem,
       "cfprSysdebugMemoryProcessTable": cfprSysdebugMemoryProcessTable,
       "cfprSysdebugMemoryProcessEntry": cfprSysdebugMemoryProcessEntry,
       "cfprSysdebugMemoryProcessInstanceId": cfprSysdebugMemoryProcessInstanceId,
       "cfprSysdebugMemoryProcessDn": cfprSysdebugMemoryProcessDn,
       "cfprSysdebugMemoryProcessRn": cfprSysdebugMemoryProcessRn,
       "cfprSysdebugMemoryProcessGenTime": cfprSysdebugMemoryProcessGenTime,
       "cfprSysdebugMemoryProcessHeapMemLimit": cfprSysdebugMemoryProcessHeapMemLimit,
       "cfprSysdebugMemoryProcessHeapMemPct": cfprSysdebugMemoryProcessHeapMemPct,
       "cfprSysdebugMemoryProcessHeapMemUsed": cfprSysdebugMemoryProcessHeapMemUsed,
       "cfprSysdebugMemoryProcessHighHeapMemDuration": cfprSysdebugMemoryProcessHighHeapMemDuration,
       "cfprSysdebugMemoryProcessHighStackMemDuration": cfprSysdebugMemoryProcessHighStackMemDuration,
       "cfprSysdebugMemoryProcessIsHeapMemHigh": cfprSysdebugMemoryProcessIsHeapMemHigh,
       "cfprSysdebugMemoryProcessIsStackMemHigh": cfprSysdebugMemoryProcessIsStackMemHigh,
       "cfprSysdebugMemoryProcessPid": cfprSysdebugMemoryProcessPid,
       "cfprSysdebugMemoryProcessProcess": cfprSysdebugMemoryProcessProcess,
       "cfprSysdebugMemoryProcessStackMemLimit": cfprSysdebugMemoryProcessStackMemLimit,
       "cfprSysdebugMemoryProcessStackMemPct": cfprSysdebugMemoryProcessStackMemPct,
       "cfprSysdebugMemoryProcessStackMemUsed": cfprSysdebugMemoryProcessStackMemUsed}
)
