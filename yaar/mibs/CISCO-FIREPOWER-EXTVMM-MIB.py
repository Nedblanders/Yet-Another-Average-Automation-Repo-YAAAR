# SNMP MIB module (CISCO-FIREPOWER-EXTVMM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-EXTVMM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:24:46 2026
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

(CfprCommFilePathProtocol,
 CfprConditionRemoteInvRslt,
 CfprExtvmmEpFsmCurrentFsm,
 CfprExtvmmEpFsmStageName,
 CfprExtvmmEpFsmTaskItem,
 CfprExtvmmFabricNetworkType,
 CfprExtvmmKeyStoreFsmCurrentFsm,
 CfprExtvmmKeyStoreFsmStageName,
 CfprExtvmmKeyStoreFsmTaskItem,
 CfprExtvmmMasterExtKeyFsmCurrentFsm,
 CfprExtvmmMasterExtKeyFsmStageName,
 CfprExtvmmMasterExtKeyFsmTaskItem,
 CfprExtvmmNetworkSetConfigQualifier,
 CfprExtvmmNetworkSetsFsmCurrentFsm,
 CfprExtvmmNetworkSetsFsmStageName,
 CfprExtvmmNetworkSetsFsmTaskItem,
 CfprExtvmmProviderFsmCurrentFsm,
 CfprExtvmmProviderFsmStageName,
 CfprExtvmmProviderFsmTaskItem,
 CfprExtvmmProviderVendorType,
 CfprExtvmmRefOperState,
 CfprExtvmmSwitchDelTaskFsmCurrentFsm,
 CfprExtvmmSwitchDelTaskFsmStageName,
 CfprExtvmmSwitchDelTaskFsmTaskItem,
 CfprExtvmmVcVersion,
 CfprExtvmmVnicType,
 CfprFsmCompletion,
 CfprFsmFlags,
 CfprFsmFsmStageStatus,
 CfprPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprCommFilePathProtocol",
    "CfprConditionRemoteInvRslt",
    "CfprExtvmmEpFsmCurrentFsm",
    "CfprExtvmmEpFsmStageName",
    "CfprExtvmmEpFsmTaskItem",
    "CfprExtvmmFabricNetworkType",
    "CfprExtvmmKeyStoreFsmCurrentFsm",
    "CfprExtvmmKeyStoreFsmStageName",
    "CfprExtvmmKeyStoreFsmTaskItem",
    "CfprExtvmmMasterExtKeyFsmCurrentFsm",
    "CfprExtvmmMasterExtKeyFsmStageName",
    "CfprExtvmmMasterExtKeyFsmTaskItem",
    "CfprExtvmmNetworkSetConfigQualifier",
    "CfprExtvmmNetworkSetsFsmCurrentFsm",
    "CfprExtvmmNetworkSetsFsmStageName",
    "CfprExtvmmNetworkSetsFsmTaskItem",
    "CfprExtvmmProviderFsmCurrentFsm",
    "CfprExtvmmProviderFsmStageName",
    "CfprExtvmmProviderFsmTaskItem",
    "CfprExtvmmProviderVendorType",
    "CfprExtvmmRefOperState",
    "CfprExtvmmSwitchDelTaskFsmCurrentFsm",
    "CfprExtvmmSwitchDelTaskFsmStageName",
    "CfprExtvmmSwitchDelTaskFsmTaskItem",
    "CfprExtvmmVcVersion",
    "CfprExtvmmVnicType",
    "CfprFsmCompletion",
    "CfprFsmFlags",
    "CfprFsmFsmStageStatus",
    "CfprPolicyPolicyOwner")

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

cfprExtvmmObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25)
)
if mibBuilder.loadTexts:
    cfprExtvmmObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprExtvmmObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprExtvmmObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprExtvmmObjects.setDescription("MIB representation of the Cisco Firepower EXTVMM management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprExtvmmEpTable_Object = MibTable
cfprExtvmmEpTable = _CfprExtvmmEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1)
)
if mibBuilder.loadTexts:
    cfprExtvmmEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpTable.setDescription("Cisco Firepower extvmm:Ep managed object table")
_CfprExtvmmEpEntry_Object = MibTableRow
cfprExtvmmEpEntry = _CfprExtvmmEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1)
)
cfprExtvmmEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpEntry.setDescription("Entry for the cfprExtvmmEpTable table.")
_CfprExtvmmEpInstanceId_Type = CfprManagedObjectId
_CfprExtvmmEpInstanceId_Object = MibTableColumn
cfprExtvmmEpInstanceId = _CfprExtvmmEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 1),
    _CfprExtvmmEpInstanceId_Type()
)
cfprExtvmmEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmEpDn_Type = CfprManagedObjectDn
_CfprExtvmmEpDn_Object = MibTableColumn
cfprExtvmmEpDn = _CfprExtvmmEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 2),
    _CfprExtvmmEpDn_Type()
)
cfprExtvmmEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpDn.setDescription("Cisco Firepower extvmm:Ep:dn managed object property")
_CfprExtvmmEpRn_Type = SnmpAdminString
_CfprExtvmmEpRn_Object = MibTableColumn
cfprExtvmmEpRn = _CfprExtvmmEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 3),
    _CfprExtvmmEpRn_Type()
)
cfprExtvmmEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpRn.setDescription("Cisco Firepower extvmm:Ep:rn managed object property")
_CfprExtvmmEpFsmDescr_Type = SnmpAdminString
_CfprExtvmmEpFsmDescr_Object = MibTableColumn
cfprExtvmmEpFsmDescr = _CfprExtvmmEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 4),
    _CfprExtvmmEpFsmDescr_Type()
)
cfprExtvmmEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmDescr.setDescription("Cisco Firepower extvmm:Ep:fsmDescr managed object property")
_CfprExtvmmEpFsmPrev_Type = SnmpAdminString
_CfprExtvmmEpFsmPrev_Object = MibTableColumn
cfprExtvmmEpFsmPrev = _CfprExtvmmEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 5),
    _CfprExtvmmEpFsmPrev_Type()
)
cfprExtvmmEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmPrev.setDescription("Cisco Firepower extvmm:Ep:fsmPrev managed object property")
_CfprExtvmmEpFsmProgr_Type = Gauge32
_CfprExtvmmEpFsmProgr_Object = MibTableColumn
cfprExtvmmEpFsmProgr = _CfprExtvmmEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 6),
    _CfprExtvmmEpFsmProgr_Type()
)
cfprExtvmmEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmProgr.setDescription("Cisco Firepower extvmm:Ep:fsmProgr managed object property")
_CfprExtvmmEpFsmRmtInvErrCode_Type = Gauge32
_CfprExtvmmEpFsmRmtInvErrCode_Object = MibTableColumn
cfprExtvmmEpFsmRmtInvErrCode = _CfprExtvmmEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 7),
    _CfprExtvmmEpFsmRmtInvErrCode_Type()
)
cfprExtvmmEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtInvErrCode.setDescription("Cisco Firepower extvmm:Ep:fsmRmtInvErrCode managed object property")
_CfprExtvmmEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprExtvmmEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprExtvmmEpFsmRmtInvErrDescr = _CfprExtvmmEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 8),
    _CfprExtvmmEpFsmRmtInvErrDescr_Type()
)
cfprExtvmmEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtInvErrDescr.setDescription("Cisco Firepower extvmm:Ep:fsmRmtInvErrDescr managed object property")
_CfprExtvmmEpFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmEpFsmRmtInvRslt_Object = MibTableColumn
cfprExtvmmEpFsmRmtInvRslt = _CfprExtvmmEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 9),
    _CfprExtvmmEpFsmRmtInvRslt_Type()
)
cfprExtvmmEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtInvRslt.setDescription("Cisco Firepower extvmm:Ep:fsmRmtInvRslt managed object property")
_CfprExtvmmEpFsmStageDescr_Type = SnmpAdminString
_CfprExtvmmEpFsmStageDescr_Object = MibTableColumn
cfprExtvmmEpFsmStageDescr = _CfprExtvmmEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 10),
    _CfprExtvmmEpFsmStageDescr_Type()
)
cfprExtvmmEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageDescr.setDescription("Cisco Firepower extvmm:Ep:fsmStageDescr managed object property")
_CfprExtvmmEpFsmStamp_Type = DateAndTime
_CfprExtvmmEpFsmStamp_Object = MibTableColumn
cfprExtvmmEpFsmStamp = _CfprExtvmmEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 11),
    _CfprExtvmmEpFsmStamp_Type()
)
cfprExtvmmEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStamp.setDescription("Cisco Firepower extvmm:Ep:fsmStamp managed object property")
_CfprExtvmmEpFsmStatus_Type = SnmpAdminString
_CfprExtvmmEpFsmStatus_Object = MibTableColumn
cfprExtvmmEpFsmStatus = _CfprExtvmmEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 12),
    _CfprExtvmmEpFsmStatus_Type()
)
cfprExtvmmEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStatus.setDescription("Cisco Firepower extvmm:Ep:fsmStatus managed object property")
_CfprExtvmmEpFsmTry_Type = Gauge32
_CfprExtvmmEpFsmTry_Object = MibTableColumn
cfprExtvmmEpFsmTry = _CfprExtvmmEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 13),
    _CfprExtvmmEpFsmTry_Type()
)
cfprExtvmmEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTry.setDescription("Cisco Firepower extvmm:Ep:fsmTry managed object property")
_CfprExtvmmEpGenNum_Type = Gauge32
_CfprExtvmmEpGenNum_Object = MibTableColumn
cfprExtvmmEpGenNum = _CfprExtvmmEpGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 1, 1, 14),
    _CfprExtvmmEpGenNum_Type()
)
cfprExtvmmEpGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpGenNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpGenNum.setDescription("Cisco Firepower extvmm:Ep:genNum managed object property")
_CfprExtvmmEpFsmTable_Object = MibTable
cfprExtvmmEpFsmTable = _CfprExtvmmEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2)
)
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTable.setDescription("Cisco Firepower extvmm:EpFsm managed object table")
_CfprExtvmmEpFsmEntry_Object = MibTableRow
cfprExtvmmEpFsmEntry = _CfprExtvmmEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1)
)
cfprExtvmmEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmEntry.setDescription("Entry for the cfprExtvmmEpFsmTable table.")
_CfprExtvmmEpFsmInstanceId_Type = CfprManagedObjectId
_CfprExtvmmEpFsmInstanceId_Object = MibTableColumn
cfprExtvmmEpFsmInstanceId = _CfprExtvmmEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 1),
    _CfprExtvmmEpFsmInstanceId_Type()
)
cfprExtvmmEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmEpFsmDn_Type = CfprManagedObjectDn
_CfprExtvmmEpFsmDn_Object = MibTableColumn
cfprExtvmmEpFsmDn = _CfprExtvmmEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 2),
    _CfprExtvmmEpFsmDn_Type()
)
cfprExtvmmEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmDn.setDescription("Cisco Firepower extvmm:EpFsm:dn managed object property")
_CfprExtvmmEpFsmRn_Type = SnmpAdminString
_CfprExtvmmEpFsmRn_Object = MibTableColumn
cfprExtvmmEpFsmRn = _CfprExtvmmEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 3),
    _CfprExtvmmEpFsmRn_Type()
)
cfprExtvmmEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRn.setDescription("Cisco Firepower extvmm:EpFsm:rn managed object property")
_CfprExtvmmEpFsmCompletionTime_Type = DateAndTime
_CfprExtvmmEpFsmCompletionTime_Object = MibTableColumn
cfprExtvmmEpFsmCompletionTime = _CfprExtvmmEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 4),
    _CfprExtvmmEpFsmCompletionTime_Type()
)
cfprExtvmmEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmCompletionTime.setDescription("Cisco Firepower extvmm:EpFsm:completionTime managed object property")
_CfprExtvmmEpFsmCurrentFsm_Type = CfprExtvmmEpFsmCurrentFsm
_CfprExtvmmEpFsmCurrentFsm_Object = MibTableColumn
cfprExtvmmEpFsmCurrentFsm = _CfprExtvmmEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 5),
    _CfprExtvmmEpFsmCurrentFsm_Type()
)
cfprExtvmmEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmCurrentFsm.setDescription("Cisco Firepower extvmm:EpFsm:currentFsm managed object property")
_CfprExtvmmEpFsmDescrData_Type = SnmpAdminString
_CfprExtvmmEpFsmDescrData_Object = MibTableColumn
cfprExtvmmEpFsmDescrData = _CfprExtvmmEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 6),
    _CfprExtvmmEpFsmDescrData_Type()
)
cfprExtvmmEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmDescrData.setDescription("Cisco Firepower extvmm:EpFsm:descr managed object property")
_CfprExtvmmEpFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmEpFsmFsmStatus_Object = MibTableColumn
cfprExtvmmEpFsmFsmStatus = _CfprExtvmmEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 7),
    _CfprExtvmmEpFsmFsmStatus_Type()
)
cfprExtvmmEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmFsmStatus.setDescription("Cisco Firepower extvmm:EpFsm:fsmStatus managed object property")
_CfprExtvmmEpFsmProgress_Type = Gauge32
_CfprExtvmmEpFsmProgress_Object = MibTableColumn
cfprExtvmmEpFsmProgress = _CfprExtvmmEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 8),
    _CfprExtvmmEpFsmProgress_Type()
)
cfprExtvmmEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmProgress.setDescription("Cisco Firepower extvmm:EpFsm:progress managed object property")
_CfprExtvmmEpFsmRmtErrCode_Type = Gauge32
_CfprExtvmmEpFsmRmtErrCode_Object = MibTableColumn
cfprExtvmmEpFsmRmtErrCode = _CfprExtvmmEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 9),
    _CfprExtvmmEpFsmRmtErrCode_Type()
)
cfprExtvmmEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtErrCode.setDescription("Cisco Firepower extvmm:EpFsm:rmtErrCode managed object property")
_CfprExtvmmEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprExtvmmEpFsmRmtErrDescr_Object = MibTableColumn
cfprExtvmmEpFsmRmtErrDescr = _CfprExtvmmEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 10),
    _CfprExtvmmEpFsmRmtErrDescr_Type()
)
cfprExtvmmEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtErrDescr.setDescription("Cisco Firepower extvmm:EpFsm:rmtErrDescr managed object property")
_CfprExtvmmEpFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmEpFsmRmtRslt_Object = MibTableColumn
cfprExtvmmEpFsmRmtRslt = _CfprExtvmmEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 2, 1, 11),
    _CfprExtvmmEpFsmRmtRslt_Type()
)
cfprExtvmmEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmRmtRslt.setDescription("Cisco Firepower extvmm:EpFsm:rmtRslt managed object property")
_CfprExtvmmEpFsmStageTable_Object = MibTable
cfprExtvmmEpFsmStageTable = _CfprExtvmmEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3)
)
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageTable.setDescription("Cisco Firepower extvmm:EpFsmStage managed object table")
_CfprExtvmmEpFsmStageEntry_Object = MibTableRow
cfprExtvmmEpFsmStageEntry = _CfprExtvmmEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1)
)
cfprExtvmmEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageEntry.setDescription("Entry for the cfprExtvmmEpFsmStageTable table.")
_CfprExtvmmEpFsmStageInstanceId_Type = CfprManagedObjectId
_CfprExtvmmEpFsmStageInstanceId_Object = MibTableColumn
cfprExtvmmEpFsmStageInstanceId = _CfprExtvmmEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1, 1),
    _CfprExtvmmEpFsmStageInstanceId_Type()
)
cfprExtvmmEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmEpFsmStageDn_Type = CfprManagedObjectDn
_CfprExtvmmEpFsmStageDn_Object = MibTableColumn
cfprExtvmmEpFsmStageDn = _CfprExtvmmEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1, 2),
    _CfprExtvmmEpFsmStageDn_Type()
)
cfprExtvmmEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageDn.setDescription("Cisco Firepower extvmm:EpFsmStage:dn managed object property")
_CfprExtvmmEpFsmStageRn_Type = SnmpAdminString
_CfprExtvmmEpFsmStageRn_Object = MibTableColumn
cfprExtvmmEpFsmStageRn = _CfprExtvmmEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1, 3),
    _CfprExtvmmEpFsmStageRn_Type()
)
cfprExtvmmEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageRn.setDescription("Cisco Firepower extvmm:EpFsmStage:rn managed object property")
_CfprExtvmmEpFsmStageDescrData_Type = SnmpAdminString
_CfprExtvmmEpFsmStageDescrData_Object = MibTableColumn
cfprExtvmmEpFsmStageDescrData = _CfprExtvmmEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1, 4),
    _CfprExtvmmEpFsmStageDescrData_Type()
)
cfprExtvmmEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageDescrData.setDescription("Cisco Firepower extvmm:EpFsmStage:descr managed object property")
_CfprExtvmmEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprExtvmmEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprExtvmmEpFsmStageLastUpdateTime = _CfprExtvmmEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1, 5),
    _CfprExtvmmEpFsmStageLastUpdateTime_Type()
)
cfprExtvmmEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageLastUpdateTime.setDescription("Cisco Firepower extvmm:EpFsmStage:lastUpdateTime managed object property")
_CfprExtvmmEpFsmStageName_Type = CfprExtvmmEpFsmStageName
_CfprExtvmmEpFsmStageName_Object = MibTableColumn
cfprExtvmmEpFsmStageName = _CfprExtvmmEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1, 6),
    _CfprExtvmmEpFsmStageName_Type()
)
cfprExtvmmEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageName.setDescription("Cisco Firepower extvmm:EpFsmStage:name managed object property")
_CfprExtvmmEpFsmStageOrder_Type = Gauge32
_CfprExtvmmEpFsmStageOrder_Object = MibTableColumn
cfprExtvmmEpFsmStageOrder = _CfprExtvmmEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1, 7),
    _CfprExtvmmEpFsmStageOrder_Type()
)
cfprExtvmmEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageOrder.setDescription("Cisco Firepower extvmm:EpFsmStage:order managed object property")
_CfprExtvmmEpFsmStageRetry_Type = Gauge32
_CfprExtvmmEpFsmStageRetry_Object = MibTableColumn
cfprExtvmmEpFsmStageRetry = _CfprExtvmmEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1, 8),
    _CfprExtvmmEpFsmStageRetry_Type()
)
cfprExtvmmEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageRetry.setDescription("Cisco Firepower extvmm:EpFsmStage:retry managed object property")
_CfprExtvmmEpFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmEpFsmStageStageStatus_Object = MibTableColumn
cfprExtvmmEpFsmStageStageStatus = _CfprExtvmmEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 3, 1, 9),
    _CfprExtvmmEpFsmStageStageStatus_Type()
)
cfprExtvmmEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmStageStageStatus.setDescription("Cisco Firepower extvmm:EpFsmStage:stageStatus managed object property")
_CfprExtvmmEpFsmTaskTable_Object = MibTable
cfprExtvmmEpFsmTaskTable = _CfprExtvmmEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 4)
)
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskTable.setDescription("Cisco Firepower extvmm:EpFsmTask managed object table")
_CfprExtvmmEpFsmTaskEntry_Object = MibTableRow
cfprExtvmmEpFsmTaskEntry = _CfprExtvmmEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 4, 1)
)
cfprExtvmmEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskEntry.setDescription("Entry for the cfprExtvmmEpFsmTaskTable table.")
_CfprExtvmmEpFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprExtvmmEpFsmTaskInstanceId_Object = MibTableColumn
cfprExtvmmEpFsmTaskInstanceId = _CfprExtvmmEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 4, 1, 1),
    _CfprExtvmmEpFsmTaskInstanceId_Type()
)
cfprExtvmmEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmEpFsmTaskDn_Type = CfprManagedObjectDn
_CfprExtvmmEpFsmTaskDn_Object = MibTableColumn
cfprExtvmmEpFsmTaskDn = _CfprExtvmmEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 4, 1, 2),
    _CfprExtvmmEpFsmTaskDn_Type()
)
cfprExtvmmEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskDn.setDescription("Cisco Firepower extvmm:EpFsmTask:dn managed object property")
_CfprExtvmmEpFsmTaskRn_Type = SnmpAdminString
_CfprExtvmmEpFsmTaskRn_Object = MibTableColumn
cfprExtvmmEpFsmTaskRn = _CfprExtvmmEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 4, 1, 3),
    _CfprExtvmmEpFsmTaskRn_Type()
)
cfprExtvmmEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskRn.setDescription("Cisco Firepower extvmm:EpFsmTask:rn managed object property")
_CfprExtvmmEpFsmTaskCompletion_Type = CfprFsmCompletion
_CfprExtvmmEpFsmTaskCompletion_Object = MibTableColumn
cfprExtvmmEpFsmTaskCompletion = _CfprExtvmmEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 4, 1, 4),
    _CfprExtvmmEpFsmTaskCompletion_Type()
)
cfprExtvmmEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskCompletion.setDescription("Cisco Firepower extvmm:EpFsmTask:completion managed object property")
_CfprExtvmmEpFsmTaskFlags_Type = CfprFsmFlags
_CfprExtvmmEpFsmTaskFlags_Object = MibTableColumn
cfprExtvmmEpFsmTaskFlags = _CfprExtvmmEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 4, 1, 5),
    _CfprExtvmmEpFsmTaskFlags_Type()
)
cfprExtvmmEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskFlags.setDescription("Cisco Firepower extvmm:EpFsmTask:flags managed object property")
_CfprExtvmmEpFsmTaskItem_Type = CfprExtvmmEpFsmTaskItem
_CfprExtvmmEpFsmTaskItem_Object = MibTableColumn
cfprExtvmmEpFsmTaskItem = _CfprExtvmmEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 4, 1, 6),
    _CfprExtvmmEpFsmTaskItem_Type()
)
cfprExtvmmEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskItem.setDescription("Cisco Firepower extvmm:EpFsmTask:item managed object property")
_CfprExtvmmEpFsmTaskSeqId_Type = Gauge32
_CfprExtvmmEpFsmTaskSeqId_Object = MibTableColumn
cfprExtvmmEpFsmTaskSeqId = _CfprExtvmmEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 4, 1, 7),
    _CfprExtvmmEpFsmTaskSeqId_Type()
)
cfprExtvmmEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmEpFsmTaskSeqId.setDescription("Cisco Firepower extvmm:EpFsmTask:seqId managed object property")
_CfprExtvmmFNDReferenceTable_Object = MibTable
cfprExtvmmFNDReferenceTable = _CfprExtvmmFNDReferenceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5)
)
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceTable.setDescription("Cisco Firepower extvmm:FNDReference managed object table")
_CfprExtvmmFNDReferenceEntry_Object = MibTableRow
cfprExtvmmFNDReferenceEntry = _CfprExtvmmFNDReferenceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1)
)
cfprExtvmmFNDReferenceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmFNDReferenceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceEntry.setDescription("Entry for the cfprExtvmmFNDReferenceTable table.")
_CfprExtvmmFNDReferenceInstanceId_Type = CfprManagedObjectId
_CfprExtvmmFNDReferenceInstanceId_Object = MibTableColumn
cfprExtvmmFNDReferenceInstanceId = _CfprExtvmmFNDReferenceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 1),
    _CfprExtvmmFNDReferenceInstanceId_Type()
)
cfprExtvmmFNDReferenceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmFNDReferenceDn_Type = CfprManagedObjectDn
_CfprExtvmmFNDReferenceDn_Object = MibTableColumn
cfprExtvmmFNDReferenceDn = _CfprExtvmmFNDReferenceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 2),
    _CfprExtvmmFNDReferenceDn_Type()
)
cfprExtvmmFNDReferenceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceDn.setDescription("Cisco Firepower extvmm:FNDReference:dn managed object property")
_CfprExtvmmFNDReferenceRn_Type = SnmpAdminString
_CfprExtvmmFNDReferenceRn_Object = MibTableColumn
cfprExtvmmFNDReferenceRn = _CfprExtvmmFNDReferenceRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 3),
    _CfprExtvmmFNDReferenceRn_Type()
)
cfprExtvmmFNDReferenceRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceRn.setDescription("Cisco Firepower extvmm:FNDReference:rn managed object property")
_CfprExtvmmFNDReferenceDescr_Type = SnmpAdminString
_CfprExtvmmFNDReferenceDescr_Object = MibTableColumn
cfprExtvmmFNDReferenceDescr = _CfprExtvmmFNDReferenceDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 4),
    _CfprExtvmmFNDReferenceDescr_Type()
)
cfprExtvmmFNDReferenceDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceDescr.setDescription("Cisco Firepower extvmm:FNDReference:descr managed object property")
_CfprExtvmmFNDReferenceFnDefName_Type = SnmpAdminString
_CfprExtvmmFNDReferenceFnDefName_Object = MibTableColumn
cfprExtvmmFNDReferenceFnDefName = _CfprExtvmmFNDReferenceFnDefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 5),
    _CfprExtvmmFNDReferenceFnDefName_Type()
)
cfprExtvmmFNDReferenceFnDefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceFnDefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceFnDefName.setDescription("Cisco Firepower extvmm:FNDReference:fnDefName managed object property")
_CfprExtvmmFNDReferenceIntId_Type = SnmpAdminString
_CfprExtvmmFNDReferenceIntId_Object = MibTableColumn
cfprExtvmmFNDReferenceIntId = _CfprExtvmmFNDReferenceIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 6),
    _CfprExtvmmFNDReferenceIntId_Type()
)
cfprExtvmmFNDReferenceIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceIntId.setDescription("Cisco Firepower extvmm:FNDReference:intId managed object property")
_CfprExtvmmFNDReferenceName_Type = SnmpAdminString
_CfprExtvmmFNDReferenceName_Object = MibTableColumn
cfprExtvmmFNDReferenceName = _CfprExtvmmFNDReferenceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 7),
    _CfprExtvmmFNDReferenceName_Type()
)
cfprExtvmmFNDReferenceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceName.setDescription("Cisco Firepower extvmm:FNDReference:name managed object property")
_CfprExtvmmFNDReferenceOperFnDefName_Type = SnmpAdminString
_CfprExtvmmFNDReferenceOperFnDefName_Object = MibTableColumn
cfprExtvmmFNDReferenceOperFnDefName = _CfprExtvmmFNDReferenceOperFnDefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 8),
    _CfprExtvmmFNDReferenceOperFnDefName_Type()
)
cfprExtvmmFNDReferenceOperFnDefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceOperFnDefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferenceOperFnDefName.setDescription("Cisco Firepower extvmm:FNDReference:operFnDefName managed object property")
_CfprExtvmmFNDReferencePolicyLevel_Type = Gauge32
_CfprExtvmmFNDReferencePolicyLevel_Object = MibTableColumn
cfprExtvmmFNDReferencePolicyLevel = _CfprExtvmmFNDReferencePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 9),
    _CfprExtvmmFNDReferencePolicyLevel_Type()
)
cfprExtvmmFNDReferencePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferencePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferencePolicyLevel.setDescription("Cisco Firepower extvmm:FNDReference:policyLevel managed object property")
_CfprExtvmmFNDReferencePolicyOwner_Type = CfprPolicyPolicyOwner
_CfprExtvmmFNDReferencePolicyOwner_Object = MibTableColumn
cfprExtvmmFNDReferencePolicyOwner = _CfprExtvmmFNDReferencePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 5, 1, 10),
    _CfprExtvmmFNDReferencePolicyOwner_Type()
)
cfprExtvmmFNDReferencePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferencePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFNDReferencePolicyOwner.setDescription("Cisco Firepower extvmm:FNDReference:policyOwner managed object property")
_CfprExtvmmFabricNetworkTable_Object = MibTable
cfprExtvmmFabricNetworkTable = _CfprExtvmmFabricNetworkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6)
)
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkTable.setDescription("Cisco Firepower extvmm:FabricNetwork managed object table")
_CfprExtvmmFabricNetworkEntry_Object = MibTableRow
cfprExtvmmFabricNetworkEntry = _CfprExtvmmFabricNetworkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1)
)
cfprExtvmmFabricNetworkEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmFabricNetworkInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkEntry.setDescription("Entry for the cfprExtvmmFabricNetworkTable table.")
_CfprExtvmmFabricNetworkInstanceId_Type = CfprManagedObjectId
_CfprExtvmmFabricNetworkInstanceId_Object = MibTableColumn
cfprExtvmmFabricNetworkInstanceId = _CfprExtvmmFabricNetworkInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 1),
    _CfprExtvmmFabricNetworkInstanceId_Type()
)
cfprExtvmmFabricNetworkInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmFabricNetworkDn_Type = CfprManagedObjectDn
_CfprExtvmmFabricNetworkDn_Object = MibTableColumn
cfprExtvmmFabricNetworkDn = _CfprExtvmmFabricNetworkDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 2),
    _CfprExtvmmFabricNetworkDn_Type()
)
cfprExtvmmFabricNetworkDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDn.setDescription("Cisco Firepower extvmm:FabricNetwork:dn managed object property")
_CfprExtvmmFabricNetworkRn_Type = SnmpAdminString
_CfprExtvmmFabricNetworkRn_Object = MibTableColumn
cfprExtvmmFabricNetworkRn = _CfprExtvmmFabricNetworkRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 3),
    _CfprExtvmmFabricNetworkRn_Type()
)
cfprExtvmmFabricNetworkRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkRn.setDescription("Cisco Firepower extvmm:FabricNetwork:rn managed object property")
_CfprExtvmmFabricNetworkDescr_Type = SnmpAdminString
_CfprExtvmmFabricNetworkDescr_Object = MibTableColumn
cfprExtvmmFabricNetworkDescr = _CfprExtvmmFabricNetworkDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 4),
    _CfprExtvmmFabricNetworkDescr_Type()
)
cfprExtvmmFabricNetworkDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDescr.setDescription("Cisco Firepower extvmm:FabricNetwork:descr managed object property")
_CfprExtvmmFabricNetworkGuid_Type = SnmpAdminString
_CfprExtvmmFabricNetworkGuid_Object = MibTableColumn
cfprExtvmmFabricNetworkGuid = _CfprExtvmmFabricNetworkGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 5),
    _CfprExtvmmFabricNetworkGuid_Type()
)
cfprExtvmmFabricNetworkGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkGuid.setDescription("Cisco Firepower extvmm:FabricNetwork:guid managed object property")
_CfprExtvmmFabricNetworkIntId_Type = SnmpAdminString
_CfprExtvmmFabricNetworkIntId_Object = MibTableColumn
cfprExtvmmFabricNetworkIntId = _CfprExtvmmFabricNetworkIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 6),
    _CfprExtvmmFabricNetworkIntId_Type()
)
cfprExtvmmFabricNetworkIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkIntId.setDescription("Cisco Firepower extvmm:FabricNetwork:intId managed object property")
_CfprExtvmmFabricNetworkName_Type = SnmpAdminString
_CfprExtvmmFabricNetworkName_Object = MibTableColumn
cfprExtvmmFabricNetworkName = _CfprExtvmmFabricNetworkName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 7),
    _CfprExtvmmFabricNetworkName_Type()
)
cfprExtvmmFabricNetworkName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkName.setDescription("Cisco Firepower extvmm:FabricNetwork:name managed object property")
_CfprExtvmmFabricNetworkNetworkType_Type = CfprExtvmmFabricNetworkType
_CfprExtvmmFabricNetworkNetworkType_Object = MibTableColumn
cfprExtvmmFabricNetworkNetworkType = _CfprExtvmmFabricNetworkNetworkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 8),
    _CfprExtvmmFabricNetworkNetworkType_Type()
)
cfprExtvmmFabricNetworkNetworkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkNetworkType.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkNetworkType.setDescription("Cisco Firepower extvmm:FabricNetwork:networkType managed object property")
_CfprExtvmmFabricNetworkPolicyLevel_Type = Gauge32
_CfprExtvmmFabricNetworkPolicyLevel_Object = MibTableColumn
cfprExtvmmFabricNetworkPolicyLevel = _CfprExtvmmFabricNetworkPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 9),
    _CfprExtvmmFabricNetworkPolicyLevel_Type()
)
cfprExtvmmFabricNetworkPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkPolicyLevel.setDescription("Cisco Firepower extvmm:FabricNetwork:policyLevel managed object property")
_CfprExtvmmFabricNetworkPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprExtvmmFabricNetworkPolicyOwner_Object = MibTableColumn
cfprExtvmmFabricNetworkPolicyOwner = _CfprExtvmmFabricNetworkPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 10),
    _CfprExtvmmFabricNetworkPolicyOwner_Type()
)
cfprExtvmmFabricNetworkPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkPolicyOwner.setDescription("Cisco Firepower extvmm:FabricNetwork:policyOwner managed object property")
_CfprExtvmmFabricNetworkRefOperState_Type = CfprExtvmmRefOperState
_CfprExtvmmFabricNetworkRefOperState_Object = MibTableColumn
cfprExtvmmFabricNetworkRefOperState = _CfprExtvmmFabricNetworkRefOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 6, 1, 11),
    _CfprExtvmmFabricNetworkRefOperState_Type()
)
cfprExtvmmFabricNetworkRefOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkRefOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkRefOperState.setDescription("Cisco Firepower extvmm:FabricNetwork:refOperState managed object property")
_CfprExtvmmFabricNetworkDefinitionTable_Object = MibTable
cfprExtvmmFabricNetworkDefinitionTable = _CfprExtvmmFabricNetworkDefinitionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7)
)
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionTable.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition managed object table")
_CfprExtvmmFabricNetworkDefinitionEntry_Object = MibTableRow
cfprExtvmmFabricNetworkDefinitionEntry = _CfprExtvmmFabricNetworkDefinitionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1)
)
cfprExtvmmFabricNetworkDefinitionEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmFabricNetworkDefinitionInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionEntry.setDescription("Entry for the cfprExtvmmFabricNetworkDefinitionTable table.")
_CfprExtvmmFabricNetworkDefinitionInstanceId_Type = CfprManagedObjectId
_CfprExtvmmFabricNetworkDefinitionInstanceId_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionInstanceId = _CfprExtvmmFabricNetworkDefinitionInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 1),
    _CfprExtvmmFabricNetworkDefinitionInstanceId_Type()
)
cfprExtvmmFabricNetworkDefinitionInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmFabricNetworkDefinitionDn_Type = CfprManagedObjectDn
_CfprExtvmmFabricNetworkDefinitionDn_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionDn = _CfprExtvmmFabricNetworkDefinitionDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 2),
    _CfprExtvmmFabricNetworkDefinitionDn_Type()
)
cfprExtvmmFabricNetworkDefinitionDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionDn.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:dn managed object property")
_CfprExtvmmFabricNetworkDefinitionRn_Type = SnmpAdminString
_CfprExtvmmFabricNetworkDefinitionRn_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionRn = _CfprExtvmmFabricNetworkDefinitionRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 3),
    _CfprExtvmmFabricNetworkDefinitionRn_Type()
)
cfprExtvmmFabricNetworkDefinitionRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionRn.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:rn managed object property")
_CfprExtvmmFabricNetworkDefinitionAllowedVnicType_Type = CfprExtvmmVnicType
_CfprExtvmmFabricNetworkDefinitionAllowedVnicType_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionAllowedVnicType = _CfprExtvmmFabricNetworkDefinitionAllowedVnicType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 4),
    _CfprExtvmmFabricNetworkDefinitionAllowedVnicType_Type()
)
cfprExtvmmFabricNetworkDefinitionAllowedVnicType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionAllowedVnicType.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionAllowedVnicType.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:allowedVnicType managed object property")
_CfprExtvmmFabricNetworkDefinitionDescr_Type = SnmpAdminString
_CfprExtvmmFabricNetworkDefinitionDescr_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionDescr = _CfprExtvmmFabricNetworkDefinitionDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 5),
    _CfprExtvmmFabricNetworkDefinitionDescr_Type()
)
cfprExtvmmFabricNetworkDefinitionDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionDescr.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:descr managed object property")
_CfprExtvmmFabricNetworkDefinitionGuid_Type = SnmpAdminString
_CfprExtvmmFabricNetworkDefinitionGuid_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionGuid = _CfprExtvmmFabricNetworkDefinitionGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 6),
    _CfprExtvmmFabricNetworkDefinitionGuid_Type()
)
cfprExtvmmFabricNetworkDefinitionGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionGuid.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:guid managed object property")
_CfprExtvmmFabricNetworkDefinitionIntId_Type = SnmpAdminString
_CfprExtvmmFabricNetworkDefinitionIntId_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionIntId = _CfprExtvmmFabricNetworkDefinitionIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 7),
    _CfprExtvmmFabricNetworkDefinitionIntId_Type()
)
cfprExtvmmFabricNetworkDefinitionIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionIntId.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:intId managed object property")
_CfprExtvmmFabricNetworkDefinitionName_Type = SnmpAdminString
_CfprExtvmmFabricNetworkDefinitionName_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionName = _CfprExtvmmFabricNetworkDefinitionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 8),
    _CfprExtvmmFabricNetworkDefinitionName_Type()
)
cfprExtvmmFabricNetworkDefinitionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionName.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:name managed object property")
_CfprExtvmmFabricNetworkDefinitionPolicyLevel_Type = Gauge32
_CfprExtvmmFabricNetworkDefinitionPolicyLevel_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionPolicyLevel = _CfprExtvmmFabricNetworkDefinitionPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 9),
    _CfprExtvmmFabricNetworkDefinitionPolicyLevel_Type()
)
cfprExtvmmFabricNetworkDefinitionPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionPolicyLevel.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:policyLevel managed object property")
_CfprExtvmmFabricNetworkDefinitionPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprExtvmmFabricNetworkDefinitionPolicyOwner_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionPolicyOwner = _CfprExtvmmFabricNetworkDefinitionPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 10),
    _CfprExtvmmFabricNetworkDefinitionPolicyOwner_Type()
)
cfprExtvmmFabricNetworkDefinitionPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionPolicyOwner.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:policyOwner managed object property")
_CfprExtvmmFabricNetworkDefinitionPrimaryVlanId_Type = Gauge32
_CfprExtvmmFabricNetworkDefinitionPrimaryVlanId_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionPrimaryVlanId = _CfprExtvmmFabricNetworkDefinitionPrimaryVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 11),
    _CfprExtvmmFabricNetworkDefinitionPrimaryVlanId_Type()
)
cfprExtvmmFabricNetworkDefinitionPrimaryVlanId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionPrimaryVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionPrimaryVlanId.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:primaryVlanId managed object property")
_CfprExtvmmFabricNetworkDefinitionRefOperState_Type = CfprExtvmmRefOperState
_CfprExtvmmFabricNetworkDefinitionRefOperState_Object = MibTableColumn
cfprExtvmmFabricNetworkDefinitionRefOperState = _CfprExtvmmFabricNetworkDefinitionRefOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 7, 1, 12),
    _CfprExtvmmFabricNetworkDefinitionRefOperState_Type()
)
cfprExtvmmFabricNetworkDefinitionRefOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionRefOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmFabricNetworkDefinitionRefOperState.setDescription("Cisco Firepower extvmm:FabricNetworkDefinition:refOperState managed object property")
_CfprExtvmmKeyInstTable_Object = MibTable
cfprExtvmmKeyInstTable = _CfprExtvmmKeyInstTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 8)
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstTable.setDescription("Cisco Firepower extvmm:KeyInst managed object table")
_CfprExtvmmKeyInstEntry_Object = MibTableRow
cfprExtvmmKeyInstEntry = _CfprExtvmmKeyInstEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 8, 1)
)
cfprExtvmmKeyInstEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmKeyInstInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstEntry.setDescription("Entry for the cfprExtvmmKeyInstTable table.")
_CfprExtvmmKeyInstInstanceId_Type = CfprManagedObjectId
_CfprExtvmmKeyInstInstanceId_Object = MibTableColumn
cfprExtvmmKeyInstInstanceId = _CfprExtvmmKeyInstInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 8, 1, 1),
    _CfprExtvmmKeyInstInstanceId_Type()
)
cfprExtvmmKeyInstInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmKeyInstDn_Type = CfprManagedObjectDn
_CfprExtvmmKeyInstDn_Object = MibTableColumn
cfprExtvmmKeyInstDn = _CfprExtvmmKeyInstDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 8, 1, 2),
    _CfprExtvmmKeyInstDn_Type()
)
cfprExtvmmKeyInstDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstDn.setDescription("Cisco Firepower extvmm:KeyInst:dn managed object property")
_CfprExtvmmKeyInstRn_Type = SnmpAdminString
_CfprExtvmmKeyInstRn_Object = MibTableColumn
cfprExtvmmKeyInstRn = _CfprExtvmmKeyInstRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 8, 1, 3),
    _CfprExtvmmKeyInstRn_Type()
)
cfprExtvmmKeyInstRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstRn.setDescription("Cisco Firepower extvmm:KeyInst:rn managed object property")
_CfprExtvmmKeyInstInst_Type = Gauge32
_CfprExtvmmKeyInstInst_Object = MibTableColumn
cfprExtvmmKeyInstInst = _CfprExtvmmKeyInstInst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 8, 1, 4),
    _CfprExtvmmKeyInstInst_Type()
)
cfprExtvmmKeyInstInst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstInst.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstInst.setDescription("Cisco Firepower extvmm:KeyInst:inst managed object property")
_CfprExtvmmKeyInstKey_Type = SnmpAdminString
_CfprExtvmmKeyInstKey_Object = MibTableColumn
cfprExtvmmKeyInstKey = _CfprExtvmmKeyInstKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 8, 1, 5),
    _CfprExtvmmKeyInstKey_Type()
)
cfprExtvmmKeyInstKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyInstKey.setDescription("Cisco Firepower extvmm:KeyInst:key managed object property")
_CfprExtvmmKeyRingTable_Object = MibTable
cfprExtvmmKeyRingTable = _CfprExtvmmKeyRingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 9)
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingTable.setDescription("Cisco Firepower extvmm:KeyRing managed object table")
_CfprExtvmmKeyRingEntry_Object = MibTableRow
cfprExtvmmKeyRingEntry = _CfprExtvmmKeyRingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 9, 1)
)
cfprExtvmmKeyRingEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmKeyRingInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingEntry.setDescription("Entry for the cfprExtvmmKeyRingTable table.")
_CfprExtvmmKeyRingInstanceId_Type = CfprManagedObjectId
_CfprExtvmmKeyRingInstanceId_Object = MibTableColumn
cfprExtvmmKeyRingInstanceId = _CfprExtvmmKeyRingInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 9, 1, 1),
    _CfprExtvmmKeyRingInstanceId_Type()
)
cfprExtvmmKeyRingInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmKeyRingDn_Type = CfprManagedObjectDn
_CfprExtvmmKeyRingDn_Object = MibTableColumn
cfprExtvmmKeyRingDn = _CfprExtvmmKeyRingDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 9, 1, 2),
    _CfprExtvmmKeyRingDn_Type()
)
cfprExtvmmKeyRingDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingDn.setDescription("Cisco Firepower extvmm:KeyRing:dn managed object property")
_CfprExtvmmKeyRingRn_Type = SnmpAdminString
_CfprExtvmmKeyRingRn_Object = MibTableColumn
cfprExtvmmKeyRingRn = _CfprExtvmmKeyRingRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 9, 1, 3),
    _CfprExtvmmKeyRingRn_Type()
)
cfprExtvmmKeyRingRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingRn.setDescription("Cisco Firepower extvmm:KeyRing:rn managed object property")
_CfprExtvmmKeyRingCertFile_Type = SnmpAdminString
_CfprExtvmmKeyRingCertFile_Object = MibTableColumn
cfprExtvmmKeyRingCertFile = _CfprExtvmmKeyRingCertFile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 9, 1, 4),
    _CfprExtvmmKeyRingCertFile_Type()
)
cfprExtvmmKeyRingCertFile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingCertFile.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingCertFile.setDescription("Cisco Firepower extvmm:KeyRing:certFile managed object property")
_CfprExtvmmKeyRingLocation_Type = CfprCommFilePathProtocol
_CfprExtvmmKeyRingLocation_Object = MibTableColumn
cfprExtvmmKeyRingLocation = _CfprExtvmmKeyRingLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 9, 1, 5),
    _CfprExtvmmKeyRingLocation_Type()
)
cfprExtvmmKeyRingLocation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingLocation.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingLocation.setDescription("Cisco Firepower extvmm:KeyRing:location managed object property")
_CfprExtvmmKeyRingName_Type = SnmpAdminString
_CfprExtvmmKeyRingName_Object = MibTableColumn
cfprExtvmmKeyRingName = _CfprExtvmmKeyRingName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 9, 1, 6),
    _CfprExtvmmKeyRingName_Type()
)
cfprExtvmmKeyRingName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingName.setDescription("Cisco Firepower extvmm:KeyRing:name managed object property")
_CfprExtvmmKeyRingPath_Type = SnmpAdminString
_CfprExtvmmKeyRingPath_Object = MibTableColumn
cfprExtvmmKeyRingPath = _CfprExtvmmKeyRingPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 9, 1, 7),
    _CfprExtvmmKeyRingPath_Type()
)
cfprExtvmmKeyRingPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingPath.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyRingPath.setDescription("Cisco Firepower extvmm:KeyRing:path managed object property")
_CfprExtvmmKeyStoreTable_Object = MibTable
cfprExtvmmKeyStoreTable = _CfprExtvmmKeyStoreTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10)
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreTable.setDescription("Cisco Firepower extvmm:KeyStore managed object table")
_CfprExtvmmKeyStoreEntry_Object = MibTableRow
cfprExtvmmKeyStoreEntry = _CfprExtvmmKeyStoreEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1)
)
cfprExtvmmKeyStoreEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmKeyStoreInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreEntry.setDescription("Entry for the cfprExtvmmKeyStoreTable table.")
_CfprExtvmmKeyStoreInstanceId_Type = CfprManagedObjectId
_CfprExtvmmKeyStoreInstanceId_Object = MibTableColumn
cfprExtvmmKeyStoreInstanceId = _CfprExtvmmKeyStoreInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 1),
    _CfprExtvmmKeyStoreInstanceId_Type()
)
cfprExtvmmKeyStoreInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmKeyStoreDn_Type = CfprManagedObjectDn
_CfprExtvmmKeyStoreDn_Object = MibTableColumn
cfprExtvmmKeyStoreDn = _CfprExtvmmKeyStoreDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 2),
    _CfprExtvmmKeyStoreDn_Type()
)
cfprExtvmmKeyStoreDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreDn.setDescription("Cisco Firepower extvmm:KeyStore:dn managed object property")
_CfprExtvmmKeyStoreRn_Type = SnmpAdminString
_CfprExtvmmKeyStoreRn_Object = MibTableColumn
cfprExtvmmKeyStoreRn = _CfprExtvmmKeyStoreRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 3),
    _CfprExtvmmKeyStoreRn_Type()
)
cfprExtvmmKeyStoreRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreRn.setDescription("Cisco Firepower extvmm:KeyStore:rn managed object property")
_CfprExtvmmKeyStoreFsmDescr_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmDescr_Object = MibTableColumn
cfprExtvmmKeyStoreFsmDescr = _CfprExtvmmKeyStoreFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 4),
    _CfprExtvmmKeyStoreFsmDescr_Type()
)
cfprExtvmmKeyStoreFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmDescr.setDescription("Cisco Firepower extvmm:KeyStore:fsmDescr managed object property")
_CfprExtvmmKeyStoreFsmPrev_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmPrev_Object = MibTableColumn
cfprExtvmmKeyStoreFsmPrev = _CfprExtvmmKeyStoreFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 5),
    _CfprExtvmmKeyStoreFsmPrev_Type()
)
cfprExtvmmKeyStoreFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmPrev.setDescription("Cisco Firepower extvmm:KeyStore:fsmPrev managed object property")
_CfprExtvmmKeyStoreFsmProgr_Type = Gauge32
_CfprExtvmmKeyStoreFsmProgr_Object = MibTableColumn
cfprExtvmmKeyStoreFsmProgr = _CfprExtvmmKeyStoreFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 6),
    _CfprExtvmmKeyStoreFsmProgr_Type()
)
cfprExtvmmKeyStoreFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmProgr.setDescription("Cisco Firepower extvmm:KeyStore:fsmProgr managed object property")
_CfprExtvmmKeyStoreFsmRmtInvErrCode_Type = Gauge32
_CfprExtvmmKeyStoreFsmRmtInvErrCode_Object = MibTableColumn
cfprExtvmmKeyStoreFsmRmtInvErrCode = _CfprExtvmmKeyStoreFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 7),
    _CfprExtvmmKeyStoreFsmRmtInvErrCode_Type()
)
cfprExtvmmKeyStoreFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtInvErrCode.setDescription("Cisco Firepower extvmm:KeyStore:fsmRmtInvErrCode managed object property")
_CfprExtvmmKeyStoreFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmRmtInvErrDescr_Object = MibTableColumn
cfprExtvmmKeyStoreFsmRmtInvErrDescr = _CfprExtvmmKeyStoreFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 8),
    _CfprExtvmmKeyStoreFsmRmtInvErrDescr_Type()
)
cfprExtvmmKeyStoreFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtInvErrDescr.setDescription("Cisco Firepower extvmm:KeyStore:fsmRmtInvErrDescr managed object property")
_CfprExtvmmKeyStoreFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmKeyStoreFsmRmtInvRslt_Object = MibTableColumn
cfprExtvmmKeyStoreFsmRmtInvRslt = _CfprExtvmmKeyStoreFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 9),
    _CfprExtvmmKeyStoreFsmRmtInvRslt_Type()
)
cfprExtvmmKeyStoreFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtInvRslt.setDescription("Cisco Firepower extvmm:KeyStore:fsmRmtInvRslt managed object property")
_CfprExtvmmKeyStoreFsmStageDescr_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmStageDescr_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageDescr = _CfprExtvmmKeyStoreFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 10),
    _CfprExtvmmKeyStoreFsmStageDescr_Type()
)
cfprExtvmmKeyStoreFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageDescr.setDescription("Cisco Firepower extvmm:KeyStore:fsmStageDescr managed object property")
_CfprExtvmmKeyStoreFsmStamp_Type = DateAndTime
_CfprExtvmmKeyStoreFsmStamp_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStamp = _CfprExtvmmKeyStoreFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 11),
    _CfprExtvmmKeyStoreFsmStamp_Type()
)
cfprExtvmmKeyStoreFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStamp.setDescription("Cisco Firepower extvmm:KeyStore:fsmStamp managed object property")
_CfprExtvmmKeyStoreFsmStatus_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmStatus_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStatus = _CfprExtvmmKeyStoreFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 12),
    _CfprExtvmmKeyStoreFsmStatus_Type()
)
cfprExtvmmKeyStoreFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStatus.setDescription("Cisco Firepower extvmm:KeyStore:fsmStatus managed object property")
_CfprExtvmmKeyStoreFsmTry_Type = Gauge32
_CfprExtvmmKeyStoreFsmTry_Object = MibTableColumn
cfprExtvmmKeyStoreFsmTry = _CfprExtvmmKeyStoreFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 10, 1, 13),
    _CfprExtvmmKeyStoreFsmTry_Type()
)
cfprExtvmmKeyStoreFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTry.setDescription("Cisco Firepower extvmm:KeyStore:fsmTry managed object property")
_CfprExtvmmKeyStoreFsmTable_Object = MibTable
cfprExtvmmKeyStoreFsmTable = _CfprExtvmmKeyStoreFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11)
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTable.setDescription("Cisco Firepower extvmm:KeyStoreFsm managed object table")
_CfprExtvmmKeyStoreFsmEntry_Object = MibTableRow
cfprExtvmmKeyStoreFsmEntry = _CfprExtvmmKeyStoreFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1)
)
cfprExtvmmKeyStoreFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmKeyStoreFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmEntry.setDescription("Entry for the cfprExtvmmKeyStoreFsmTable table.")
_CfprExtvmmKeyStoreFsmInstanceId_Type = CfprManagedObjectId
_CfprExtvmmKeyStoreFsmInstanceId_Object = MibTableColumn
cfprExtvmmKeyStoreFsmInstanceId = _CfprExtvmmKeyStoreFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 1),
    _CfprExtvmmKeyStoreFsmInstanceId_Type()
)
cfprExtvmmKeyStoreFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmKeyStoreFsmDn_Type = CfprManagedObjectDn
_CfprExtvmmKeyStoreFsmDn_Object = MibTableColumn
cfprExtvmmKeyStoreFsmDn = _CfprExtvmmKeyStoreFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 2),
    _CfprExtvmmKeyStoreFsmDn_Type()
)
cfprExtvmmKeyStoreFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmDn.setDescription("Cisco Firepower extvmm:KeyStoreFsm:dn managed object property")
_CfprExtvmmKeyStoreFsmRn_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmRn_Object = MibTableColumn
cfprExtvmmKeyStoreFsmRn = _CfprExtvmmKeyStoreFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 3),
    _CfprExtvmmKeyStoreFsmRn_Type()
)
cfprExtvmmKeyStoreFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRn.setDescription("Cisco Firepower extvmm:KeyStoreFsm:rn managed object property")
_CfprExtvmmKeyStoreFsmCompletionTime_Type = DateAndTime
_CfprExtvmmKeyStoreFsmCompletionTime_Object = MibTableColumn
cfprExtvmmKeyStoreFsmCompletionTime = _CfprExtvmmKeyStoreFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 4),
    _CfprExtvmmKeyStoreFsmCompletionTime_Type()
)
cfprExtvmmKeyStoreFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmCompletionTime.setDescription("Cisco Firepower extvmm:KeyStoreFsm:completionTime managed object property")
_CfprExtvmmKeyStoreFsmCurrentFsm_Type = CfprExtvmmKeyStoreFsmCurrentFsm
_CfprExtvmmKeyStoreFsmCurrentFsm_Object = MibTableColumn
cfprExtvmmKeyStoreFsmCurrentFsm = _CfprExtvmmKeyStoreFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 5),
    _CfprExtvmmKeyStoreFsmCurrentFsm_Type()
)
cfprExtvmmKeyStoreFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmCurrentFsm.setDescription("Cisco Firepower extvmm:KeyStoreFsm:currentFsm managed object property")
_CfprExtvmmKeyStoreFsmDescrData_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmDescrData_Object = MibTableColumn
cfprExtvmmKeyStoreFsmDescrData = _CfprExtvmmKeyStoreFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 6),
    _CfprExtvmmKeyStoreFsmDescrData_Type()
)
cfprExtvmmKeyStoreFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmDescrData.setDescription("Cisco Firepower extvmm:KeyStoreFsm:descr managed object property")
_CfprExtvmmKeyStoreFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmKeyStoreFsmFsmStatus_Object = MibTableColumn
cfprExtvmmKeyStoreFsmFsmStatus = _CfprExtvmmKeyStoreFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 7),
    _CfprExtvmmKeyStoreFsmFsmStatus_Type()
)
cfprExtvmmKeyStoreFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmFsmStatus.setDescription("Cisco Firepower extvmm:KeyStoreFsm:fsmStatus managed object property")
_CfprExtvmmKeyStoreFsmProgress_Type = Gauge32
_CfprExtvmmKeyStoreFsmProgress_Object = MibTableColumn
cfprExtvmmKeyStoreFsmProgress = _CfprExtvmmKeyStoreFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 8),
    _CfprExtvmmKeyStoreFsmProgress_Type()
)
cfprExtvmmKeyStoreFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmProgress.setDescription("Cisco Firepower extvmm:KeyStoreFsm:progress managed object property")
_CfprExtvmmKeyStoreFsmRmtErrCode_Type = Gauge32
_CfprExtvmmKeyStoreFsmRmtErrCode_Object = MibTableColumn
cfprExtvmmKeyStoreFsmRmtErrCode = _CfprExtvmmKeyStoreFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 9),
    _CfprExtvmmKeyStoreFsmRmtErrCode_Type()
)
cfprExtvmmKeyStoreFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtErrCode.setDescription("Cisco Firepower extvmm:KeyStoreFsm:rmtErrCode managed object property")
_CfprExtvmmKeyStoreFsmRmtErrDescr_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmRmtErrDescr_Object = MibTableColumn
cfprExtvmmKeyStoreFsmRmtErrDescr = _CfprExtvmmKeyStoreFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 10),
    _CfprExtvmmKeyStoreFsmRmtErrDescr_Type()
)
cfprExtvmmKeyStoreFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtErrDescr.setDescription("Cisco Firepower extvmm:KeyStoreFsm:rmtErrDescr managed object property")
_CfprExtvmmKeyStoreFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmKeyStoreFsmRmtRslt_Object = MibTableColumn
cfprExtvmmKeyStoreFsmRmtRslt = _CfprExtvmmKeyStoreFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 11, 1, 11),
    _CfprExtvmmKeyStoreFsmRmtRslt_Type()
)
cfprExtvmmKeyStoreFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmRmtRslt.setDescription("Cisco Firepower extvmm:KeyStoreFsm:rmtRslt managed object property")
_CfprExtvmmKeyStoreFsmStageTable_Object = MibTable
cfprExtvmmKeyStoreFsmStageTable = _CfprExtvmmKeyStoreFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12)
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageTable.setDescription("Cisco Firepower extvmm:KeyStoreFsmStage managed object table")
_CfprExtvmmKeyStoreFsmStageEntry_Object = MibTableRow
cfprExtvmmKeyStoreFsmStageEntry = _CfprExtvmmKeyStoreFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1)
)
cfprExtvmmKeyStoreFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmKeyStoreFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageEntry.setDescription("Entry for the cfprExtvmmKeyStoreFsmStageTable table.")
_CfprExtvmmKeyStoreFsmStageInstanceId_Type = CfprManagedObjectId
_CfprExtvmmKeyStoreFsmStageInstanceId_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageInstanceId = _CfprExtvmmKeyStoreFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1, 1),
    _CfprExtvmmKeyStoreFsmStageInstanceId_Type()
)
cfprExtvmmKeyStoreFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmKeyStoreFsmStageDn_Type = CfprManagedObjectDn
_CfprExtvmmKeyStoreFsmStageDn_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageDn = _CfprExtvmmKeyStoreFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1, 2),
    _CfprExtvmmKeyStoreFsmStageDn_Type()
)
cfprExtvmmKeyStoreFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageDn.setDescription("Cisco Firepower extvmm:KeyStoreFsmStage:dn managed object property")
_CfprExtvmmKeyStoreFsmStageRn_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmStageRn_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageRn = _CfprExtvmmKeyStoreFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1, 3),
    _CfprExtvmmKeyStoreFsmStageRn_Type()
)
cfprExtvmmKeyStoreFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageRn.setDescription("Cisco Firepower extvmm:KeyStoreFsmStage:rn managed object property")
_CfprExtvmmKeyStoreFsmStageDescrData_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmStageDescrData_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageDescrData = _CfprExtvmmKeyStoreFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1, 4),
    _CfprExtvmmKeyStoreFsmStageDescrData_Type()
)
cfprExtvmmKeyStoreFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageDescrData.setDescription("Cisco Firepower extvmm:KeyStoreFsmStage:descr managed object property")
_CfprExtvmmKeyStoreFsmStageLastUpdateTime_Type = DateAndTime
_CfprExtvmmKeyStoreFsmStageLastUpdateTime_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageLastUpdateTime = _CfprExtvmmKeyStoreFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1, 5),
    _CfprExtvmmKeyStoreFsmStageLastUpdateTime_Type()
)
cfprExtvmmKeyStoreFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageLastUpdateTime.setDescription("Cisco Firepower extvmm:KeyStoreFsmStage:lastUpdateTime managed object property")
_CfprExtvmmKeyStoreFsmStageName_Type = CfprExtvmmKeyStoreFsmStageName
_CfprExtvmmKeyStoreFsmStageName_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageName = _CfprExtvmmKeyStoreFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1, 6),
    _CfprExtvmmKeyStoreFsmStageName_Type()
)
cfprExtvmmKeyStoreFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageName.setDescription("Cisco Firepower extvmm:KeyStoreFsmStage:name managed object property")
_CfprExtvmmKeyStoreFsmStageOrder_Type = Gauge32
_CfprExtvmmKeyStoreFsmStageOrder_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageOrder = _CfprExtvmmKeyStoreFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1, 7),
    _CfprExtvmmKeyStoreFsmStageOrder_Type()
)
cfprExtvmmKeyStoreFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageOrder.setDescription("Cisco Firepower extvmm:KeyStoreFsmStage:order managed object property")
_CfprExtvmmKeyStoreFsmStageRetry_Type = Gauge32
_CfprExtvmmKeyStoreFsmStageRetry_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageRetry = _CfprExtvmmKeyStoreFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1, 8),
    _CfprExtvmmKeyStoreFsmStageRetry_Type()
)
cfprExtvmmKeyStoreFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageRetry.setDescription("Cisco Firepower extvmm:KeyStoreFsmStage:retry managed object property")
_CfprExtvmmKeyStoreFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmKeyStoreFsmStageStageStatus_Object = MibTableColumn
cfprExtvmmKeyStoreFsmStageStageStatus = _CfprExtvmmKeyStoreFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 12, 1, 9),
    _CfprExtvmmKeyStoreFsmStageStageStatus_Type()
)
cfprExtvmmKeyStoreFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmStageStageStatus.setDescription("Cisco Firepower extvmm:KeyStoreFsmStage:stageStatus managed object property")
_CfprExtvmmKeyStoreFsmTaskTable_Object = MibTable
cfprExtvmmKeyStoreFsmTaskTable = _CfprExtvmmKeyStoreFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 13)
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskTable.setDescription("Cisco Firepower extvmm:KeyStoreFsmTask managed object table")
_CfprExtvmmKeyStoreFsmTaskEntry_Object = MibTableRow
cfprExtvmmKeyStoreFsmTaskEntry = _CfprExtvmmKeyStoreFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 13, 1)
)
cfprExtvmmKeyStoreFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmKeyStoreFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskEntry.setDescription("Entry for the cfprExtvmmKeyStoreFsmTaskTable table.")
_CfprExtvmmKeyStoreFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprExtvmmKeyStoreFsmTaskInstanceId_Object = MibTableColumn
cfprExtvmmKeyStoreFsmTaskInstanceId = _CfprExtvmmKeyStoreFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 13, 1, 1),
    _CfprExtvmmKeyStoreFsmTaskInstanceId_Type()
)
cfprExtvmmKeyStoreFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmKeyStoreFsmTaskDn_Type = CfprManagedObjectDn
_CfprExtvmmKeyStoreFsmTaskDn_Object = MibTableColumn
cfprExtvmmKeyStoreFsmTaskDn = _CfprExtvmmKeyStoreFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 13, 1, 2),
    _CfprExtvmmKeyStoreFsmTaskDn_Type()
)
cfprExtvmmKeyStoreFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskDn.setDescription("Cisco Firepower extvmm:KeyStoreFsmTask:dn managed object property")
_CfprExtvmmKeyStoreFsmTaskRn_Type = SnmpAdminString
_CfprExtvmmKeyStoreFsmTaskRn_Object = MibTableColumn
cfprExtvmmKeyStoreFsmTaskRn = _CfprExtvmmKeyStoreFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 13, 1, 3),
    _CfprExtvmmKeyStoreFsmTaskRn_Type()
)
cfprExtvmmKeyStoreFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskRn.setDescription("Cisco Firepower extvmm:KeyStoreFsmTask:rn managed object property")
_CfprExtvmmKeyStoreFsmTaskCompletion_Type = CfprFsmCompletion
_CfprExtvmmKeyStoreFsmTaskCompletion_Object = MibTableColumn
cfprExtvmmKeyStoreFsmTaskCompletion = _CfprExtvmmKeyStoreFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 13, 1, 4),
    _CfprExtvmmKeyStoreFsmTaskCompletion_Type()
)
cfprExtvmmKeyStoreFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskCompletion.setDescription("Cisco Firepower extvmm:KeyStoreFsmTask:completion managed object property")
_CfprExtvmmKeyStoreFsmTaskFlags_Type = CfprFsmFlags
_CfprExtvmmKeyStoreFsmTaskFlags_Object = MibTableColumn
cfprExtvmmKeyStoreFsmTaskFlags = _CfprExtvmmKeyStoreFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 13, 1, 5),
    _CfprExtvmmKeyStoreFsmTaskFlags_Type()
)
cfprExtvmmKeyStoreFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskFlags.setDescription("Cisco Firepower extvmm:KeyStoreFsmTask:flags managed object property")
_CfprExtvmmKeyStoreFsmTaskItem_Type = CfprExtvmmKeyStoreFsmTaskItem
_CfprExtvmmKeyStoreFsmTaskItem_Object = MibTableColumn
cfprExtvmmKeyStoreFsmTaskItem = _CfprExtvmmKeyStoreFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 13, 1, 6),
    _CfprExtvmmKeyStoreFsmTaskItem_Type()
)
cfprExtvmmKeyStoreFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskItem.setDescription("Cisco Firepower extvmm:KeyStoreFsmTask:item managed object property")
_CfprExtvmmKeyStoreFsmTaskSeqId_Type = Gauge32
_CfprExtvmmKeyStoreFsmTaskSeqId_Object = MibTableColumn
cfprExtvmmKeyStoreFsmTaskSeqId = _CfprExtvmmKeyStoreFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 13, 1, 7),
    _CfprExtvmmKeyStoreFsmTaskSeqId_Type()
)
cfprExtvmmKeyStoreFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmKeyStoreFsmTaskSeqId.setDescription("Cisco Firepower extvmm:KeyStoreFsmTask:seqId managed object property")
_CfprExtvmmMasterExtKeyTable_Object = MibTable
cfprExtvmmMasterExtKeyTable = _CfprExtvmmMasterExtKeyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14)
)
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyTable.setDescription("Cisco Firepower extvmm:MasterExtKey managed object table")
_CfprExtvmmMasterExtKeyEntry_Object = MibTableRow
cfprExtvmmMasterExtKeyEntry = _CfprExtvmmMasterExtKeyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1)
)
cfprExtvmmMasterExtKeyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmMasterExtKeyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyEntry.setDescription("Entry for the cfprExtvmmMasterExtKeyTable table.")
_CfprExtvmmMasterExtKeyInstanceId_Type = CfprManagedObjectId
_CfprExtvmmMasterExtKeyInstanceId_Object = MibTableColumn
cfprExtvmmMasterExtKeyInstanceId = _CfprExtvmmMasterExtKeyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 1),
    _CfprExtvmmMasterExtKeyInstanceId_Type()
)
cfprExtvmmMasterExtKeyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmMasterExtKeyDn_Type = CfprManagedObjectDn
_CfprExtvmmMasterExtKeyDn_Object = MibTableColumn
cfprExtvmmMasterExtKeyDn = _CfprExtvmmMasterExtKeyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 2),
    _CfprExtvmmMasterExtKeyDn_Type()
)
cfprExtvmmMasterExtKeyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyDn.setDescription("Cisco Firepower extvmm:MasterExtKey:dn managed object property")
_CfprExtvmmMasterExtKeyRn_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyRn_Object = MibTableColumn
cfprExtvmmMasterExtKeyRn = _CfprExtvmmMasterExtKeyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 3),
    _CfprExtvmmMasterExtKeyRn_Type()
)
cfprExtvmmMasterExtKeyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyRn.setDescription("Cisco Firepower extvmm:MasterExtKey:rn managed object property")
_CfprExtvmmMasterExtKeyFsmDescr_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmDescr_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmDescr = _CfprExtvmmMasterExtKeyFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 4),
    _CfprExtvmmMasterExtKeyFsmDescr_Type()
)
cfprExtvmmMasterExtKeyFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmDescr.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmDescr managed object property")
_CfprExtvmmMasterExtKeyFsmPrev_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmPrev_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmPrev = _CfprExtvmmMasterExtKeyFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 5),
    _CfprExtvmmMasterExtKeyFsmPrev_Type()
)
cfprExtvmmMasterExtKeyFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmPrev.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmPrev managed object property")
_CfprExtvmmMasterExtKeyFsmProgr_Type = Gauge32
_CfprExtvmmMasterExtKeyFsmProgr_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmProgr = _CfprExtvmmMasterExtKeyFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 6),
    _CfprExtvmmMasterExtKeyFsmProgr_Type()
)
cfprExtvmmMasterExtKeyFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmProgr.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmProgr managed object property")
_CfprExtvmmMasterExtKeyFsmRmtInvErrCode_Type = Gauge32
_CfprExtvmmMasterExtKeyFsmRmtInvErrCode_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmRmtInvErrCode = _CfprExtvmmMasterExtKeyFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 7),
    _CfprExtvmmMasterExtKeyFsmRmtInvErrCode_Type()
)
cfprExtvmmMasterExtKeyFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtInvErrCode.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmRmtInvErrCode managed object property")
_CfprExtvmmMasterExtKeyFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmRmtInvErrDescr_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmRmtInvErrDescr = _CfprExtvmmMasterExtKeyFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 8),
    _CfprExtvmmMasterExtKeyFsmRmtInvErrDescr_Type()
)
cfprExtvmmMasterExtKeyFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtInvErrDescr.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmRmtInvErrDescr managed object property")
_CfprExtvmmMasterExtKeyFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmMasterExtKeyFsmRmtInvRslt_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmRmtInvRslt = _CfprExtvmmMasterExtKeyFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 9),
    _CfprExtvmmMasterExtKeyFsmRmtInvRslt_Type()
)
cfprExtvmmMasterExtKeyFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtInvRslt.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmRmtInvRslt managed object property")
_CfprExtvmmMasterExtKeyFsmStageDescr_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmStageDescr_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageDescr = _CfprExtvmmMasterExtKeyFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 10),
    _CfprExtvmmMasterExtKeyFsmStageDescr_Type()
)
cfprExtvmmMasterExtKeyFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageDescr.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmStageDescr managed object property")
_CfprExtvmmMasterExtKeyFsmStamp_Type = DateAndTime
_CfprExtvmmMasterExtKeyFsmStamp_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStamp = _CfprExtvmmMasterExtKeyFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 11),
    _CfprExtvmmMasterExtKeyFsmStamp_Type()
)
cfprExtvmmMasterExtKeyFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStamp.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmStamp managed object property")
_CfprExtvmmMasterExtKeyFsmStatus_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmStatus_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStatus = _CfprExtvmmMasterExtKeyFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 12),
    _CfprExtvmmMasterExtKeyFsmStatus_Type()
)
cfprExtvmmMasterExtKeyFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStatus.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmStatus managed object property")
_CfprExtvmmMasterExtKeyFsmTry_Type = Gauge32
_CfprExtvmmMasterExtKeyFsmTry_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmTry = _CfprExtvmmMasterExtKeyFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 13),
    _CfprExtvmmMasterExtKeyFsmTry_Type()
)
cfprExtvmmMasterExtKeyFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTry.setDescription("Cisco Firepower extvmm:MasterExtKey:fsmTry managed object property")
_CfprExtvmmMasterExtKeyKey_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyKey_Object = MibTableColumn
cfprExtvmmMasterExtKeyKey = _CfprExtvmmMasterExtKeyKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 14, 1, 14),
    _CfprExtvmmMasterExtKeyKey_Type()
)
cfprExtvmmMasterExtKeyKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyKey.setDescription("Cisco Firepower extvmm:MasterExtKey:key managed object property")
_CfprExtvmmMasterExtKeyFsmTable_Object = MibTable
cfprExtvmmMasterExtKeyFsmTable = _CfprExtvmmMasterExtKeyFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15)
)
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTable.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm managed object table")
_CfprExtvmmMasterExtKeyFsmEntry_Object = MibTableRow
cfprExtvmmMasterExtKeyFsmEntry = _CfprExtvmmMasterExtKeyFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1)
)
cfprExtvmmMasterExtKeyFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmMasterExtKeyFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmEntry.setDescription("Entry for the cfprExtvmmMasterExtKeyFsmTable table.")
_CfprExtvmmMasterExtKeyFsmInstanceId_Type = CfprManagedObjectId
_CfprExtvmmMasterExtKeyFsmInstanceId_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmInstanceId = _CfprExtvmmMasterExtKeyFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 1),
    _CfprExtvmmMasterExtKeyFsmInstanceId_Type()
)
cfprExtvmmMasterExtKeyFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmMasterExtKeyFsmDn_Type = CfprManagedObjectDn
_CfprExtvmmMasterExtKeyFsmDn_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmDn = _CfprExtvmmMasterExtKeyFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 2),
    _CfprExtvmmMasterExtKeyFsmDn_Type()
)
cfprExtvmmMasterExtKeyFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmDn.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:dn managed object property")
_CfprExtvmmMasterExtKeyFsmRn_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmRn_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmRn = _CfprExtvmmMasterExtKeyFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 3),
    _CfprExtvmmMasterExtKeyFsmRn_Type()
)
cfprExtvmmMasterExtKeyFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRn.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:rn managed object property")
_CfprExtvmmMasterExtKeyFsmCompletionTime_Type = DateAndTime
_CfprExtvmmMasterExtKeyFsmCompletionTime_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmCompletionTime = _CfprExtvmmMasterExtKeyFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 4),
    _CfprExtvmmMasterExtKeyFsmCompletionTime_Type()
)
cfprExtvmmMasterExtKeyFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmCompletionTime.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:completionTime managed object property")
_CfprExtvmmMasterExtKeyFsmCurrentFsm_Type = CfprExtvmmMasterExtKeyFsmCurrentFsm
_CfprExtvmmMasterExtKeyFsmCurrentFsm_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmCurrentFsm = _CfprExtvmmMasterExtKeyFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 5),
    _CfprExtvmmMasterExtKeyFsmCurrentFsm_Type()
)
cfprExtvmmMasterExtKeyFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmCurrentFsm.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:currentFsm managed object property")
_CfprExtvmmMasterExtKeyFsmDescrData_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmDescrData_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmDescrData = _CfprExtvmmMasterExtKeyFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 6),
    _CfprExtvmmMasterExtKeyFsmDescrData_Type()
)
cfprExtvmmMasterExtKeyFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmDescrData.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:descr managed object property")
_CfprExtvmmMasterExtKeyFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmMasterExtKeyFsmFsmStatus_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmFsmStatus = _CfprExtvmmMasterExtKeyFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 7),
    _CfprExtvmmMasterExtKeyFsmFsmStatus_Type()
)
cfprExtvmmMasterExtKeyFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmFsmStatus.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:fsmStatus managed object property")
_CfprExtvmmMasterExtKeyFsmProgress_Type = Gauge32
_CfprExtvmmMasterExtKeyFsmProgress_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmProgress = _CfprExtvmmMasterExtKeyFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 8),
    _CfprExtvmmMasterExtKeyFsmProgress_Type()
)
cfprExtvmmMasterExtKeyFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmProgress.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:progress managed object property")
_CfprExtvmmMasterExtKeyFsmRmtErrCode_Type = Gauge32
_CfprExtvmmMasterExtKeyFsmRmtErrCode_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmRmtErrCode = _CfprExtvmmMasterExtKeyFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 9),
    _CfprExtvmmMasterExtKeyFsmRmtErrCode_Type()
)
cfprExtvmmMasterExtKeyFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtErrCode.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:rmtErrCode managed object property")
_CfprExtvmmMasterExtKeyFsmRmtErrDescr_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmRmtErrDescr_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmRmtErrDescr = _CfprExtvmmMasterExtKeyFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 10),
    _CfprExtvmmMasterExtKeyFsmRmtErrDescr_Type()
)
cfprExtvmmMasterExtKeyFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtErrDescr.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:rmtErrDescr managed object property")
_CfprExtvmmMasterExtKeyFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmMasterExtKeyFsmRmtRslt_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmRmtRslt = _CfprExtvmmMasterExtKeyFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 15, 1, 11),
    _CfprExtvmmMasterExtKeyFsmRmtRslt_Type()
)
cfprExtvmmMasterExtKeyFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmRmtRslt.setDescription("Cisco Firepower extvmm:MasterExtKeyFsm:rmtRslt managed object property")
_CfprExtvmmMasterExtKeyFsmStageTable_Object = MibTable
cfprExtvmmMasterExtKeyFsmStageTable = _CfprExtvmmMasterExtKeyFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16)
)
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageTable.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmStage managed object table")
_CfprExtvmmMasterExtKeyFsmStageEntry_Object = MibTableRow
cfprExtvmmMasterExtKeyFsmStageEntry = _CfprExtvmmMasterExtKeyFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1)
)
cfprExtvmmMasterExtKeyFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmMasterExtKeyFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageEntry.setDescription("Entry for the cfprExtvmmMasterExtKeyFsmStageTable table.")
_CfprExtvmmMasterExtKeyFsmStageInstanceId_Type = CfprManagedObjectId
_CfprExtvmmMasterExtKeyFsmStageInstanceId_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageInstanceId = _CfprExtvmmMasterExtKeyFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1, 1),
    _CfprExtvmmMasterExtKeyFsmStageInstanceId_Type()
)
cfprExtvmmMasterExtKeyFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmMasterExtKeyFsmStageDn_Type = CfprManagedObjectDn
_CfprExtvmmMasterExtKeyFsmStageDn_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageDn = _CfprExtvmmMasterExtKeyFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1, 2),
    _CfprExtvmmMasterExtKeyFsmStageDn_Type()
)
cfprExtvmmMasterExtKeyFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageDn.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmStage:dn managed object property")
_CfprExtvmmMasterExtKeyFsmStageRn_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmStageRn_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageRn = _CfprExtvmmMasterExtKeyFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1, 3),
    _CfprExtvmmMasterExtKeyFsmStageRn_Type()
)
cfprExtvmmMasterExtKeyFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageRn.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmStage:rn managed object property")
_CfprExtvmmMasterExtKeyFsmStageDescrData_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmStageDescrData_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageDescrData = _CfprExtvmmMasterExtKeyFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1, 4),
    _CfprExtvmmMasterExtKeyFsmStageDescrData_Type()
)
cfprExtvmmMasterExtKeyFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageDescrData.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmStage:descr managed object property")
_CfprExtvmmMasterExtKeyFsmStageLastUpdateTime_Type = DateAndTime
_CfprExtvmmMasterExtKeyFsmStageLastUpdateTime_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageLastUpdateTime = _CfprExtvmmMasterExtKeyFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1, 5),
    _CfprExtvmmMasterExtKeyFsmStageLastUpdateTime_Type()
)
cfprExtvmmMasterExtKeyFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageLastUpdateTime.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmStage:lastUpdateTime managed object property")
_CfprExtvmmMasterExtKeyFsmStageName_Type = CfprExtvmmMasterExtKeyFsmStageName
_CfprExtvmmMasterExtKeyFsmStageName_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageName = _CfprExtvmmMasterExtKeyFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1, 6),
    _CfprExtvmmMasterExtKeyFsmStageName_Type()
)
cfprExtvmmMasterExtKeyFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageName.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmStage:name managed object property")
_CfprExtvmmMasterExtKeyFsmStageOrder_Type = Gauge32
_CfprExtvmmMasterExtKeyFsmStageOrder_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageOrder = _CfprExtvmmMasterExtKeyFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1, 7),
    _CfprExtvmmMasterExtKeyFsmStageOrder_Type()
)
cfprExtvmmMasterExtKeyFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageOrder.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmStage:order managed object property")
_CfprExtvmmMasterExtKeyFsmStageRetry_Type = Gauge32
_CfprExtvmmMasterExtKeyFsmStageRetry_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageRetry = _CfprExtvmmMasterExtKeyFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1, 8),
    _CfprExtvmmMasterExtKeyFsmStageRetry_Type()
)
cfprExtvmmMasterExtKeyFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageRetry.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmStage:retry managed object property")
_CfprExtvmmMasterExtKeyFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmMasterExtKeyFsmStageStageStatus_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmStageStageStatus = _CfprExtvmmMasterExtKeyFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 16, 1, 9),
    _CfprExtvmmMasterExtKeyFsmStageStageStatus_Type()
)
cfprExtvmmMasterExtKeyFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmStageStageStatus.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmStage:stageStatus managed object property")
_CfprExtvmmMasterExtKeyFsmTaskTable_Object = MibTable
cfprExtvmmMasterExtKeyFsmTaskTable = _CfprExtvmmMasterExtKeyFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 17)
)
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskTable.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmTask managed object table")
_CfprExtvmmMasterExtKeyFsmTaskEntry_Object = MibTableRow
cfprExtvmmMasterExtKeyFsmTaskEntry = _CfprExtvmmMasterExtKeyFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 17, 1)
)
cfprExtvmmMasterExtKeyFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmMasterExtKeyFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskEntry.setDescription("Entry for the cfprExtvmmMasterExtKeyFsmTaskTable table.")
_CfprExtvmmMasterExtKeyFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprExtvmmMasterExtKeyFsmTaskInstanceId_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmTaskInstanceId = _CfprExtvmmMasterExtKeyFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 17, 1, 1),
    _CfprExtvmmMasterExtKeyFsmTaskInstanceId_Type()
)
cfprExtvmmMasterExtKeyFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmMasterExtKeyFsmTaskDn_Type = CfprManagedObjectDn
_CfprExtvmmMasterExtKeyFsmTaskDn_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmTaskDn = _CfprExtvmmMasterExtKeyFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 17, 1, 2),
    _CfprExtvmmMasterExtKeyFsmTaskDn_Type()
)
cfprExtvmmMasterExtKeyFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskDn.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmTask:dn managed object property")
_CfprExtvmmMasterExtKeyFsmTaskRn_Type = SnmpAdminString
_CfprExtvmmMasterExtKeyFsmTaskRn_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmTaskRn = _CfprExtvmmMasterExtKeyFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 17, 1, 3),
    _CfprExtvmmMasterExtKeyFsmTaskRn_Type()
)
cfprExtvmmMasterExtKeyFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskRn.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmTask:rn managed object property")
_CfprExtvmmMasterExtKeyFsmTaskCompletion_Type = CfprFsmCompletion
_CfprExtvmmMasterExtKeyFsmTaskCompletion_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmTaskCompletion = _CfprExtvmmMasterExtKeyFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 17, 1, 4),
    _CfprExtvmmMasterExtKeyFsmTaskCompletion_Type()
)
cfprExtvmmMasterExtKeyFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskCompletion.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmTask:completion managed object property")
_CfprExtvmmMasterExtKeyFsmTaskFlags_Type = CfprFsmFlags
_CfprExtvmmMasterExtKeyFsmTaskFlags_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmTaskFlags = _CfprExtvmmMasterExtKeyFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 17, 1, 5),
    _CfprExtvmmMasterExtKeyFsmTaskFlags_Type()
)
cfprExtvmmMasterExtKeyFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskFlags.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmTask:flags managed object property")
_CfprExtvmmMasterExtKeyFsmTaskItem_Type = CfprExtvmmMasterExtKeyFsmTaskItem
_CfprExtvmmMasterExtKeyFsmTaskItem_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmTaskItem = _CfprExtvmmMasterExtKeyFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 17, 1, 6),
    _CfprExtvmmMasterExtKeyFsmTaskItem_Type()
)
cfprExtvmmMasterExtKeyFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskItem.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmTask:item managed object property")
_CfprExtvmmMasterExtKeyFsmTaskSeqId_Type = Gauge32
_CfprExtvmmMasterExtKeyFsmTaskSeqId_Object = MibTableColumn
cfprExtvmmMasterExtKeyFsmTaskSeqId = _CfprExtvmmMasterExtKeyFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 17, 1, 7),
    _CfprExtvmmMasterExtKeyFsmTaskSeqId_Type()
)
cfprExtvmmMasterExtKeyFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmMasterExtKeyFsmTaskSeqId.setDescription("Cisco Firepower extvmm:MasterExtKeyFsmTask:seqId managed object property")
_CfprExtvmmNetworkSetsTable_Object = MibTable
cfprExtvmmNetworkSetsTable = _CfprExtvmmNetworkSetsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18)
)
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsTable.setDescription("Cisco Firepower extvmm:NetworkSets managed object table")
_CfprExtvmmNetworkSetsEntry_Object = MibTableRow
cfprExtvmmNetworkSetsEntry = _CfprExtvmmNetworkSetsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1)
)
cfprExtvmmNetworkSetsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmNetworkSetsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsEntry.setDescription("Entry for the cfprExtvmmNetworkSetsTable table.")
_CfprExtvmmNetworkSetsInstanceId_Type = CfprManagedObjectId
_CfprExtvmmNetworkSetsInstanceId_Object = MibTableColumn
cfprExtvmmNetworkSetsInstanceId = _CfprExtvmmNetworkSetsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 1),
    _CfprExtvmmNetworkSetsInstanceId_Type()
)
cfprExtvmmNetworkSetsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmNetworkSetsDn_Type = CfprManagedObjectDn
_CfprExtvmmNetworkSetsDn_Object = MibTableColumn
cfprExtvmmNetworkSetsDn = _CfprExtvmmNetworkSetsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 2),
    _CfprExtvmmNetworkSetsDn_Type()
)
cfprExtvmmNetworkSetsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsDn.setDescription("Cisco Firepower extvmm:NetworkSets:dn managed object property")
_CfprExtvmmNetworkSetsRn_Type = SnmpAdminString
_CfprExtvmmNetworkSetsRn_Object = MibTableColumn
cfprExtvmmNetworkSetsRn = _CfprExtvmmNetworkSetsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 3),
    _CfprExtvmmNetworkSetsRn_Type()
)
cfprExtvmmNetworkSetsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsRn.setDescription("Cisco Firepower extvmm:NetworkSets:rn managed object property")
_CfprExtvmmNetworkSetsFltAggr_Type = Unsigned64
_CfprExtvmmNetworkSetsFltAggr_Object = MibTableColumn
cfprExtvmmNetworkSetsFltAggr = _CfprExtvmmNetworkSetsFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 4),
    _CfprExtvmmNetworkSetsFltAggr_Type()
)
cfprExtvmmNetworkSetsFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFltAggr.setDescription("Cisco Firepower extvmm:NetworkSets:fltAggr managed object property")
_CfprExtvmmNetworkSetsFsmDescr_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmDescr_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmDescr = _CfprExtvmmNetworkSetsFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 5),
    _CfprExtvmmNetworkSetsFsmDescr_Type()
)
cfprExtvmmNetworkSetsFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmDescr.setDescription("Cisco Firepower extvmm:NetworkSets:fsmDescr managed object property")
_CfprExtvmmNetworkSetsFsmPrev_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmPrev_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmPrev = _CfprExtvmmNetworkSetsFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 6),
    _CfprExtvmmNetworkSetsFsmPrev_Type()
)
cfprExtvmmNetworkSetsFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmPrev.setDescription("Cisco Firepower extvmm:NetworkSets:fsmPrev managed object property")
_CfprExtvmmNetworkSetsFsmProgr_Type = Gauge32
_CfprExtvmmNetworkSetsFsmProgr_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmProgr = _CfprExtvmmNetworkSetsFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 7),
    _CfprExtvmmNetworkSetsFsmProgr_Type()
)
cfprExtvmmNetworkSetsFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmProgr.setDescription("Cisco Firepower extvmm:NetworkSets:fsmProgr managed object property")
_CfprExtvmmNetworkSetsFsmRmtInvErrCode_Type = Gauge32
_CfprExtvmmNetworkSetsFsmRmtInvErrCode_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmRmtInvErrCode = _CfprExtvmmNetworkSetsFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 8),
    _CfprExtvmmNetworkSetsFsmRmtInvErrCode_Type()
)
cfprExtvmmNetworkSetsFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtInvErrCode.setDescription("Cisco Firepower extvmm:NetworkSets:fsmRmtInvErrCode managed object property")
_CfprExtvmmNetworkSetsFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmRmtInvErrDescr_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmRmtInvErrDescr = _CfprExtvmmNetworkSetsFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 9),
    _CfprExtvmmNetworkSetsFsmRmtInvErrDescr_Type()
)
cfprExtvmmNetworkSetsFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtInvErrDescr.setDescription("Cisco Firepower extvmm:NetworkSets:fsmRmtInvErrDescr managed object property")
_CfprExtvmmNetworkSetsFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmNetworkSetsFsmRmtInvRslt_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmRmtInvRslt = _CfprExtvmmNetworkSetsFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 10),
    _CfprExtvmmNetworkSetsFsmRmtInvRslt_Type()
)
cfprExtvmmNetworkSetsFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtInvRslt.setDescription("Cisco Firepower extvmm:NetworkSets:fsmRmtInvRslt managed object property")
_CfprExtvmmNetworkSetsFsmStageDescr_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmStageDescr_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageDescr = _CfprExtvmmNetworkSetsFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 11),
    _CfprExtvmmNetworkSetsFsmStageDescr_Type()
)
cfprExtvmmNetworkSetsFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageDescr.setDescription("Cisco Firepower extvmm:NetworkSets:fsmStageDescr managed object property")
_CfprExtvmmNetworkSetsFsmStamp_Type = DateAndTime
_CfprExtvmmNetworkSetsFsmStamp_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStamp = _CfprExtvmmNetworkSetsFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 12),
    _CfprExtvmmNetworkSetsFsmStamp_Type()
)
cfprExtvmmNetworkSetsFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStamp.setDescription("Cisco Firepower extvmm:NetworkSets:fsmStamp managed object property")
_CfprExtvmmNetworkSetsFsmStatus_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmStatus_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStatus = _CfprExtvmmNetworkSetsFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 13),
    _CfprExtvmmNetworkSetsFsmStatus_Type()
)
cfprExtvmmNetworkSetsFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStatus.setDescription("Cisco Firepower extvmm:NetworkSets:fsmStatus managed object property")
_CfprExtvmmNetworkSetsFsmTry_Type = Gauge32
_CfprExtvmmNetworkSetsFsmTry_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmTry = _CfprExtvmmNetworkSetsFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 14),
    _CfprExtvmmNetworkSetsFsmTry_Type()
)
cfprExtvmmNetworkSetsFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTry.setDescription("Cisco Firepower extvmm:NetworkSets:fsmTry managed object property")
_CfprExtvmmNetworkSetsGenNum_Type = Gauge32
_CfprExtvmmNetworkSetsGenNum_Object = MibTableColumn
cfprExtvmmNetworkSetsGenNum = _CfprExtvmmNetworkSetsGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 18, 1, 15),
    _CfprExtvmmNetworkSetsGenNum_Type()
)
cfprExtvmmNetworkSetsGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsGenNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsGenNum.setDescription("Cisco Firepower extvmm:NetworkSets:genNum managed object property")
_CfprExtvmmNetworkSetsFsmTable_Object = MibTable
cfprExtvmmNetworkSetsFsmTable = _CfprExtvmmNetworkSetsFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19)
)
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTable.setDescription("Cisco Firepower extvmm:NetworkSetsFsm managed object table")
_CfprExtvmmNetworkSetsFsmEntry_Object = MibTableRow
cfprExtvmmNetworkSetsFsmEntry = _CfprExtvmmNetworkSetsFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1)
)
cfprExtvmmNetworkSetsFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmNetworkSetsFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmEntry.setDescription("Entry for the cfprExtvmmNetworkSetsFsmTable table.")
_CfprExtvmmNetworkSetsFsmInstanceId_Type = CfprManagedObjectId
_CfprExtvmmNetworkSetsFsmInstanceId_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmInstanceId = _CfprExtvmmNetworkSetsFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 1),
    _CfprExtvmmNetworkSetsFsmInstanceId_Type()
)
cfprExtvmmNetworkSetsFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmNetworkSetsFsmDn_Type = CfprManagedObjectDn
_CfprExtvmmNetworkSetsFsmDn_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmDn = _CfprExtvmmNetworkSetsFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 2),
    _CfprExtvmmNetworkSetsFsmDn_Type()
)
cfprExtvmmNetworkSetsFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmDn.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:dn managed object property")
_CfprExtvmmNetworkSetsFsmRn_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmRn_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmRn = _CfprExtvmmNetworkSetsFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 3),
    _CfprExtvmmNetworkSetsFsmRn_Type()
)
cfprExtvmmNetworkSetsFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRn.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:rn managed object property")
_CfprExtvmmNetworkSetsFsmCompletionTime_Type = DateAndTime
_CfprExtvmmNetworkSetsFsmCompletionTime_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmCompletionTime = _CfprExtvmmNetworkSetsFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 4),
    _CfprExtvmmNetworkSetsFsmCompletionTime_Type()
)
cfprExtvmmNetworkSetsFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmCompletionTime.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:completionTime managed object property")
_CfprExtvmmNetworkSetsFsmCurrentFsm_Type = CfprExtvmmNetworkSetsFsmCurrentFsm
_CfprExtvmmNetworkSetsFsmCurrentFsm_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmCurrentFsm = _CfprExtvmmNetworkSetsFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 5),
    _CfprExtvmmNetworkSetsFsmCurrentFsm_Type()
)
cfprExtvmmNetworkSetsFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmCurrentFsm.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:currentFsm managed object property")
_CfprExtvmmNetworkSetsFsmDescrData_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmDescrData_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmDescrData = _CfprExtvmmNetworkSetsFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 6),
    _CfprExtvmmNetworkSetsFsmDescrData_Type()
)
cfprExtvmmNetworkSetsFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmDescrData.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:descr managed object property")
_CfprExtvmmNetworkSetsFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmNetworkSetsFsmFsmStatus_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmFsmStatus = _CfprExtvmmNetworkSetsFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 7),
    _CfprExtvmmNetworkSetsFsmFsmStatus_Type()
)
cfprExtvmmNetworkSetsFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmFsmStatus.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:fsmStatus managed object property")
_CfprExtvmmNetworkSetsFsmProgress_Type = Gauge32
_CfprExtvmmNetworkSetsFsmProgress_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmProgress = _CfprExtvmmNetworkSetsFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 8),
    _CfprExtvmmNetworkSetsFsmProgress_Type()
)
cfprExtvmmNetworkSetsFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmProgress.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:progress managed object property")
_CfprExtvmmNetworkSetsFsmRmtErrCode_Type = Gauge32
_CfprExtvmmNetworkSetsFsmRmtErrCode_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmRmtErrCode = _CfprExtvmmNetworkSetsFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 9),
    _CfprExtvmmNetworkSetsFsmRmtErrCode_Type()
)
cfprExtvmmNetworkSetsFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtErrCode.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:rmtErrCode managed object property")
_CfprExtvmmNetworkSetsFsmRmtErrDescr_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmRmtErrDescr_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmRmtErrDescr = _CfprExtvmmNetworkSetsFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 10),
    _CfprExtvmmNetworkSetsFsmRmtErrDescr_Type()
)
cfprExtvmmNetworkSetsFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtErrDescr.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:rmtErrDescr managed object property")
_CfprExtvmmNetworkSetsFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmNetworkSetsFsmRmtRslt_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmRmtRslt = _CfprExtvmmNetworkSetsFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 19, 1, 11),
    _CfprExtvmmNetworkSetsFsmRmtRslt_Type()
)
cfprExtvmmNetworkSetsFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmRmtRslt.setDescription("Cisco Firepower extvmm:NetworkSetsFsm:rmtRslt managed object property")
_CfprExtvmmNetworkSetsFsmStageTable_Object = MibTable
cfprExtvmmNetworkSetsFsmStageTable = _CfprExtvmmNetworkSetsFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20)
)
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageTable.setDescription("Cisco Firepower extvmm:NetworkSetsFsmStage managed object table")
_CfprExtvmmNetworkSetsFsmStageEntry_Object = MibTableRow
cfprExtvmmNetworkSetsFsmStageEntry = _CfprExtvmmNetworkSetsFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1)
)
cfprExtvmmNetworkSetsFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmNetworkSetsFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageEntry.setDescription("Entry for the cfprExtvmmNetworkSetsFsmStageTable table.")
_CfprExtvmmNetworkSetsFsmStageInstanceId_Type = CfprManagedObjectId
_CfprExtvmmNetworkSetsFsmStageInstanceId_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageInstanceId = _CfprExtvmmNetworkSetsFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1, 1),
    _CfprExtvmmNetworkSetsFsmStageInstanceId_Type()
)
cfprExtvmmNetworkSetsFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmNetworkSetsFsmStageDn_Type = CfprManagedObjectDn
_CfprExtvmmNetworkSetsFsmStageDn_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageDn = _CfprExtvmmNetworkSetsFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1, 2),
    _CfprExtvmmNetworkSetsFsmStageDn_Type()
)
cfprExtvmmNetworkSetsFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageDn.setDescription("Cisco Firepower extvmm:NetworkSetsFsmStage:dn managed object property")
_CfprExtvmmNetworkSetsFsmStageRn_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmStageRn_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageRn = _CfprExtvmmNetworkSetsFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1, 3),
    _CfprExtvmmNetworkSetsFsmStageRn_Type()
)
cfprExtvmmNetworkSetsFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageRn.setDescription("Cisco Firepower extvmm:NetworkSetsFsmStage:rn managed object property")
_CfprExtvmmNetworkSetsFsmStageDescrData_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmStageDescrData_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageDescrData = _CfprExtvmmNetworkSetsFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1, 4),
    _CfprExtvmmNetworkSetsFsmStageDescrData_Type()
)
cfprExtvmmNetworkSetsFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageDescrData.setDescription("Cisco Firepower extvmm:NetworkSetsFsmStage:descr managed object property")
_CfprExtvmmNetworkSetsFsmStageLastUpdateTime_Type = DateAndTime
_CfprExtvmmNetworkSetsFsmStageLastUpdateTime_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageLastUpdateTime = _CfprExtvmmNetworkSetsFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1, 5),
    _CfprExtvmmNetworkSetsFsmStageLastUpdateTime_Type()
)
cfprExtvmmNetworkSetsFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageLastUpdateTime.setDescription("Cisco Firepower extvmm:NetworkSetsFsmStage:lastUpdateTime managed object property")
_CfprExtvmmNetworkSetsFsmStageName_Type = CfprExtvmmNetworkSetsFsmStageName
_CfprExtvmmNetworkSetsFsmStageName_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageName = _CfprExtvmmNetworkSetsFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1, 6),
    _CfprExtvmmNetworkSetsFsmStageName_Type()
)
cfprExtvmmNetworkSetsFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageName.setDescription("Cisco Firepower extvmm:NetworkSetsFsmStage:name managed object property")
_CfprExtvmmNetworkSetsFsmStageOrder_Type = Gauge32
_CfprExtvmmNetworkSetsFsmStageOrder_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageOrder = _CfprExtvmmNetworkSetsFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1, 7),
    _CfprExtvmmNetworkSetsFsmStageOrder_Type()
)
cfprExtvmmNetworkSetsFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageOrder.setDescription("Cisco Firepower extvmm:NetworkSetsFsmStage:order managed object property")
_CfprExtvmmNetworkSetsFsmStageRetry_Type = Gauge32
_CfprExtvmmNetworkSetsFsmStageRetry_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageRetry = _CfprExtvmmNetworkSetsFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1, 8),
    _CfprExtvmmNetworkSetsFsmStageRetry_Type()
)
cfprExtvmmNetworkSetsFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageRetry.setDescription("Cisco Firepower extvmm:NetworkSetsFsmStage:retry managed object property")
_CfprExtvmmNetworkSetsFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmNetworkSetsFsmStageStageStatus_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmStageStageStatus = _CfprExtvmmNetworkSetsFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 20, 1, 9),
    _CfprExtvmmNetworkSetsFsmStageStageStatus_Type()
)
cfprExtvmmNetworkSetsFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmStageStageStatus.setDescription("Cisco Firepower extvmm:NetworkSetsFsmStage:stageStatus managed object property")
_CfprExtvmmNetworkSetsFsmTaskTable_Object = MibTable
cfprExtvmmNetworkSetsFsmTaskTable = _CfprExtvmmNetworkSetsFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 21)
)
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskTable.setDescription("Cisco Firepower extvmm:NetworkSetsFsmTask managed object table")
_CfprExtvmmNetworkSetsFsmTaskEntry_Object = MibTableRow
cfprExtvmmNetworkSetsFsmTaskEntry = _CfprExtvmmNetworkSetsFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 21, 1)
)
cfprExtvmmNetworkSetsFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmNetworkSetsFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskEntry.setDescription("Entry for the cfprExtvmmNetworkSetsFsmTaskTable table.")
_CfprExtvmmNetworkSetsFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprExtvmmNetworkSetsFsmTaskInstanceId_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmTaskInstanceId = _CfprExtvmmNetworkSetsFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 21, 1, 1),
    _CfprExtvmmNetworkSetsFsmTaskInstanceId_Type()
)
cfprExtvmmNetworkSetsFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmNetworkSetsFsmTaskDn_Type = CfprManagedObjectDn
_CfprExtvmmNetworkSetsFsmTaskDn_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmTaskDn = _CfprExtvmmNetworkSetsFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 21, 1, 2),
    _CfprExtvmmNetworkSetsFsmTaskDn_Type()
)
cfprExtvmmNetworkSetsFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskDn.setDescription("Cisco Firepower extvmm:NetworkSetsFsmTask:dn managed object property")
_CfprExtvmmNetworkSetsFsmTaskRn_Type = SnmpAdminString
_CfprExtvmmNetworkSetsFsmTaskRn_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmTaskRn = _CfprExtvmmNetworkSetsFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 21, 1, 3),
    _CfprExtvmmNetworkSetsFsmTaskRn_Type()
)
cfprExtvmmNetworkSetsFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskRn.setDescription("Cisco Firepower extvmm:NetworkSetsFsmTask:rn managed object property")
_CfprExtvmmNetworkSetsFsmTaskCompletion_Type = CfprFsmCompletion
_CfprExtvmmNetworkSetsFsmTaskCompletion_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmTaskCompletion = _CfprExtvmmNetworkSetsFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 21, 1, 4),
    _CfprExtvmmNetworkSetsFsmTaskCompletion_Type()
)
cfprExtvmmNetworkSetsFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskCompletion.setDescription("Cisco Firepower extvmm:NetworkSetsFsmTask:completion managed object property")
_CfprExtvmmNetworkSetsFsmTaskFlags_Type = CfprFsmFlags
_CfprExtvmmNetworkSetsFsmTaskFlags_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmTaskFlags = _CfprExtvmmNetworkSetsFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 21, 1, 5),
    _CfprExtvmmNetworkSetsFsmTaskFlags_Type()
)
cfprExtvmmNetworkSetsFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskFlags.setDescription("Cisco Firepower extvmm:NetworkSetsFsmTask:flags managed object property")
_CfprExtvmmNetworkSetsFsmTaskItem_Type = CfprExtvmmNetworkSetsFsmTaskItem
_CfprExtvmmNetworkSetsFsmTaskItem_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmTaskItem = _CfprExtvmmNetworkSetsFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 21, 1, 6),
    _CfprExtvmmNetworkSetsFsmTaskItem_Type()
)
cfprExtvmmNetworkSetsFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskItem.setDescription("Cisco Firepower extvmm:NetworkSetsFsmTask:item managed object property")
_CfprExtvmmNetworkSetsFsmTaskSeqId_Type = Gauge32
_CfprExtvmmNetworkSetsFsmTaskSeqId_Object = MibTableColumn
cfprExtvmmNetworkSetsFsmTaskSeqId = _CfprExtvmmNetworkSetsFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 21, 1, 7),
    _CfprExtvmmNetworkSetsFsmTaskSeqId_Type()
)
cfprExtvmmNetworkSetsFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmNetworkSetsFsmTaskSeqId.setDescription("Cisco Firepower extvmm:NetworkSetsFsmTask:seqId managed object property")
_CfprExtvmmProviderTable_Object = MibTable
cfprExtvmmProviderTable = _CfprExtvmmProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22)
)
if mibBuilder.loadTexts:
    cfprExtvmmProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderTable.setDescription("Cisco Firepower extvmm:Provider managed object table")
_CfprExtvmmProviderEntry_Object = MibTableRow
cfprExtvmmProviderEntry = _CfprExtvmmProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1)
)
cfprExtvmmProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderEntry.setDescription("Entry for the cfprExtvmmProviderTable table.")
_CfprExtvmmProviderInstanceId_Type = CfprManagedObjectId
_CfprExtvmmProviderInstanceId_Object = MibTableColumn
cfprExtvmmProviderInstanceId = _CfprExtvmmProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 1),
    _CfprExtvmmProviderInstanceId_Type()
)
cfprExtvmmProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmProviderDn_Type = CfprManagedObjectDn
_CfprExtvmmProviderDn_Object = MibTableColumn
cfprExtvmmProviderDn = _CfprExtvmmProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 2),
    _CfprExtvmmProviderDn_Type()
)
cfprExtvmmProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderDn.setDescription("Cisco Firepower extvmm:Provider:dn managed object property")
_CfprExtvmmProviderRn_Type = SnmpAdminString
_CfprExtvmmProviderRn_Object = MibTableColumn
cfprExtvmmProviderRn = _CfprExtvmmProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 3),
    _CfprExtvmmProviderRn_Type()
)
cfprExtvmmProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderRn.setDescription("Cisco Firepower extvmm:Provider:rn managed object property")
_CfprExtvmmProviderCert_Type = SnmpAdminString
_CfprExtvmmProviderCert_Object = MibTableColumn
cfprExtvmmProviderCert = _CfprExtvmmProviderCert_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 4),
    _CfprExtvmmProviderCert_Type()
)
cfprExtvmmProviderCert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderCert.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderCert.setDescription("Cisco Firepower extvmm:Provider:cert managed object property")
_CfprExtvmmProviderDescr_Type = SnmpAdminString
_CfprExtvmmProviderDescr_Object = MibTableColumn
cfprExtvmmProviderDescr = _CfprExtvmmProviderDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 5),
    _CfprExtvmmProviderDescr_Type()
)
cfprExtvmmProviderDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderDescr.setDescription("Cisco Firepower extvmm:Provider:descr managed object property")
_CfprExtvmmProviderFsmDescr_Type = SnmpAdminString
_CfprExtvmmProviderFsmDescr_Object = MibTableColumn
cfprExtvmmProviderFsmDescr = _CfprExtvmmProviderFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 6),
    _CfprExtvmmProviderFsmDescr_Type()
)
cfprExtvmmProviderFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmDescr.setDescription("Cisco Firepower extvmm:Provider:fsmDescr managed object property")
_CfprExtvmmProviderFsmPrev_Type = SnmpAdminString
_CfprExtvmmProviderFsmPrev_Object = MibTableColumn
cfprExtvmmProviderFsmPrev = _CfprExtvmmProviderFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 7),
    _CfprExtvmmProviderFsmPrev_Type()
)
cfprExtvmmProviderFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmPrev.setDescription("Cisco Firepower extvmm:Provider:fsmPrev managed object property")
_CfprExtvmmProviderFsmProgr_Type = Gauge32
_CfprExtvmmProviderFsmProgr_Object = MibTableColumn
cfprExtvmmProviderFsmProgr = _CfprExtvmmProviderFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 8),
    _CfprExtvmmProviderFsmProgr_Type()
)
cfprExtvmmProviderFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmProgr.setDescription("Cisco Firepower extvmm:Provider:fsmProgr managed object property")
_CfprExtvmmProviderFsmRmtInvErrCode_Type = Gauge32
_CfprExtvmmProviderFsmRmtInvErrCode_Object = MibTableColumn
cfprExtvmmProviderFsmRmtInvErrCode = _CfprExtvmmProviderFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 9),
    _CfprExtvmmProviderFsmRmtInvErrCode_Type()
)
cfprExtvmmProviderFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtInvErrCode.setDescription("Cisco Firepower extvmm:Provider:fsmRmtInvErrCode managed object property")
_CfprExtvmmProviderFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprExtvmmProviderFsmRmtInvErrDescr_Object = MibTableColumn
cfprExtvmmProviderFsmRmtInvErrDescr = _CfprExtvmmProviderFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 10),
    _CfprExtvmmProviderFsmRmtInvErrDescr_Type()
)
cfprExtvmmProviderFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtInvErrDescr.setDescription("Cisco Firepower extvmm:Provider:fsmRmtInvErrDescr managed object property")
_CfprExtvmmProviderFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmProviderFsmRmtInvRslt_Object = MibTableColumn
cfprExtvmmProviderFsmRmtInvRslt = _CfprExtvmmProviderFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 11),
    _CfprExtvmmProviderFsmRmtInvRslt_Type()
)
cfprExtvmmProviderFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtInvRslt.setDescription("Cisco Firepower extvmm:Provider:fsmRmtInvRslt managed object property")
_CfprExtvmmProviderFsmStageDescr_Type = SnmpAdminString
_CfprExtvmmProviderFsmStageDescr_Object = MibTableColumn
cfprExtvmmProviderFsmStageDescr = _CfprExtvmmProviderFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 12),
    _CfprExtvmmProviderFsmStageDescr_Type()
)
cfprExtvmmProviderFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageDescr.setDescription("Cisco Firepower extvmm:Provider:fsmStageDescr managed object property")
_CfprExtvmmProviderFsmStamp_Type = DateAndTime
_CfprExtvmmProviderFsmStamp_Object = MibTableColumn
cfprExtvmmProviderFsmStamp = _CfprExtvmmProviderFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 13),
    _CfprExtvmmProviderFsmStamp_Type()
)
cfprExtvmmProviderFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStamp.setDescription("Cisco Firepower extvmm:Provider:fsmStamp managed object property")
_CfprExtvmmProviderFsmStatus_Type = SnmpAdminString
_CfprExtvmmProviderFsmStatus_Object = MibTableColumn
cfprExtvmmProviderFsmStatus = _CfprExtvmmProviderFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 14),
    _CfprExtvmmProviderFsmStatus_Type()
)
cfprExtvmmProviderFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStatus.setDescription("Cisco Firepower extvmm:Provider:fsmStatus managed object property")
_CfprExtvmmProviderFsmTry_Type = Gauge32
_CfprExtvmmProviderFsmTry_Object = MibTableColumn
cfprExtvmmProviderFsmTry = _CfprExtvmmProviderFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 15),
    _CfprExtvmmProviderFsmTry_Type()
)
cfprExtvmmProviderFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTry.setDescription("Cisco Firepower extvmm:Provider:fsmTry managed object property")
_CfprExtvmmProviderHost_Type = SnmpAdminString
_CfprExtvmmProviderHost_Object = MibTableColumn
cfprExtvmmProviderHost = _CfprExtvmmProviderHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 16),
    _CfprExtvmmProviderHost_Type()
)
cfprExtvmmProviderHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderHost.setDescription("Cisco Firepower extvmm:Provider:host managed object property")
_CfprExtvmmProviderIntId_Type = SnmpAdminString
_CfprExtvmmProviderIntId_Object = MibTableColumn
cfprExtvmmProviderIntId = _CfprExtvmmProviderIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 17),
    _CfprExtvmmProviderIntId_Type()
)
cfprExtvmmProviderIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderIntId.setDescription("Cisco Firepower extvmm:Provider:intId managed object property")
_CfprExtvmmProviderKey_Type = SnmpAdminString
_CfprExtvmmProviderKey_Object = MibTableColumn
cfprExtvmmProviderKey = _CfprExtvmmProviderKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 18),
    _CfprExtvmmProviderKey_Type()
)
cfprExtvmmProviderKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderKey.setDescription("Cisco Firepower extvmm:Provider:key managed object property")
_CfprExtvmmProviderName_Type = SnmpAdminString
_CfprExtvmmProviderName_Object = MibTableColumn
cfprExtvmmProviderName = _CfprExtvmmProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 19),
    _CfprExtvmmProviderName_Type()
)
cfprExtvmmProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderName.setDescription("Cisco Firepower extvmm:Provider:name managed object property")
_CfprExtvmmProviderPolicyLevel_Type = Gauge32
_CfprExtvmmProviderPolicyLevel_Object = MibTableColumn
cfprExtvmmProviderPolicyLevel = _CfprExtvmmProviderPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 20),
    _CfprExtvmmProviderPolicyLevel_Type()
)
cfprExtvmmProviderPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderPolicyLevel.setDescription("Cisco Firepower extvmm:Provider:policyLevel managed object property")
_CfprExtvmmProviderPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprExtvmmProviderPolicyOwner_Object = MibTableColumn
cfprExtvmmProviderPolicyOwner = _CfprExtvmmProviderPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 21),
    _CfprExtvmmProviderPolicyOwner_Type()
)
cfprExtvmmProviderPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderPolicyOwner.setDescription("Cisco Firepower extvmm:Provider:policyOwner managed object property")
_CfprExtvmmProviderPortValue_Type = Gauge32
_CfprExtvmmProviderPortValue_Object = MibTableColumn
cfprExtvmmProviderPortValue = _CfprExtvmmProviderPortValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 22),
    _CfprExtvmmProviderPortValue_Type()
)
cfprExtvmmProviderPortValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderPortValue.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderPortValue.setDescription("Cisco Firepower extvmm:Provider:portValue managed object property")
_CfprExtvmmProviderUuid_Type = SnmpAdminString
_CfprExtvmmProviderUuid_Object = MibTableColumn
cfprExtvmmProviderUuid = _CfprExtvmmProviderUuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 23),
    _CfprExtvmmProviderUuid_Type()
)
cfprExtvmmProviderUuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderUuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderUuid.setDescription("Cisco Firepower extvmm:Provider:uuid managed object property")
_CfprExtvmmProviderVendorType_Type = CfprExtvmmProviderVendorType
_CfprExtvmmProviderVendorType_Object = MibTableColumn
cfprExtvmmProviderVendorType = _CfprExtvmmProviderVendorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 24),
    _CfprExtvmmProviderVendorType_Type()
)
cfprExtvmmProviderVendorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderVendorType.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderVendorType.setDescription("Cisco Firepower extvmm:Provider:vendorType managed object property")
_CfprExtvmmProviderVer_Type = CfprExtvmmVcVersion
_CfprExtvmmProviderVer_Object = MibTableColumn
cfprExtvmmProviderVer = _CfprExtvmmProviderVer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 25),
    _CfprExtvmmProviderVer_Type()
)
cfprExtvmmProviderVer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderVer.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderVer.setDescription("Cisco Firepower extvmm:Provider:ver managed object property")
_CfprExtvmmProviderVerRaw_Type = SnmpAdminString
_CfprExtvmmProviderVerRaw_Object = MibTableColumn
cfprExtvmmProviderVerRaw = _CfprExtvmmProviderVerRaw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 22, 1, 26),
    _CfprExtvmmProviderVerRaw_Type()
)
cfprExtvmmProviderVerRaw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderVerRaw.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderVerRaw.setDescription("Cisco Firepower extvmm:Provider:verRaw managed object property")
_CfprExtvmmProviderFsmTable_Object = MibTable
cfprExtvmmProviderFsmTable = _CfprExtvmmProviderFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23)
)
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTable.setDescription("Cisco Firepower extvmm:ProviderFsm managed object table")
_CfprExtvmmProviderFsmEntry_Object = MibTableRow
cfprExtvmmProviderFsmEntry = _CfprExtvmmProviderFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1)
)
cfprExtvmmProviderFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmProviderFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmEntry.setDescription("Entry for the cfprExtvmmProviderFsmTable table.")
_CfprExtvmmProviderFsmInstanceId_Type = CfprManagedObjectId
_CfprExtvmmProviderFsmInstanceId_Object = MibTableColumn
cfprExtvmmProviderFsmInstanceId = _CfprExtvmmProviderFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 1),
    _CfprExtvmmProviderFsmInstanceId_Type()
)
cfprExtvmmProviderFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmProviderFsmDn_Type = CfprManagedObjectDn
_CfprExtvmmProviderFsmDn_Object = MibTableColumn
cfprExtvmmProviderFsmDn = _CfprExtvmmProviderFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 2),
    _CfprExtvmmProviderFsmDn_Type()
)
cfprExtvmmProviderFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmDn.setDescription("Cisco Firepower extvmm:ProviderFsm:dn managed object property")
_CfprExtvmmProviderFsmRn_Type = SnmpAdminString
_CfprExtvmmProviderFsmRn_Object = MibTableColumn
cfprExtvmmProviderFsmRn = _CfprExtvmmProviderFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 3),
    _CfprExtvmmProviderFsmRn_Type()
)
cfprExtvmmProviderFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRn.setDescription("Cisco Firepower extvmm:ProviderFsm:rn managed object property")
_CfprExtvmmProviderFsmCompletionTime_Type = DateAndTime
_CfprExtvmmProviderFsmCompletionTime_Object = MibTableColumn
cfprExtvmmProviderFsmCompletionTime = _CfprExtvmmProviderFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 4),
    _CfprExtvmmProviderFsmCompletionTime_Type()
)
cfprExtvmmProviderFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmCompletionTime.setDescription("Cisco Firepower extvmm:ProviderFsm:completionTime managed object property")
_CfprExtvmmProviderFsmCurrentFsm_Type = CfprExtvmmProviderFsmCurrentFsm
_CfprExtvmmProviderFsmCurrentFsm_Object = MibTableColumn
cfprExtvmmProviderFsmCurrentFsm = _CfprExtvmmProviderFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 5),
    _CfprExtvmmProviderFsmCurrentFsm_Type()
)
cfprExtvmmProviderFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmCurrentFsm.setDescription("Cisco Firepower extvmm:ProviderFsm:currentFsm managed object property")
_CfprExtvmmProviderFsmDescrData_Type = SnmpAdminString
_CfprExtvmmProviderFsmDescrData_Object = MibTableColumn
cfprExtvmmProviderFsmDescrData = _CfprExtvmmProviderFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 6),
    _CfprExtvmmProviderFsmDescrData_Type()
)
cfprExtvmmProviderFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmDescrData.setDescription("Cisco Firepower extvmm:ProviderFsm:descr managed object property")
_CfprExtvmmProviderFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmProviderFsmFsmStatus_Object = MibTableColumn
cfprExtvmmProviderFsmFsmStatus = _CfprExtvmmProviderFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 7),
    _CfprExtvmmProviderFsmFsmStatus_Type()
)
cfprExtvmmProviderFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmFsmStatus.setDescription("Cisco Firepower extvmm:ProviderFsm:fsmStatus managed object property")
_CfprExtvmmProviderFsmProgress_Type = Gauge32
_CfprExtvmmProviderFsmProgress_Object = MibTableColumn
cfprExtvmmProviderFsmProgress = _CfprExtvmmProviderFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 8),
    _CfprExtvmmProviderFsmProgress_Type()
)
cfprExtvmmProviderFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmProgress.setDescription("Cisco Firepower extvmm:ProviderFsm:progress managed object property")
_CfprExtvmmProviderFsmRmtErrCode_Type = Gauge32
_CfprExtvmmProviderFsmRmtErrCode_Object = MibTableColumn
cfprExtvmmProviderFsmRmtErrCode = _CfprExtvmmProviderFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 9),
    _CfprExtvmmProviderFsmRmtErrCode_Type()
)
cfprExtvmmProviderFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtErrCode.setDescription("Cisco Firepower extvmm:ProviderFsm:rmtErrCode managed object property")
_CfprExtvmmProviderFsmRmtErrDescr_Type = SnmpAdminString
_CfprExtvmmProviderFsmRmtErrDescr_Object = MibTableColumn
cfprExtvmmProviderFsmRmtErrDescr = _CfprExtvmmProviderFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 10),
    _CfprExtvmmProviderFsmRmtErrDescr_Type()
)
cfprExtvmmProviderFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtErrDescr.setDescription("Cisco Firepower extvmm:ProviderFsm:rmtErrDescr managed object property")
_CfprExtvmmProviderFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmProviderFsmRmtRslt_Object = MibTableColumn
cfprExtvmmProviderFsmRmtRslt = _CfprExtvmmProviderFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 23, 1, 11),
    _CfprExtvmmProviderFsmRmtRslt_Type()
)
cfprExtvmmProviderFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmRmtRslt.setDescription("Cisco Firepower extvmm:ProviderFsm:rmtRslt managed object property")
_CfprExtvmmProviderFsmStageTable_Object = MibTable
cfprExtvmmProviderFsmStageTable = _CfprExtvmmProviderFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24)
)
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageTable.setDescription("Cisco Firepower extvmm:ProviderFsmStage managed object table")
_CfprExtvmmProviderFsmStageEntry_Object = MibTableRow
cfprExtvmmProviderFsmStageEntry = _CfprExtvmmProviderFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1)
)
cfprExtvmmProviderFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmProviderFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageEntry.setDescription("Entry for the cfprExtvmmProviderFsmStageTable table.")
_CfprExtvmmProviderFsmStageInstanceId_Type = CfprManagedObjectId
_CfprExtvmmProviderFsmStageInstanceId_Object = MibTableColumn
cfprExtvmmProviderFsmStageInstanceId = _CfprExtvmmProviderFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1, 1),
    _CfprExtvmmProviderFsmStageInstanceId_Type()
)
cfprExtvmmProviderFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmProviderFsmStageDn_Type = CfprManagedObjectDn
_CfprExtvmmProviderFsmStageDn_Object = MibTableColumn
cfprExtvmmProviderFsmStageDn = _CfprExtvmmProviderFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1, 2),
    _CfprExtvmmProviderFsmStageDn_Type()
)
cfprExtvmmProviderFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageDn.setDescription("Cisco Firepower extvmm:ProviderFsmStage:dn managed object property")
_CfprExtvmmProviderFsmStageRn_Type = SnmpAdminString
_CfprExtvmmProviderFsmStageRn_Object = MibTableColumn
cfprExtvmmProviderFsmStageRn = _CfprExtvmmProviderFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1, 3),
    _CfprExtvmmProviderFsmStageRn_Type()
)
cfprExtvmmProviderFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageRn.setDescription("Cisco Firepower extvmm:ProviderFsmStage:rn managed object property")
_CfprExtvmmProviderFsmStageDescrData_Type = SnmpAdminString
_CfprExtvmmProviderFsmStageDescrData_Object = MibTableColumn
cfprExtvmmProviderFsmStageDescrData = _CfprExtvmmProviderFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1, 4),
    _CfprExtvmmProviderFsmStageDescrData_Type()
)
cfprExtvmmProviderFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageDescrData.setDescription("Cisco Firepower extvmm:ProviderFsmStage:descr managed object property")
_CfprExtvmmProviderFsmStageLastUpdateTime_Type = DateAndTime
_CfprExtvmmProviderFsmStageLastUpdateTime_Object = MibTableColumn
cfprExtvmmProviderFsmStageLastUpdateTime = _CfprExtvmmProviderFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1, 5),
    _CfprExtvmmProviderFsmStageLastUpdateTime_Type()
)
cfprExtvmmProviderFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageLastUpdateTime.setDescription("Cisco Firepower extvmm:ProviderFsmStage:lastUpdateTime managed object property")
_CfprExtvmmProviderFsmStageName_Type = CfprExtvmmProviderFsmStageName
_CfprExtvmmProviderFsmStageName_Object = MibTableColumn
cfprExtvmmProviderFsmStageName = _CfprExtvmmProviderFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1, 6),
    _CfprExtvmmProviderFsmStageName_Type()
)
cfprExtvmmProviderFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageName.setDescription("Cisco Firepower extvmm:ProviderFsmStage:name managed object property")
_CfprExtvmmProviderFsmStageOrder_Type = Gauge32
_CfprExtvmmProviderFsmStageOrder_Object = MibTableColumn
cfprExtvmmProviderFsmStageOrder = _CfprExtvmmProviderFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1, 7),
    _CfprExtvmmProviderFsmStageOrder_Type()
)
cfprExtvmmProviderFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageOrder.setDescription("Cisco Firepower extvmm:ProviderFsmStage:order managed object property")
_CfprExtvmmProviderFsmStageRetry_Type = Gauge32
_CfprExtvmmProviderFsmStageRetry_Object = MibTableColumn
cfprExtvmmProviderFsmStageRetry = _CfprExtvmmProviderFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1, 8),
    _CfprExtvmmProviderFsmStageRetry_Type()
)
cfprExtvmmProviderFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageRetry.setDescription("Cisco Firepower extvmm:ProviderFsmStage:retry managed object property")
_CfprExtvmmProviderFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmProviderFsmStageStageStatus_Object = MibTableColumn
cfprExtvmmProviderFsmStageStageStatus = _CfprExtvmmProviderFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 24, 1, 9),
    _CfprExtvmmProviderFsmStageStageStatus_Type()
)
cfprExtvmmProviderFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmStageStageStatus.setDescription("Cisco Firepower extvmm:ProviderFsmStage:stageStatus managed object property")
_CfprExtvmmProviderFsmTaskTable_Object = MibTable
cfprExtvmmProviderFsmTaskTable = _CfprExtvmmProviderFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 25)
)
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskTable.setDescription("Cisco Firepower extvmm:ProviderFsmTask managed object table")
_CfprExtvmmProviderFsmTaskEntry_Object = MibTableRow
cfprExtvmmProviderFsmTaskEntry = _CfprExtvmmProviderFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 25, 1)
)
cfprExtvmmProviderFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmProviderFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskEntry.setDescription("Entry for the cfprExtvmmProviderFsmTaskTable table.")
_CfprExtvmmProviderFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprExtvmmProviderFsmTaskInstanceId_Object = MibTableColumn
cfprExtvmmProviderFsmTaskInstanceId = _CfprExtvmmProviderFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 25, 1, 1),
    _CfprExtvmmProviderFsmTaskInstanceId_Type()
)
cfprExtvmmProviderFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmProviderFsmTaskDn_Type = CfprManagedObjectDn
_CfprExtvmmProviderFsmTaskDn_Object = MibTableColumn
cfprExtvmmProviderFsmTaskDn = _CfprExtvmmProviderFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 25, 1, 2),
    _CfprExtvmmProviderFsmTaskDn_Type()
)
cfprExtvmmProviderFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskDn.setDescription("Cisco Firepower extvmm:ProviderFsmTask:dn managed object property")
_CfprExtvmmProviderFsmTaskRn_Type = SnmpAdminString
_CfprExtvmmProviderFsmTaskRn_Object = MibTableColumn
cfprExtvmmProviderFsmTaskRn = _CfprExtvmmProviderFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 25, 1, 3),
    _CfprExtvmmProviderFsmTaskRn_Type()
)
cfprExtvmmProviderFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskRn.setDescription("Cisco Firepower extvmm:ProviderFsmTask:rn managed object property")
_CfprExtvmmProviderFsmTaskCompletion_Type = CfprFsmCompletion
_CfprExtvmmProviderFsmTaskCompletion_Object = MibTableColumn
cfprExtvmmProviderFsmTaskCompletion = _CfprExtvmmProviderFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 25, 1, 4),
    _CfprExtvmmProviderFsmTaskCompletion_Type()
)
cfprExtvmmProviderFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskCompletion.setDescription("Cisco Firepower extvmm:ProviderFsmTask:completion managed object property")
_CfprExtvmmProviderFsmTaskFlags_Type = CfprFsmFlags
_CfprExtvmmProviderFsmTaskFlags_Object = MibTableColumn
cfprExtvmmProviderFsmTaskFlags = _CfprExtvmmProviderFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 25, 1, 5),
    _CfprExtvmmProviderFsmTaskFlags_Type()
)
cfprExtvmmProviderFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskFlags.setDescription("Cisco Firepower extvmm:ProviderFsmTask:flags managed object property")
_CfprExtvmmProviderFsmTaskItem_Type = CfprExtvmmProviderFsmTaskItem
_CfprExtvmmProviderFsmTaskItem_Object = MibTableColumn
cfprExtvmmProviderFsmTaskItem = _CfprExtvmmProviderFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 25, 1, 6),
    _CfprExtvmmProviderFsmTaskItem_Type()
)
cfprExtvmmProviderFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskItem.setDescription("Cisco Firepower extvmm:ProviderFsmTask:item managed object property")
_CfprExtvmmProviderFsmTaskSeqId_Type = Gauge32
_CfprExtvmmProviderFsmTaskSeqId_Object = MibTableColumn
cfprExtvmmProviderFsmTaskSeqId = _CfprExtvmmProviderFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 25, 1, 7),
    _CfprExtvmmProviderFsmTaskSeqId_Type()
)
cfprExtvmmProviderFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmProviderFsmTaskSeqId.setDescription("Cisco Firepower extvmm:ProviderFsmTask:seqId managed object property")
_CfprExtvmmSwitchDelTaskTable_Object = MibTable
cfprExtvmmSwitchDelTaskTable = _CfprExtvmmSwitchDelTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26)
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskTable.setDescription("Cisco Firepower extvmm:SwitchDelTask managed object table")
_CfprExtvmmSwitchDelTaskEntry_Object = MibTableRow
cfprExtvmmSwitchDelTaskEntry = _CfprExtvmmSwitchDelTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1)
)
cfprExtvmmSwitchDelTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmSwitchDelTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskEntry.setDescription("Entry for the cfprExtvmmSwitchDelTaskTable table.")
_CfprExtvmmSwitchDelTaskInstanceId_Type = CfprManagedObjectId
_CfprExtvmmSwitchDelTaskInstanceId_Object = MibTableColumn
cfprExtvmmSwitchDelTaskInstanceId = _CfprExtvmmSwitchDelTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 1),
    _CfprExtvmmSwitchDelTaskInstanceId_Type()
)
cfprExtvmmSwitchDelTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmSwitchDelTaskDn_Type = CfprManagedObjectDn
_CfprExtvmmSwitchDelTaskDn_Object = MibTableColumn
cfprExtvmmSwitchDelTaskDn = _CfprExtvmmSwitchDelTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 2),
    _CfprExtvmmSwitchDelTaskDn_Type()
)
cfprExtvmmSwitchDelTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskDn.setDescription("Cisco Firepower extvmm:SwitchDelTask:dn managed object property")
_CfprExtvmmSwitchDelTaskRn_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskRn_Object = MibTableColumn
cfprExtvmmSwitchDelTaskRn = _CfprExtvmmSwitchDelTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 3),
    _CfprExtvmmSwitchDelTaskRn_Type()
)
cfprExtvmmSwitchDelTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskRn.setDescription("Cisco Firepower extvmm:SwitchDelTask:rn managed object property")
_CfprExtvmmSwitchDelTaskCertFile_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskCertFile_Object = MibTableColumn
cfprExtvmmSwitchDelTaskCertFile = _CfprExtvmmSwitchDelTaskCertFile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 4),
    _CfprExtvmmSwitchDelTaskCertFile_Type()
)
cfprExtvmmSwitchDelTaskCertFile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskCertFile.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskCertFile.setDescription("Cisco Firepower extvmm:SwitchDelTask:certFile managed object property")
_CfprExtvmmSwitchDelTaskDcName_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskDcName_Object = MibTableColumn
cfprExtvmmSwitchDelTaskDcName = _CfprExtvmmSwitchDelTaskDcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 5),
    _CfprExtvmmSwitchDelTaskDcName_Type()
)
cfprExtvmmSwitchDelTaskDcName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskDcName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskDcName.setDescription("Cisco Firepower extvmm:SwitchDelTask:dcName managed object property")
_CfprExtvmmSwitchDelTaskDcOrg_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskDcOrg_Object = MibTableColumn
cfprExtvmmSwitchDelTaskDcOrg = _CfprExtvmmSwitchDelTaskDcOrg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 6),
    _CfprExtvmmSwitchDelTaskDcOrg_Type()
)
cfprExtvmmSwitchDelTaskDcOrg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskDcOrg.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskDcOrg.setDescription("Cisco Firepower extvmm:SwitchDelTask:dcOrg managed object property")
_CfprExtvmmSwitchDelTaskDescr_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskDescr_Object = MibTableColumn
cfprExtvmmSwitchDelTaskDescr = _CfprExtvmmSwitchDelTaskDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 7),
    _CfprExtvmmSwitchDelTaskDescr_Type()
)
cfprExtvmmSwitchDelTaskDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskDescr.setDescription("Cisco Firepower extvmm:SwitchDelTask:descr managed object property")
_CfprExtvmmSwitchDelTaskExtKey_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskExtKey_Object = MibTableColumn
cfprExtvmmSwitchDelTaskExtKey = _CfprExtvmmSwitchDelTaskExtKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 8),
    _CfprExtvmmSwitchDelTaskExtKey_Type()
)
cfprExtvmmSwitchDelTaskExtKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskExtKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskExtKey.setDescription("Cisco Firepower extvmm:SwitchDelTask:extKey managed object property")
_CfprExtvmmSwitchDelTaskFsmDescr_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmDescr_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmDescr = _CfprExtvmmSwitchDelTaskFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 9),
    _CfprExtvmmSwitchDelTaskFsmDescr_Type()
)
cfprExtvmmSwitchDelTaskFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmDescr.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmDescr managed object property")
_CfprExtvmmSwitchDelTaskFsmPrev_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmPrev_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmPrev = _CfprExtvmmSwitchDelTaskFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 10),
    _CfprExtvmmSwitchDelTaskFsmPrev_Type()
)
cfprExtvmmSwitchDelTaskFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmPrev.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmPrev managed object property")
_CfprExtvmmSwitchDelTaskFsmProgr_Type = Gauge32
_CfprExtvmmSwitchDelTaskFsmProgr_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmProgr = _CfprExtvmmSwitchDelTaskFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 11),
    _CfprExtvmmSwitchDelTaskFsmProgr_Type()
)
cfprExtvmmSwitchDelTaskFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmProgr.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmProgr managed object property")
_CfprExtvmmSwitchDelTaskFsmRmtInvErrCode_Type = Gauge32
_CfprExtvmmSwitchDelTaskFsmRmtInvErrCode_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmRmtInvErrCode = _CfprExtvmmSwitchDelTaskFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 12),
    _CfprExtvmmSwitchDelTaskFsmRmtInvErrCode_Type()
)
cfprExtvmmSwitchDelTaskFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtInvErrCode.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmRmtInvErrCode managed object property")
_CfprExtvmmSwitchDelTaskFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmRmtInvErrDescr_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmRmtInvErrDescr = _CfprExtvmmSwitchDelTaskFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 13),
    _CfprExtvmmSwitchDelTaskFsmRmtInvErrDescr_Type()
)
cfprExtvmmSwitchDelTaskFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtInvErrDescr.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmRmtInvErrDescr managed object property")
_CfprExtvmmSwitchDelTaskFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmSwitchDelTaskFsmRmtInvRslt_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmRmtInvRslt = _CfprExtvmmSwitchDelTaskFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 14),
    _CfprExtvmmSwitchDelTaskFsmRmtInvRslt_Type()
)
cfprExtvmmSwitchDelTaskFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtInvRslt.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmRmtInvRslt managed object property")
_CfprExtvmmSwitchDelTaskFsmStageDescr_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmStageDescr_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageDescr = _CfprExtvmmSwitchDelTaskFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 15),
    _CfprExtvmmSwitchDelTaskFsmStageDescr_Type()
)
cfprExtvmmSwitchDelTaskFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageDescr.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmStageDescr managed object property")
_CfprExtvmmSwitchDelTaskFsmStamp_Type = DateAndTime
_CfprExtvmmSwitchDelTaskFsmStamp_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStamp = _CfprExtvmmSwitchDelTaskFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 16),
    _CfprExtvmmSwitchDelTaskFsmStamp_Type()
)
cfprExtvmmSwitchDelTaskFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStamp.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmStamp managed object property")
_CfprExtvmmSwitchDelTaskFsmStatus_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmStatus_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStatus = _CfprExtvmmSwitchDelTaskFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 17),
    _CfprExtvmmSwitchDelTaskFsmStatus_Type()
)
cfprExtvmmSwitchDelTaskFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStatus.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmStatus managed object property")
_CfprExtvmmSwitchDelTaskFsmTry_Type = Gauge32
_CfprExtvmmSwitchDelTaskFsmTry_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmTry = _CfprExtvmmSwitchDelTaskFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 18),
    _CfprExtvmmSwitchDelTaskFsmTry_Type()
)
cfprExtvmmSwitchDelTaskFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTry.setDescription("Cisco Firepower extvmm:SwitchDelTask:fsmTry managed object property")
_CfprExtvmmSwitchDelTaskHost_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskHost_Object = MibTableColumn
cfprExtvmmSwitchDelTaskHost = _CfprExtvmmSwitchDelTaskHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 19),
    _CfprExtvmmSwitchDelTaskHost_Type()
)
cfprExtvmmSwitchDelTaskHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskHost.setDescription("Cisco Firepower extvmm:SwitchDelTask:host managed object property")
_CfprExtvmmSwitchDelTaskIntId_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskIntId_Object = MibTableColumn
cfprExtvmmSwitchDelTaskIntId = _CfprExtvmmSwitchDelTaskIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 20),
    _CfprExtvmmSwitchDelTaskIntId_Type()
)
cfprExtvmmSwitchDelTaskIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskIntId.setDescription("Cisco Firepower extvmm:SwitchDelTask:intId managed object property")
_CfprExtvmmSwitchDelTaskKeyInst_Type = Gauge32
_CfprExtvmmSwitchDelTaskKeyInst_Object = MibTableColumn
cfprExtvmmSwitchDelTaskKeyInst = _CfprExtvmmSwitchDelTaskKeyInst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 21),
    _CfprExtvmmSwitchDelTaskKeyInst_Type()
)
cfprExtvmmSwitchDelTaskKeyInst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskKeyInst.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskKeyInst.setDescription("Cisco Firepower extvmm:SwitchDelTask:keyInst managed object property")
_CfprExtvmmSwitchDelTaskName_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskName_Object = MibTableColumn
cfprExtvmmSwitchDelTaskName = _CfprExtvmmSwitchDelTaskName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 22),
    _CfprExtvmmSwitchDelTaskName_Type()
)
cfprExtvmmSwitchDelTaskName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskName.setDescription("Cisco Firepower extvmm:SwitchDelTask:name managed object property")
_CfprExtvmmSwitchDelTaskOrgPath_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskOrgPath_Object = MibTableColumn
cfprExtvmmSwitchDelTaskOrgPath = _CfprExtvmmSwitchDelTaskOrgPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 23),
    _CfprExtvmmSwitchDelTaskOrgPath_Type()
)
cfprExtvmmSwitchDelTaskOrgPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskOrgPath.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskOrgPath.setDescription("Cisco Firepower extvmm:SwitchDelTask:orgPath managed object property")
_CfprExtvmmSwitchDelTaskPolicyLevel_Type = Gauge32
_CfprExtvmmSwitchDelTaskPolicyLevel_Object = MibTableColumn
cfprExtvmmSwitchDelTaskPolicyLevel = _CfprExtvmmSwitchDelTaskPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 24),
    _CfprExtvmmSwitchDelTaskPolicyLevel_Type()
)
cfprExtvmmSwitchDelTaskPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskPolicyLevel.setDescription("Cisco Firepower extvmm:SwitchDelTask:policyLevel managed object property")
_CfprExtvmmSwitchDelTaskPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprExtvmmSwitchDelTaskPolicyOwner_Object = MibTableColumn
cfprExtvmmSwitchDelTaskPolicyOwner = _CfprExtvmmSwitchDelTaskPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 25),
    _CfprExtvmmSwitchDelTaskPolicyOwner_Type()
)
cfprExtvmmSwitchDelTaskPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskPolicyOwner.setDescription("Cisco Firepower extvmm:SwitchDelTask:policyOwner managed object property")
_CfprExtvmmSwitchDelTaskPortValue_Type = Gauge32
_CfprExtvmmSwitchDelTaskPortValue_Object = MibTableColumn
cfprExtvmmSwitchDelTaskPortValue = _CfprExtvmmSwitchDelTaskPortValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 26),
    _CfprExtvmmSwitchDelTaskPortValue_Type()
)
cfprExtvmmSwitchDelTaskPortValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskPortValue.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskPortValue.setDescription("Cisco Firepower extvmm:SwitchDelTask:portValue managed object property")
_CfprExtvmmSwitchDelTaskProvIntId_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskProvIntId_Object = MibTableColumn
cfprExtvmmSwitchDelTaskProvIntId = _CfprExtvmmSwitchDelTaskProvIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 27),
    _CfprExtvmmSwitchDelTaskProvIntId_Type()
)
cfprExtvmmSwitchDelTaskProvIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskProvIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskProvIntId.setDescription("Cisco Firepower extvmm:SwitchDelTask:provIntId managed object property")
_CfprExtvmmSwitchDelTaskProvider_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskProvider_Object = MibTableColumn
cfprExtvmmSwitchDelTaskProvider = _CfprExtvmmSwitchDelTaskProvider_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 28),
    _CfprExtvmmSwitchDelTaskProvider_Type()
)
cfprExtvmmSwitchDelTaskProvider.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskProvider.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskProvider.setDescription("Cisco Firepower extvmm:SwitchDelTask:provider managed object property")
_CfprExtvmmSwitchDelTaskSwIntId_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskSwIntId_Object = MibTableColumn
cfprExtvmmSwitchDelTaskSwIntId = _CfprExtvmmSwitchDelTaskSwIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 29),
    _CfprExtvmmSwitchDelTaskSwIntId_Type()
)
cfprExtvmmSwitchDelTaskSwIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskSwIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskSwIntId.setDescription("Cisco Firepower extvmm:SwitchDelTask:swIntId managed object property")
_CfprExtvmmSwitchDelTaskSwName_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskSwName_Object = MibTableColumn
cfprExtvmmSwitchDelTaskSwName = _CfprExtvmmSwitchDelTaskSwName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 26, 1, 30),
    _CfprExtvmmSwitchDelTaskSwName_Type()
)
cfprExtvmmSwitchDelTaskSwName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskSwName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskSwName.setDescription("Cisco Firepower extvmm:SwitchDelTask:swName managed object property")
_CfprExtvmmSwitchDelTaskFsmTable_Object = MibTable
cfprExtvmmSwitchDelTaskFsmTable = _CfprExtvmmSwitchDelTaskFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27)
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTable.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm managed object table")
_CfprExtvmmSwitchDelTaskFsmEntry_Object = MibTableRow
cfprExtvmmSwitchDelTaskFsmEntry = _CfprExtvmmSwitchDelTaskFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1)
)
cfprExtvmmSwitchDelTaskFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmSwitchDelTaskFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmEntry.setDescription("Entry for the cfprExtvmmSwitchDelTaskFsmTable table.")
_CfprExtvmmSwitchDelTaskFsmInstanceId_Type = CfprManagedObjectId
_CfprExtvmmSwitchDelTaskFsmInstanceId_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmInstanceId = _CfprExtvmmSwitchDelTaskFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 1),
    _CfprExtvmmSwitchDelTaskFsmInstanceId_Type()
)
cfprExtvmmSwitchDelTaskFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmSwitchDelTaskFsmDn_Type = CfprManagedObjectDn
_CfprExtvmmSwitchDelTaskFsmDn_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmDn = _CfprExtvmmSwitchDelTaskFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 2),
    _CfprExtvmmSwitchDelTaskFsmDn_Type()
)
cfprExtvmmSwitchDelTaskFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmDn.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:dn managed object property")
_CfprExtvmmSwitchDelTaskFsmRn_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmRn_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmRn = _CfprExtvmmSwitchDelTaskFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 3),
    _CfprExtvmmSwitchDelTaskFsmRn_Type()
)
cfprExtvmmSwitchDelTaskFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRn.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:rn managed object property")
_CfprExtvmmSwitchDelTaskFsmCompletionTime_Type = DateAndTime
_CfprExtvmmSwitchDelTaskFsmCompletionTime_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmCompletionTime = _CfprExtvmmSwitchDelTaskFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 4),
    _CfprExtvmmSwitchDelTaskFsmCompletionTime_Type()
)
cfprExtvmmSwitchDelTaskFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmCompletionTime.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:completionTime managed object property")
_CfprExtvmmSwitchDelTaskFsmCurrentFsm_Type = CfprExtvmmSwitchDelTaskFsmCurrentFsm
_CfprExtvmmSwitchDelTaskFsmCurrentFsm_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmCurrentFsm = _CfprExtvmmSwitchDelTaskFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 5),
    _CfprExtvmmSwitchDelTaskFsmCurrentFsm_Type()
)
cfprExtvmmSwitchDelTaskFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmCurrentFsm.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:currentFsm managed object property")
_CfprExtvmmSwitchDelTaskFsmDescrData_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmDescrData_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmDescrData = _CfprExtvmmSwitchDelTaskFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 6),
    _CfprExtvmmSwitchDelTaskFsmDescrData_Type()
)
cfprExtvmmSwitchDelTaskFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmDescrData.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:descr managed object property")
_CfprExtvmmSwitchDelTaskFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmSwitchDelTaskFsmFsmStatus_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmFsmStatus = _CfprExtvmmSwitchDelTaskFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 7),
    _CfprExtvmmSwitchDelTaskFsmFsmStatus_Type()
)
cfprExtvmmSwitchDelTaskFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmFsmStatus.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:fsmStatus managed object property")
_CfprExtvmmSwitchDelTaskFsmProgress_Type = Gauge32
_CfprExtvmmSwitchDelTaskFsmProgress_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmProgress = _CfprExtvmmSwitchDelTaskFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 8),
    _CfprExtvmmSwitchDelTaskFsmProgress_Type()
)
cfprExtvmmSwitchDelTaskFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmProgress.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:progress managed object property")
_CfprExtvmmSwitchDelTaskFsmRmtErrCode_Type = Gauge32
_CfprExtvmmSwitchDelTaskFsmRmtErrCode_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmRmtErrCode = _CfprExtvmmSwitchDelTaskFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 9),
    _CfprExtvmmSwitchDelTaskFsmRmtErrCode_Type()
)
cfprExtvmmSwitchDelTaskFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtErrCode.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:rmtErrCode managed object property")
_CfprExtvmmSwitchDelTaskFsmRmtErrDescr_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmRmtErrDescr_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmRmtErrDescr = _CfprExtvmmSwitchDelTaskFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 10),
    _CfprExtvmmSwitchDelTaskFsmRmtErrDescr_Type()
)
cfprExtvmmSwitchDelTaskFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtErrDescr.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:rmtErrDescr managed object property")
_CfprExtvmmSwitchDelTaskFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprExtvmmSwitchDelTaskFsmRmtRslt_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmRmtRslt = _CfprExtvmmSwitchDelTaskFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 27, 1, 11),
    _CfprExtvmmSwitchDelTaskFsmRmtRslt_Type()
)
cfprExtvmmSwitchDelTaskFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmRmtRslt.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsm:rmtRslt managed object property")
_CfprExtvmmSwitchDelTaskFsmStageTable_Object = MibTable
cfprExtvmmSwitchDelTaskFsmStageTable = _CfprExtvmmSwitchDelTaskFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28)
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageTable.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmStage managed object table")
_CfprExtvmmSwitchDelTaskFsmStageEntry_Object = MibTableRow
cfprExtvmmSwitchDelTaskFsmStageEntry = _CfprExtvmmSwitchDelTaskFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1)
)
cfprExtvmmSwitchDelTaskFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmSwitchDelTaskFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageEntry.setDescription("Entry for the cfprExtvmmSwitchDelTaskFsmStageTable table.")
_CfprExtvmmSwitchDelTaskFsmStageInstanceId_Type = CfprManagedObjectId
_CfprExtvmmSwitchDelTaskFsmStageInstanceId_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageInstanceId = _CfprExtvmmSwitchDelTaskFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1, 1),
    _CfprExtvmmSwitchDelTaskFsmStageInstanceId_Type()
)
cfprExtvmmSwitchDelTaskFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmSwitchDelTaskFsmStageDn_Type = CfprManagedObjectDn
_CfprExtvmmSwitchDelTaskFsmStageDn_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageDn = _CfprExtvmmSwitchDelTaskFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1, 2),
    _CfprExtvmmSwitchDelTaskFsmStageDn_Type()
)
cfprExtvmmSwitchDelTaskFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageDn.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmStage:dn managed object property")
_CfprExtvmmSwitchDelTaskFsmStageRn_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmStageRn_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageRn = _CfprExtvmmSwitchDelTaskFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1, 3),
    _CfprExtvmmSwitchDelTaskFsmStageRn_Type()
)
cfprExtvmmSwitchDelTaskFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageRn.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmStage:rn managed object property")
_CfprExtvmmSwitchDelTaskFsmStageDescrData_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmStageDescrData_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageDescrData = _CfprExtvmmSwitchDelTaskFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1, 4),
    _CfprExtvmmSwitchDelTaskFsmStageDescrData_Type()
)
cfprExtvmmSwitchDelTaskFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageDescrData.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmStage:descr managed object property")
_CfprExtvmmSwitchDelTaskFsmStageLastUpdateTime_Type = DateAndTime
_CfprExtvmmSwitchDelTaskFsmStageLastUpdateTime_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageLastUpdateTime = _CfprExtvmmSwitchDelTaskFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1, 5),
    _CfprExtvmmSwitchDelTaskFsmStageLastUpdateTime_Type()
)
cfprExtvmmSwitchDelTaskFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageLastUpdateTime.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmStage:lastUpdateTime managed object property")
_CfprExtvmmSwitchDelTaskFsmStageName_Type = CfprExtvmmSwitchDelTaskFsmStageName
_CfprExtvmmSwitchDelTaskFsmStageName_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageName = _CfprExtvmmSwitchDelTaskFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1, 6),
    _CfprExtvmmSwitchDelTaskFsmStageName_Type()
)
cfprExtvmmSwitchDelTaskFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageName.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmStage:name managed object property")
_CfprExtvmmSwitchDelTaskFsmStageOrder_Type = Gauge32
_CfprExtvmmSwitchDelTaskFsmStageOrder_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageOrder = _CfprExtvmmSwitchDelTaskFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1, 7),
    _CfprExtvmmSwitchDelTaskFsmStageOrder_Type()
)
cfprExtvmmSwitchDelTaskFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageOrder.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmStage:order managed object property")
_CfprExtvmmSwitchDelTaskFsmStageRetry_Type = Gauge32
_CfprExtvmmSwitchDelTaskFsmStageRetry_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageRetry = _CfprExtvmmSwitchDelTaskFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1, 8),
    _CfprExtvmmSwitchDelTaskFsmStageRetry_Type()
)
cfprExtvmmSwitchDelTaskFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageRetry.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmStage:retry managed object property")
_CfprExtvmmSwitchDelTaskFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprExtvmmSwitchDelTaskFsmStageStageStatus_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmStageStageStatus = _CfprExtvmmSwitchDelTaskFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 28, 1, 9),
    _CfprExtvmmSwitchDelTaskFsmStageStageStatus_Type()
)
cfprExtvmmSwitchDelTaskFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmStageStageStatus.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmStage:stageStatus managed object property")
_CfprExtvmmSwitchDelTaskFsmTaskTable_Object = MibTable
cfprExtvmmSwitchDelTaskFsmTaskTable = _CfprExtvmmSwitchDelTaskFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 29)
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskTable.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmTask managed object table")
_CfprExtvmmSwitchDelTaskFsmTaskEntry_Object = MibTableRow
cfprExtvmmSwitchDelTaskFsmTaskEntry = _CfprExtvmmSwitchDelTaskFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 29, 1)
)
cfprExtvmmSwitchDelTaskFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmSwitchDelTaskFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskEntry.setDescription("Entry for the cfprExtvmmSwitchDelTaskFsmTaskTable table.")
_CfprExtvmmSwitchDelTaskFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprExtvmmSwitchDelTaskFsmTaskInstanceId_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmTaskInstanceId = _CfprExtvmmSwitchDelTaskFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 29, 1, 1),
    _CfprExtvmmSwitchDelTaskFsmTaskInstanceId_Type()
)
cfprExtvmmSwitchDelTaskFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmSwitchDelTaskFsmTaskDn_Type = CfprManagedObjectDn
_CfprExtvmmSwitchDelTaskFsmTaskDn_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmTaskDn = _CfprExtvmmSwitchDelTaskFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 29, 1, 2),
    _CfprExtvmmSwitchDelTaskFsmTaskDn_Type()
)
cfprExtvmmSwitchDelTaskFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskDn.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmTask:dn managed object property")
_CfprExtvmmSwitchDelTaskFsmTaskRn_Type = SnmpAdminString
_CfprExtvmmSwitchDelTaskFsmTaskRn_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmTaskRn = _CfprExtvmmSwitchDelTaskFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 29, 1, 3),
    _CfprExtvmmSwitchDelTaskFsmTaskRn_Type()
)
cfprExtvmmSwitchDelTaskFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskRn.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmTask:rn managed object property")
_CfprExtvmmSwitchDelTaskFsmTaskCompletion_Type = CfprFsmCompletion
_CfprExtvmmSwitchDelTaskFsmTaskCompletion_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmTaskCompletion = _CfprExtvmmSwitchDelTaskFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 29, 1, 4),
    _CfprExtvmmSwitchDelTaskFsmTaskCompletion_Type()
)
cfprExtvmmSwitchDelTaskFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskCompletion.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmTask:completion managed object property")
_CfprExtvmmSwitchDelTaskFsmTaskFlags_Type = CfprFsmFlags
_CfprExtvmmSwitchDelTaskFsmTaskFlags_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmTaskFlags = _CfprExtvmmSwitchDelTaskFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 29, 1, 5),
    _CfprExtvmmSwitchDelTaskFsmTaskFlags_Type()
)
cfprExtvmmSwitchDelTaskFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskFlags.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmTask:flags managed object property")
_CfprExtvmmSwitchDelTaskFsmTaskItem_Type = CfprExtvmmSwitchDelTaskFsmTaskItem
_CfprExtvmmSwitchDelTaskFsmTaskItem_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmTaskItem = _CfprExtvmmSwitchDelTaskFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 29, 1, 6),
    _CfprExtvmmSwitchDelTaskFsmTaskItem_Type()
)
cfprExtvmmSwitchDelTaskFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskItem.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmTask:item managed object property")
_CfprExtvmmSwitchDelTaskFsmTaskSeqId_Type = Gauge32
_CfprExtvmmSwitchDelTaskFsmTaskSeqId_Object = MibTableColumn
cfprExtvmmSwitchDelTaskFsmTaskSeqId = _CfprExtvmmSwitchDelTaskFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 29, 1, 7),
    _CfprExtvmmSwitchDelTaskFsmTaskSeqId_Type()
)
cfprExtvmmSwitchDelTaskFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchDelTaskFsmTaskSeqId.setDescription("Cisco Firepower extvmm:SwitchDelTaskFsmTask:seqId managed object property")
_CfprExtvmmSwitchSetTable_Object = MibTable
cfprExtvmmSwitchSetTable = _CfprExtvmmSwitchSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 30)
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetTable.setDescription("Cisco Firepower extvmm:SwitchSet managed object table")
_CfprExtvmmSwitchSetEntry_Object = MibTableRow
cfprExtvmmSwitchSetEntry = _CfprExtvmmSwitchSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 30, 1)
)
cfprExtvmmSwitchSetEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmSwitchSetInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetEntry.setDescription("Entry for the cfprExtvmmSwitchSetTable table.")
_CfprExtvmmSwitchSetInstanceId_Type = CfprManagedObjectId
_CfprExtvmmSwitchSetInstanceId_Object = MibTableColumn
cfprExtvmmSwitchSetInstanceId = _CfprExtvmmSwitchSetInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 30, 1, 1),
    _CfprExtvmmSwitchSetInstanceId_Type()
)
cfprExtvmmSwitchSetInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmSwitchSetDn_Type = CfprManagedObjectDn
_CfprExtvmmSwitchSetDn_Object = MibTableColumn
cfprExtvmmSwitchSetDn = _CfprExtvmmSwitchSetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 30, 1, 2),
    _CfprExtvmmSwitchSetDn_Type()
)
cfprExtvmmSwitchSetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetDn.setDescription("Cisco Firepower extvmm:SwitchSet:dn managed object property")
_CfprExtvmmSwitchSetRn_Type = SnmpAdminString
_CfprExtvmmSwitchSetRn_Object = MibTableColumn
cfprExtvmmSwitchSetRn = _CfprExtvmmSwitchSetRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 30, 1, 3),
    _CfprExtvmmSwitchSetRn_Type()
)
cfprExtvmmSwitchSetRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmSwitchSetRn.setDescription("Cisco Firepower extvmm:SwitchSet:rn managed object property")
_CfprExtvmmUpLinkPPTable_Object = MibTable
cfprExtvmmUpLinkPPTable = _CfprExtvmmUpLinkPPTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31)
)
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPTable.setDescription("Cisco Firepower extvmm:UpLinkPP managed object table")
_CfprExtvmmUpLinkPPEntry_Object = MibTableRow
cfprExtvmmUpLinkPPEntry = _CfprExtvmmUpLinkPPEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1)
)
cfprExtvmmUpLinkPPEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmUpLinkPPInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPEntry.setDescription("Entry for the cfprExtvmmUpLinkPPTable table.")
_CfprExtvmmUpLinkPPInstanceId_Type = CfprManagedObjectId
_CfprExtvmmUpLinkPPInstanceId_Object = MibTableColumn
cfprExtvmmUpLinkPPInstanceId = _CfprExtvmmUpLinkPPInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 1),
    _CfprExtvmmUpLinkPPInstanceId_Type()
)
cfprExtvmmUpLinkPPInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmUpLinkPPDn_Type = CfprManagedObjectDn
_CfprExtvmmUpLinkPPDn_Object = MibTableColumn
cfprExtvmmUpLinkPPDn = _CfprExtvmmUpLinkPPDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 2),
    _CfprExtvmmUpLinkPPDn_Type()
)
cfprExtvmmUpLinkPPDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPDn.setDescription("Cisco Firepower extvmm:UpLinkPP:dn managed object property")
_CfprExtvmmUpLinkPPRn_Type = SnmpAdminString
_CfprExtvmmUpLinkPPRn_Object = MibTableColumn
cfprExtvmmUpLinkPPRn = _CfprExtvmmUpLinkPPRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 3),
    _CfprExtvmmUpLinkPPRn_Type()
)
cfprExtvmmUpLinkPPRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPRn.setDescription("Cisco Firepower extvmm:UpLinkPP:rn managed object property")
_CfprExtvmmUpLinkPPDescr_Type = SnmpAdminString
_CfprExtvmmUpLinkPPDescr_Object = MibTableColumn
cfprExtvmmUpLinkPPDescr = _CfprExtvmmUpLinkPPDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 4),
    _CfprExtvmmUpLinkPPDescr_Type()
)
cfprExtvmmUpLinkPPDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPDescr.setDescription("Cisco Firepower extvmm:UpLinkPP:descr managed object property")
_CfprExtvmmUpLinkPPFltAggr_Type = Unsigned64
_CfprExtvmmUpLinkPPFltAggr_Object = MibTableColumn
cfprExtvmmUpLinkPPFltAggr = _CfprExtvmmUpLinkPPFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 5),
    _CfprExtvmmUpLinkPPFltAggr_Type()
)
cfprExtvmmUpLinkPPFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPFltAggr.setDescription("Cisco Firepower extvmm:UpLinkPP:fltAggr managed object property")
_CfprExtvmmUpLinkPPGuid_Type = SnmpAdminString
_CfprExtvmmUpLinkPPGuid_Object = MibTableColumn
cfprExtvmmUpLinkPPGuid = _CfprExtvmmUpLinkPPGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 6),
    _CfprExtvmmUpLinkPPGuid_Type()
)
cfprExtvmmUpLinkPPGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPGuid.setDescription("Cisco Firepower extvmm:UpLinkPP:guid managed object property")
_CfprExtvmmUpLinkPPIntId_Type = SnmpAdminString
_CfprExtvmmUpLinkPPIntId_Object = MibTableColumn
cfprExtvmmUpLinkPPIntId = _CfprExtvmmUpLinkPPIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 7),
    _CfprExtvmmUpLinkPPIntId_Type()
)
cfprExtvmmUpLinkPPIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPIntId.setDescription("Cisco Firepower extvmm:UpLinkPP:intId managed object property")
_CfprExtvmmUpLinkPPName_Type = SnmpAdminString
_CfprExtvmmUpLinkPPName_Object = MibTableColumn
cfprExtvmmUpLinkPPName = _CfprExtvmmUpLinkPPName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 8),
    _CfprExtvmmUpLinkPPName_Type()
)
cfprExtvmmUpLinkPPName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPName.setDescription("Cisco Firepower extvmm:UpLinkPP:name managed object property")
_CfprExtvmmUpLinkPPPolicyLevel_Type = Gauge32
_CfprExtvmmUpLinkPPPolicyLevel_Object = MibTableColumn
cfprExtvmmUpLinkPPPolicyLevel = _CfprExtvmmUpLinkPPPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 9),
    _CfprExtvmmUpLinkPPPolicyLevel_Type()
)
cfprExtvmmUpLinkPPPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPPolicyLevel.setDescription("Cisco Firepower extvmm:UpLinkPP:policyLevel managed object property")
_CfprExtvmmUpLinkPPPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprExtvmmUpLinkPPPolicyOwner_Object = MibTableColumn
cfprExtvmmUpLinkPPPolicyOwner = _CfprExtvmmUpLinkPPPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 10),
    _CfprExtvmmUpLinkPPPolicyOwner_Type()
)
cfprExtvmmUpLinkPPPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPPolicyOwner.setDescription("Cisco Firepower extvmm:UpLinkPP:policyOwner managed object property")
_CfprExtvmmUpLinkPPRefOperState_Type = CfprExtvmmRefOperState
_CfprExtvmmUpLinkPPRefOperState_Object = MibTableColumn
cfprExtvmmUpLinkPPRefOperState = _CfprExtvmmUpLinkPPRefOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 31, 1, 11),
    _CfprExtvmmUpLinkPPRefOperState_Type()
)
cfprExtvmmUpLinkPPRefOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPRefOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmUpLinkPPRefOperState.setDescription("Cisco Firepower extvmm:UpLinkPP:refOperState managed object property")
_CfprExtvmmVMNDRefTable_Object = MibTable
cfprExtvmmVMNDRefTable = _CfprExtvmmVMNDRefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32)
)
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefTable.setDescription("Cisco Firepower extvmm:VMNDRef managed object table")
_CfprExtvmmVMNDRefEntry_Object = MibTableRow
cfprExtvmmVMNDRefEntry = _CfprExtvmmVMNDRefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1)
)
cfprExtvmmVMNDRefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmVMNDRefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefEntry.setDescription("Entry for the cfprExtvmmVMNDRefTable table.")
_CfprExtvmmVMNDRefInstanceId_Type = CfprManagedObjectId
_CfprExtvmmVMNDRefInstanceId_Object = MibTableColumn
cfprExtvmmVMNDRefInstanceId = _CfprExtvmmVMNDRefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 1),
    _CfprExtvmmVMNDRefInstanceId_Type()
)
cfprExtvmmVMNDRefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmVMNDRefDn_Type = CfprManagedObjectDn
_CfprExtvmmVMNDRefDn_Object = MibTableColumn
cfprExtvmmVMNDRefDn = _CfprExtvmmVMNDRefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 2),
    _CfprExtvmmVMNDRefDn_Type()
)
cfprExtvmmVMNDRefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefDn.setDescription("Cisco Firepower extvmm:VMNDRef:dn managed object property")
_CfprExtvmmVMNDRefRn_Type = SnmpAdminString
_CfprExtvmmVMNDRefRn_Object = MibTableColumn
cfprExtvmmVMNDRefRn = _CfprExtvmmVMNDRefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 3),
    _CfprExtvmmVMNDRefRn_Type()
)
cfprExtvmmVMNDRefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefRn.setDescription("Cisco Firepower extvmm:VMNDRef:rn managed object property")
_CfprExtvmmVMNDRefConfigQualifier_Type = CfprExtvmmNetworkSetConfigQualifier
_CfprExtvmmVMNDRefConfigQualifier_Object = MibTableColumn
cfprExtvmmVMNDRefConfigQualifier = _CfprExtvmmVMNDRefConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 4),
    _CfprExtvmmVMNDRefConfigQualifier_Type()
)
cfprExtvmmVMNDRefConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefConfigQualifier.setDescription("Cisco Firepower extvmm:VMNDRef:configQualifier managed object property")
_CfprExtvmmVMNDRefDescr_Type = SnmpAdminString
_CfprExtvmmVMNDRefDescr_Object = MibTableColumn
cfprExtvmmVMNDRefDescr = _CfprExtvmmVMNDRefDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 5),
    _CfprExtvmmVMNDRefDescr_Type()
)
cfprExtvmmVMNDRefDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefDescr.setDescription("Cisco Firepower extvmm:VMNDRef:descr managed object property")
_CfprExtvmmVMNDRefFnDefName_Type = SnmpAdminString
_CfprExtvmmVMNDRefFnDefName_Object = MibTableColumn
cfprExtvmmVMNDRefFnDefName = _CfprExtvmmVMNDRefFnDefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 6),
    _CfprExtvmmVMNDRefFnDefName_Type()
)
cfprExtvmmVMNDRefFnDefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefFnDefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefFnDefName.setDescription("Cisco Firepower extvmm:VMNDRef:fnDefName managed object property")
_CfprExtvmmVMNDRefFnName_Type = SnmpAdminString
_CfprExtvmmVMNDRefFnName_Object = MibTableColumn
cfprExtvmmVMNDRefFnName = _CfprExtvmmVMNDRefFnName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 7),
    _CfprExtvmmVMNDRefFnName_Type()
)
cfprExtvmmVMNDRefFnName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefFnName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefFnName.setDescription("Cisco Firepower extvmm:VMNDRef:fnName managed object property")
_CfprExtvmmVMNDRefIntId_Type = SnmpAdminString
_CfprExtvmmVMNDRefIntId_Object = MibTableColumn
cfprExtvmmVMNDRefIntId = _CfprExtvmmVMNDRefIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 8),
    _CfprExtvmmVMNDRefIntId_Type()
)
cfprExtvmmVMNDRefIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefIntId.setDescription("Cisco Firepower extvmm:VMNDRef:intId managed object property")
_CfprExtvmmVMNDRefName_Type = SnmpAdminString
_CfprExtvmmVMNDRefName_Object = MibTableColumn
cfprExtvmmVMNDRefName = _CfprExtvmmVMNDRefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 9),
    _CfprExtvmmVMNDRefName_Type()
)
cfprExtvmmVMNDRefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefName.setDescription("Cisco Firepower extvmm:VMNDRef:name managed object property")
_CfprExtvmmVMNDRefOperVmNetworkDefName_Type = SnmpAdminString
_CfprExtvmmVMNDRefOperVmNetworkDefName_Object = MibTableColumn
cfprExtvmmVMNDRefOperVmNetworkDefName = _CfprExtvmmVMNDRefOperVmNetworkDefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 10),
    _CfprExtvmmVMNDRefOperVmNetworkDefName_Type()
)
cfprExtvmmVMNDRefOperVmNetworkDefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefOperVmNetworkDefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefOperVmNetworkDefName.setDescription("Cisco Firepower extvmm:VMNDRef:operVmNetworkDefName managed object property")
_CfprExtvmmVMNDRefPolicyLevel_Type = Gauge32
_CfprExtvmmVMNDRefPolicyLevel_Object = MibTableColumn
cfprExtvmmVMNDRefPolicyLevel = _CfprExtvmmVMNDRefPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 11),
    _CfprExtvmmVMNDRefPolicyLevel_Type()
)
cfprExtvmmVMNDRefPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefPolicyLevel.setDescription("Cisco Firepower extvmm:VMNDRef:policyLevel managed object property")
_CfprExtvmmVMNDRefPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprExtvmmVMNDRefPolicyOwner_Object = MibTableColumn
cfprExtvmmVMNDRefPolicyOwner = _CfprExtvmmVMNDRefPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 12),
    _CfprExtvmmVMNDRefPolicyOwner_Type()
)
cfprExtvmmVMNDRefPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefPolicyOwner.setDescription("Cisco Firepower extvmm:VMNDRef:policyOwner managed object property")
_CfprExtvmmVMNDRefVmNetworkDefName_Type = SnmpAdminString
_CfprExtvmmVMNDRefVmNetworkDefName_Object = MibTableColumn
cfprExtvmmVMNDRefVmNetworkDefName = _CfprExtvmmVMNDRefVmNetworkDefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 32, 1, 13),
    _CfprExtvmmVMNDRefVmNetworkDefName_Type()
)
cfprExtvmmVMNDRefVmNetworkDefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefVmNetworkDefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNDRefVmNetworkDefName.setDescription("Cisco Firepower extvmm:VMNDRef:vmNetworkDefName managed object property")
_CfprExtvmmVMNetworkTable_Object = MibTable
cfprExtvmmVMNetworkTable = _CfprExtvmmVMNetworkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33)
)
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkTable.setDescription("Cisco Firepower extvmm:VMNetwork managed object table")
_CfprExtvmmVMNetworkEntry_Object = MibTableRow
cfprExtvmmVMNetworkEntry = _CfprExtvmmVMNetworkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1)
)
cfprExtvmmVMNetworkEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmVMNetworkInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkEntry.setDescription("Entry for the cfprExtvmmVMNetworkTable table.")
_CfprExtvmmVMNetworkInstanceId_Type = CfprManagedObjectId
_CfprExtvmmVMNetworkInstanceId_Object = MibTableColumn
cfprExtvmmVMNetworkInstanceId = _CfprExtvmmVMNetworkInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 1),
    _CfprExtvmmVMNetworkInstanceId_Type()
)
cfprExtvmmVMNetworkInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmVMNetworkDn_Type = CfprManagedObjectDn
_CfprExtvmmVMNetworkDn_Object = MibTableColumn
cfprExtvmmVMNetworkDn = _CfprExtvmmVMNetworkDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 2),
    _CfprExtvmmVMNetworkDn_Type()
)
cfprExtvmmVMNetworkDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDn.setDescription("Cisco Firepower extvmm:VMNetwork:dn managed object property")
_CfprExtvmmVMNetworkRn_Type = SnmpAdminString
_CfprExtvmmVMNetworkRn_Object = MibTableColumn
cfprExtvmmVMNetworkRn = _CfprExtvmmVMNetworkRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 3),
    _CfprExtvmmVMNetworkRn_Type()
)
cfprExtvmmVMNetworkRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkRn.setDescription("Cisco Firepower extvmm:VMNetwork:rn managed object property")
_CfprExtvmmVMNetworkDescr_Type = SnmpAdminString
_CfprExtvmmVMNetworkDescr_Object = MibTableColumn
cfprExtvmmVMNetworkDescr = _CfprExtvmmVMNetworkDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 4),
    _CfprExtvmmVMNetworkDescr_Type()
)
cfprExtvmmVMNetworkDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDescr.setDescription("Cisco Firepower extvmm:VMNetwork:descr managed object property")
_CfprExtvmmVMNetworkFabricNetworkName_Type = SnmpAdminString
_CfprExtvmmVMNetworkFabricNetworkName_Object = MibTableColumn
cfprExtvmmVMNetworkFabricNetworkName = _CfprExtvmmVMNetworkFabricNetworkName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 5),
    _CfprExtvmmVMNetworkFabricNetworkName_Type()
)
cfprExtvmmVMNetworkFabricNetworkName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkFabricNetworkName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkFabricNetworkName.setDescription("Cisco Firepower extvmm:VMNetwork:fabricNetworkName managed object property")
_CfprExtvmmVMNetworkFltAggr_Type = Unsigned64
_CfprExtvmmVMNetworkFltAggr_Object = MibTableColumn
cfprExtvmmVMNetworkFltAggr = _CfprExtvmmVMNetworkFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 6),
    _CfprExtvmmVMNetworkFltAggr_Type()
)
cfprExtvmmVMNetworkFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkFltAggr.setDescription("Cisco Firepower extvmm:VMNetwork:fltAggr managed object property")
_CfprExtvmmVMNetworkGuid_Type = SnmpAdminString
_CfprExtvmmVMNetworkGuid_Object = MibTableColumn
cfprExtvmmVMNetworkGuid = _CfprExtvmmVMNetworkGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 7),
    _CfprExtvmmVMNetworkGuid_Type()
)
cfprExtvmmVMNetworkGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkGuid.setDescription("Cisco Firepower extvmm:VMNetwork:guid managed object property")
_CfprExtvmmVMNetworkIntId_Type = SnmpAdminString
_CfprExtvmmVMNetworkIntId_Object = MibTableColumn
cfprExtvmmVMNetworkIntId = _CfprExtvmmVMNetworkIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 8),
    _CfprExtvmmVMNetworkIntId_Type()
)
cfprExtvmmVMNetworkIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkIntId.setDescription("Cisco Firepower extvmm:VMNetwork:intId managed object property")
_CfprExtvmmVMNetworkName_Type = SnmpAdminString
_CfprExtvmmVMNetworkName_Object = MibTableColumn
cfprExtvmmVMNetworkName = _CfprExtvmmVMNetworkName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 9),
    _CfprExtvmmVMNetworkName_Type()
)
cfprExtvmmVMNetworkName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkName.setDescription("Cisco Firepower extvmm:VMNetwork:name managed object property")
_CfprExtvmmVMNetworkOperFabricNetworkName_Type = SnmpAdminString
_CfprExtvmmVMNetworkOperFabricNetworkName_Object = MibTableColumn
cfprExtvmmVMNetworkOperFabricNetworkName = _CfprExtvmmVMNetworkOperFabricNetworkName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 10),
    _CfprExtvmmVMNetworkOperFabricNetworkName_Type()
)
cfprExtvmmVMNetworkOperFabricNetworkName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkOperFabricNetworkName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkOperFabricNetworkName.setDescription("Cisco Firepower extvmm:VMNetwork:operFabricNetworkName managed object property")
_CfprExtvmmVMNetworkPolicyLevel_Type = Gauge32
_CfprExtvmmVMNetworkPolicyLevel_Object = MibTableColumn
cfprExtvmmVMNetworkPolicyLevel = _CfprExtvmmVMNetworkPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 11),
    _CfprExtvmmVMNetworkPolicyLevel_Type()
)
cfprExtvmmVMNetworkPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkPolicyLevel.setDescription("Cisco Firepower extvmm:VMNetwork:policyLevel managed object property")
_CfprExtvmmVMNetworkPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprExtvmmVMNetworkPolicyOwner_Object = MibTableColumn
cfprExtvmmVMNetworkPolicyOwner = _CfprExtvmmVMNetworkPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 33, 1, 12),
    _CfprExtvmmVMNetworkPolicyOwner_Type()
)
cfprExtvmmVMNetworkPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkPolicyOwner.setDescription("Cisco Firepower extvmm:VMNetwork:policyOwner managed object property")
_CfprExtvmmVMNetworkDefinitionTable_Object = MibTable
cfprExtvmmVMNetworkDefinitionTable = _CfprExtvmmVMNetworkDefinitionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34)
)
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionTable.setDescription("Cisco Firepower extvmm:VMNetworkDefinition managed object table")
_CfprExtvmmVMNetworkDefinitionEntry_Object = MibTableRow
cfprExtvmmVMNetworkDefinitionEntry = _CfprExtvmmVMNetworkDefinitionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1)
)
cfprExtvmmVMNetworkDefinitionEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmVMNetworkDefinitionInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionEntry.setDescription("Entry for the cfprExtvmmVMNetworkDefinitionTable table.")
_CfprExtvmmVMNetworkDefinitionInstanceId_Type = CfprManagedObjectId
_CfprExtvmmVMNetworkDefinitionInstanceId_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionInstanceId = _CfprExtvmmVMNetworkDefinitionInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 1),
    _CfprExtvmmVMNetworkDefinitionInstanceId_Type()
)
cfprExtvmmVMNetworkDefinitionInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmVMNetworkDefinitionDn_Type = CfprManagedObjectDn
_CfprExtvmmVMNetworkDefinitionDn_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionDn = _CfprExtvmmVMNetworkDefinitionDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 2),
    _CfprExtvmmVMNetworkDefinitionDn_Type()
)
cfprExtvmmVMNetworkDefinitionDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionDn.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:dn managed object property")
_CfprExtvmmVMNetworkDefinitionRn_Type = SnmpAdminString
_CfprExtvmmVMNetworkDefinitionRn_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionRn = _CfprExtvmmVMNetworkDefinitionRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 3),
    _CfprExtvmmVMNetworkDefinitionRn_Type()
)
cfprExtvmmVMNetworkDefinitionRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionRn.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:rn managed object property")
_CfprExtvmmVMNetworkDefinitionDescr_Type = SnmpAdminString
_CfprExtvmmVMNetworkDefinitionDescr_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionDescr = _CfprExtvmmVMNetworkDefinitionDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 4),
    _CfprExtvmmVMNetworkDefinitionDescr_Type()
)
cfprExtvmmVMNetworkDefinitionDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionDescr.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:descr managed object property")
_CfprExtvmmVMNetworkDefinitionExtIpPoolName_Type = SnmpAdminString
_CfprExtvmmVMNetworkDefinitionExtIpPoolName_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionExtIpPoolName = _CfprExtvmmVMNetworkDefinitionExtIpPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 5),
    _CfprExtvmmVMNetworkDefinitionExtIpPoolName_Type()
)
cfprExtvmmVMNetworkDefinitionExtIpPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionExtIpPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionExtIpPoolName.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:extIpPoolName managed object property")
_CfprExtvmmVMNetworkDefinitionGuid_Type = SnmpAdminString
_CfprExtvmmVMNetworkDefinitionGuid_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionGuid = _CfprExtvmmVMNetworkDefinitionGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 6),
    _CfprExtvmmVMNetworkDefinitionGuid_Type()
)
cfprExtvmmVMNetworkDefinitionGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionGuid.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:guid managed object property")
_CfprExtvmmVMNetworkDefinitionIntId_Type = SnmpAdminString
_CfprExtvmmVMNetworkDefinitionIntId_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionIntId = _CfprExtvmmVMNetworkDefinitionIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 7),
    _CfprExtvmmVMNetworkDefinitionIntId_Type()
)
cfprExtvmmVMNetworkDefinitionIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionIntId.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:intId managed object property")
_CfprExtvmmVMNetworkDefinitionIpPoolGuid_Type = SnmpAdminString
_CfprExtvmmVMNetworkDefinitionIpPoolGuid_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionIpPoolGuid = _CfprExtvmmVMNetworkDefinitionIpPoolGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 8),
    _CfprExtvmmVMNetworkDefinitionIpPoolGuid_Type()
)
cfprExtvmmVMNetworkDefinitionIpPoolGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionIpPoolGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionIpPoolGuid.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:ipPoolGuid managed object property")
_CfprExtvmmVMNetworkDefinitionMaxPorts_Type = Gauge32
_CfprExtvmmVMNetworkDefinitionMaxPorts_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionMaxPorts = _CfprExtvmmVMNetworkDefinitionMaxPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 9),
    _CfprExtvmmVMNetworkDefinitionMaxPorts_Type()
)
cfprExtvmmVMNetworkDefinitionMaxPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionMaxPorts.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionMaxPorts.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:maxPorts managed object property")
_CfprExtvmmVMNetworkDefinitionName_Type = SnmpAdminString
_CfprExtvmmVMNetworkDefinitionName_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionName = _CfprExtvmmVMNetworkDefinitionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 10),
    _CfprExtvmmVMNetworkDefinitionName_Type()
)
cfprExtvmmVMNetworkDefinitionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionName.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:name managed object property")
_CfprExtvmmVMNetworkDefinitionOperExtIpPoolName_Type = SnmpAdminString
_CfprExtvmmVMNetworkDefinitionOperExtIpPoolName_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionOperExtIpPoolName = _CfprExtvmmVMNetworkDefinitionOperExtIpPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 11),
    _CfprExtvmmVMNetworkDefinitionOperExtIpPoolName_Type()
)
cfprExtvmmVMNetworkDefinitionOperExtIpPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionOperExtIpPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionOperExtIpPoolName.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:operExtIpPoolName managed object property")
_CfprExtvmmVMNetworkDefinitionPolicyLevel_Type = Gauge32
_CfprExtvmmVMNetworkDefinitionPolicyLevel_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionPolicyLevel = _CfprExtvmmVMNetworkDefinitionPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 12),
    _CfprExtvmmVMNetworkDefinitionPolicyLevel_Type()
)
cfprExtvmmVMNetworkDefinitionPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionPolicyLevel.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:policyLevel managed object property")
_CfprExtvmmVMNetworkDefinitionPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprExtvmmVMNetworkDefinitionPolicyOwner_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionPolicyOwner = _CfprExtvmmVMNetworkDefinitionPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 13),
    _CfprExtvmmVMNetworkDefinitionPolicyOwner_Type()
)
cfprExtvmmVMNetworkDefinitionPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionPolicyOwner.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:policyOwner managed object property")
_CfprExtvmmVMNetworkDefinitionPrimaryVlanId_Type = Gauge32
_CfprExtvmmVMNetworkDefinitionPrimaryVlanId_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionPrimaryVlanId = _CfprExtvmmVMNetworkDefinitionPrimaryVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 14),
    _CfprExtvmmVMNetworkDefinitionPrimaryVlanId_Type()
)
cfprExtvmmVMNetworkDefinitionPrimaryVlanId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionPrimaryVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionPrimaryVlanId.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:primaryVlanId managed object property")
_CfprExtvmmVMNetworkDefinitionRefOperState_Type = CfprExtvmmRefOperState
_CfprExtvmmVMNetworkDefinitionRefOperState_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionRefOperState = _CfprExtvmmVMNetworkDefinitionRefOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 15),
    _CfprExtvmmVMNetworkDefinitionRefOperState_Type()
)
cfprExtvmmVMNetworkDefinitionRefOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionRefOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionRefOperState.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:refOperState managed object property")
_CfprExtvmmVMNetworkDefinitionVlanName_Type = SnmpAdminString
_CfprExtvmmVMNetworkDefinitionVlanName_Object = MibTableColumn
cfprExtvmmVMNetworkDefinitionVlanName = _CfprExtvmmVMNetworkDefinitionVlanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 34, 1, 16),
    _CfprExtvmmVMNetworkDefinitionVlanName_Type()
)
cfprExtvmmVMNetworkDefinitionVlanName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionVlanName.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkDefinitionVlanName.setDescription("Cisco Firepower extvmm:VMNetworkDefinition:vlanName managed object property")
_CfprExtvmmVMNetworkSetsTable_Object = MibTable
cfprExtvmmVMNetworkSetsTable = _CfprExtvmmVMNetworkSetsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 35)
)
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsTable.setDescription("Cisco Firepower extvmm:VMNetworkSets managed object table")
_CfprExtvmmVMNetworkSetsEntry_Object = MibTableRow
cfprExtvmmVMNetworkSetsEntry = _CfprExtvmmVMNetworkSetsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 35, 1)
)
cfprExtvmmVMNetworkSetsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-EXTVMM-MIB", "cfprExtvmmVMNetworkSetsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsEntry.setDescription("Entry for the cfprExtvmmVMNetworkSetsTable table.")
_CfprExtvmmVMNetworkSetsInstanceId_Type = CfprManagedObjectId
_CfprExtvmmVMNetworkSetsInstanceId_Object = MibTableColumn
cfprExtvmmVMNetworkSetsInstanceId = _CfprExtvmmVMNetworkSetsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 35, 1, 1),
    _CfprExtvmmVMNetworkSetsInstanceId_Type()
)
cfprExtvmmVMNetworkSetsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprExtvmmVMNetworkSetsDn_Type = CfprManagedObjectDn
_CfprExtvmmVMNetworkSetsDn_Object = MibTableColumn
cfprExtvmmVMNetworkSetsDn = _CfprExtvmmVMNetworkSetsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 35, 1, 2),
    _CfprExtvmmVMNetworkSetsDn_Type()
)
cfprExtvmmVMNetworkSetsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsDn.setDescription("Cisco Firepower extvmm:VMNetworkSets:dn managed object property")
_CfprExtvmmVMNetworkSetsRn_Type = SnmpAdminString
_CfprExtvmmVMNetworkSetsRn_Object = MibTableColumn
cfprExtvmmVMNetworkSetsRn = _CfprExtvmmVMNetworkSetsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 35, 1, 3),
    _CfprExtvmmVMNetworkSetsRn_Type()
)
cfprExtvmmVMNetworkSetsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsRn.setDescription("Cisco Firepower extvmm:VMNetworkSets:rn managed object property")
_CfprExtvmmVMNetworkSetsFltAggr_Type = Unsigned64
_CfprExtvmmVMNetworkSetsFltAggr_Object = MibTableColumn
cfprExtvmmVMNetworkSetsFltAggr = _CfprExtvmmVMNetworkSetsFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 35, 1, 4),
    _CfprExtvmmVMNetworkSetsFltAggr_Type()
)
cfprExtvmmVMNetworkSetsFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsFltAggr.setDescription("Cisco Firepower extvmm:VMNetworkSets:fltAggr managed object property")
_CfprExtvmmVMNetworkSetsGenNum_Type = Gauge32
_CfprExtvmmVMNetworkSetsGenNum_Object = MibTableColumn
cfprExtvmmVMNetworkSetsGenNum = _CfprExtvmmVMNetworkSetsGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 25, 35, 1, 5),
    _CfprExtvmmVMNetworkSetsGenNum_Type()
)
cfprExtvmmVMNetworkSetsGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsGenNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprExtvmmVMNetworkSetsGenNum.setDescription("Cisco Firepower extvmm:VMNetworkSets:genNum managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-EXTVMM-MIB",
    **{"cfprExtvmmObjects": cfprExtvmmObjects,
       "cfprExtvmmEpTable": cfprExtvmmEpTable,
       "cfprExtvmmEpEntry": cfprExtvmmEpEntry,
       "cfprExtvmmEpInstanceId": cfprExtvmmEpInstanceId,
       "cfprExtvmmEpDn": cfprExtvmmEpDn,
       "cfprExtvmmEpRn": cfprExtvmmEpRn,
       "cfprExtvmmEpFsmDescr": cfprExtvmmEpFsmDescr,
       "cfprExtvmmEpFsmPrev": cfprExtvmmEpFsmPrev,
       "cfprExtvmmEpFsmProgr": cfprExtvmmEpFsmProgr,
       "cfprExtvmmEpFsmRmtInvErrCode": cfprExtvmmEpFsmRmtInvErrCode,
       "cfprExtvmmEpFsmRmtInvErrDescr": cfprExtvmmEpFsmRmtInvErrDescr,
       "cfprExtvmmEpFsmRmtInvRslt": cfprExtvmmEpFsmRmtInvRslt,
       "cfprExtvmmEpFsmStageDescr": cfprExtvmmEpFsmStageDescr,
       "cfprExtvmmEpFsmStamp": cfprExtvmmEpFsmStamp,
       "cfprExtvmmEpFsmStatus": cfprExtvmmEpFsmStatus,
       "cfprExtvmmEpFsmTry": cfprExtvmmEpFsmTry,
       "cfprExtvmmEpGenNum": cfprExtvmmEpGenNum,
       "cfprExtvmmEpFsmTable": cfprExtvmmEpFsmTable,
       "cfprExtvmmEpFsmEntry": cfprExtvmmEpFsmEntry,
       "cfprExtvmmEpFsmInstanceId": cfprExtvmmEpFsmInstanceId,
       "cfprExtvmmEpFsmDn": cfprExtvmmEpFsmDn,
       "cfprExtvmmEpFsmRn": cfprExtvmmEpFsmRn,
       "cfprExtvmmEpFsmCompletionTime": cfprExtvmmEpFsmCompletionTime,
       "cfprExtvmmEpFsmCurrentFsm": cfprExtvmmEpFsmCurrentFsm,
       "cfprExtvmmEpFsmDescrData": cfprExtvmmEpFsmDescrData,
       "cfprExtvmmEpFsmFsmStatus": cfprExtvmmEpFsmFsmStatus,
       "cfprExtvmmEpFsmProgress": cfprExtvmmEpFsmProgress,
       "cfprExtvmmEpFsmRmtErrCode": cfprExtvmmEpFsmRmtErrCode,
       "cfprExtvmmEpFsmRmtErrDescr": cfprExtvmmEpFsmRmtErrDescr,
       "cfprExtvmmEpFsmRmtRslt": cfprExtvmmEpFsmRmtRslt,
       "cfprExtvmmEpFsmStageTable": cfprExtvmmEpFsmStageTable,
       "cfprExtvmmEpFsmStageEntry": cfprExtvmmEpFsmStageEntry,
       "cfprExtvmmEpFsmStageInstanceId": cfprExtvmmEpFsmStageInstanceId,
       "cfprExtvmmEpFsmStageDn": cfprExtvmmEpFsmStageDn,
       "cfprExtvmmEpFsmStageRn": cfprExtvmmEpFsmStageRn,
       "cfprExtvmmEpFsmStageDescrData": cfprExtvmmEpFsmStageDescrData,
       "cfprExtvmmEpFsmStageLastUpdateTime": cfprExtvmmEpFsmStageLastUpdateTime,
       "cfprExtvmmEpFsmStageName": cfprExtvmmEpFsmStageName,
       "cfprExtvmmEpFsmStageOrder": cfprExtvmmEpFsmStageOrder,
       "cfprExtvmmEpFsmStageRetry": cfprExtvmmEpFsmStageRetry,
       "cfprExtvmmEpFsmStageStageStatus": cfprExtvmmEpFsmStageStageStatus,
       "cfprExtvmmEpFsmTaskTable": cfprExtvmmEpFsmTaskTable,
       "cfprExtvmmEpFsmTaskEntry": cfprExtvmmEpFsmTaskEntry,
       "cfprExtvmmEpFsmTaskInstanceId": cfprExtvmmEpFsmTaskInstanceId,
       "cfprExtvmmEpFsmTaskDn": cfprExtvmmEpFsmTaskDn,
       "cfprExtvmmEpFsmTaskRn": cfprExtvmmEpFsmTaskRn,
       "cfprExtvmmEpFsmTaskCompletion": cfprExtvmmEpFsmTaskCompletion,
       "cfprExtvmmEpFsmTaskFlags": cfprExtvmmEpFsmTaskFlags,
       "cfprExtvmmEpFsmTaskItem": cfprExtvmmEpFsmTaskItem,
       "cfprExtvmmEpFsmTaskSeqId": cfprExtvmmEpFsmTaskSeqId,
       "cfprExtvmmFNDReferenceTable": cfprExtvmmFNDReferenceTable,
       "cfprExtvmmFNDReferenceEntry": cfprExtvmmFNDReferenceEntry,
       "cfprExtvmmFNDReferenceInstanceId": cfprExtvmmFNDReferenceInstanceId,
       "cfprExtvmmFNDReferenceDn": cfprExtvmmFNDReferenceDn,
       "cfprExtvmmFNDReferenceRn": cfprExtvmmFNDReferenceRn,
       "cfprExtvmmFNDReferenceDescr": cfprExtvmmFNDReferenceDescr,
       "cfprExtvmmFNDReferenceFnDefName": cfprExtvmmFNDReferenceFnDefName,
       "cfprExtvmmFNDReferenceIntId": cfprExtvmmFNDReferenceIntId,
       "cfprExtvmmFNDReferenceName": cfprExtvmmFNDReferenceName,
       "cfprExtvmmFNDReferenceOperFnDefName": cfprExtvmmFNDReferenceOperFnDefName,
       "cfprExtvmmFNDReferencePolicyLevel": cfprExtvmmFNDReferencePolicyLevel,
       "cfprExtvmmFNDReferencePolicyOwner": cfprExtvmmFNDReferencePolicyOwner,
       "cfprExtvmmFabricNetworkTable": cfprExtvmmFabricNetworkTable,
       "cfprExtvmmFabricNetworkEntry": cfprExtvmmFabricNetworkEntry,
       "cfprExtvmmFabricNetworkInstanceId": cfprExtvmmFabricNetworkInstanceId,
       "cfprExtvmmFabricNetworkDn": cfprExtvmmFabricNetworkDn,
       "cfprExtvmmFabricNetworkRn": cfprExtvmmFabricNetworkRn,
       "cfprExtvmmFabricNetworkDescr": cfprExtvmmFabricNetworkDescr,
       "cfprExtvmmFabricNetworkGuid": cfprExtvmmFabricNetworkGuid,
       "cfprExtvmmFabricNetworkIntId": cfprExtvmmFabricNetworkIntId,
       "cfprExtvmmFabricNetworkName": cfprExtvmmFabricNetworkName,
       "cfprExtvmmFabricNetworkNetworkType": cfprExtvmmFabricNetworkNetworkType,
       "cfprExtvmmFabricNetworkPolicyLevel": cfprExtvmmFabricNetworkPolicyLevel,
       "cfprExtvmmFabricNetworkPolicyOwner": cfprExtvmmFabricNetworkPolicyOwner,
       "cfprExtvmmFabricNetworkRefOperState": cfprExtvmmFabricNetworkRefOperState,
       "cfprExtvmmFabricNetworkDefinitionTable": cfprExtvmmFabricNetworkDefinitionTable,
       "cfprExtvmmFabricNetworkDefinitionEntry": cfprExtvmmFabricNetworkDefinitionEntry,
       "cfprExtvmmFabricNetworkDefinitionInstanceId": cfprExtvmmFabricNetworkDefinitionInstanceId,
       "cfprExtvmmFabricNetworkDefinitionDn": cfprExtvmmFabricNetworkDefinitionDn,
       "cfprExtvmmFabricNetworkDefinitionRn": cfprExtvmmFabricNetworkDefinitionRn,
       "cfprExtvmmFabricNetworkDefinitionAllowedVnicType": cfprExtvmmFabricNetworkDefinitionAllowedVnicType,
       "cfprExtvmmFabricNetworkDefinitionDescr": cfprExtvmmFabricNetworkDefinitionDescr,
       "cfprExtvmmFabricNetworkDefinitionGuid": cfprExtvmmFabricNetworkDefinitionGuid,
       "cfprExtvmmFabricNetworkDefinitionIntId": cfprExtvmmFabricNetworkDefinitionIntId,
       "cfprExtvmmFabricNetworkDefinitionName": cfprExtvmmFabricNetworkDefinitionName,
       "cfprExtvmmFabricNetworkDefinitionPolicyLevel": cfprExtvmmFabricNetworkDefinitionPolicyLevel,
       "cfprExtvmmFabricNetworkDefinitionPolicyOwner": cfprExtvmmFabricNetworkDefinitionPolicyOwner,
       "cfprExtvmmFabricNetworkDefinitionPrimaryVlanId": cfprExtvmmFabricNetworkDefinitionPrimaryVlanId,
       "cfprExtvmmFabricNetworkDefinitionRefOperState": cfprExtvmmFabricNetworkDefinitionRefOperState,
       "cfprExtvmmKeyInstTable": cfprExtvmmKeyInstTable,
       "cfprExtvmmKeyInstEntry": cfprExtvmmKeyInstEntry,
       "cfprExtvmmKeyInstInstanceId": cfprExtvmmKeyInstInstanceId,
       "cfprExtvmmKeyInstDn": cfprExtvmmKeyInstDn,
       "cfprExtvmmKeyInstRn": cfprExtvmmKeyInstRn,
       "cfprExtvmmKeyInstInst": cfprExtvmmKeyInstInst,
       "cfprExtvmmKeyInstKey": cfprExtvmmKeyInstKey,
       "cfprExtvmmKeyRingTable": cfprExtvmmKeyRingTable,
       "cfprExtvmmKeyRingEntry": cfprExtvmmKeyRingEntry,
       "cfprExtvmmKeyRingInstanceId": cfprExtvmmKeyRingInstanceId,
       "cfprExtvmmKeyRingDn": cfprExtvmmKeyRingDn,
       "cfprExtvmmKeyRingRn": cfprExtvmmKeyRingRn,
       "cfprExtvmmKeyRingCertFile": cfprExtvmmKeyRingCertFile,
       "cfprExtvmmKeyRingLocation": cfprExtvmmKeyRingLocation,
       "cfprExtvmmKeyRingName": cfprExtvmmKeyRingName,
       "cfprExtvmmKeyRingPath": cfprExtvmmKeyRingPath,
       "cfprExtvmmKeyStoreTable": cfprExtvmmKeyStoreTable,
       "cfprExtvmmKeyStoreEntry": cfprExtvmmKeyStoreEntry,
       "cfprExtvmmKeyStoreInstanceId": cfprExtvmmKeyStoreInstanceId,
       "cfprExtvmmKeyStoreDn": cfprExtvmmKeyStoreDn,
       "cfprExtvmmKeyStoreRn": cfprExtvmmKeyStoreRn,
       "cfprExtvmmKeyStoreFsmDescr": cfprExtvmmKeyStoreFsmDescr,
       "cfprExtvmmKeyStoreFsmPrev": cfprExtvmmKeyStoreFsmPrev,
       "cfprExtvmmKeyStoreFsmProgr": cfprExtvmmKeyStoreFsmProgr,
       "cfprExtvmmKeyStoreFsmRmtInvErrCode": cfprExtvmmKeyStoreFsmRmtInvErrCode,
       "cfprExtvmmKeyStoreFsmRmtInvErrDescr": cfprExtvmmKeyStoreFsmRmtInvErrDescr,
       "cfprExtvmmKeyStoreFsmRmtInvRslt": cfprExtvmmKeyStoreFsmRmtInvRslt,
       "cfprExtvmmKeyStoreFsmStageDescr": cfprExtvmmKeyStoreFsmStageDescr,
       "cfprExtvmmKeyStoreFsmStamp": cfprExtvmmKeyStoreFsmStamp,
       "cfprExtvmmKeyStoreFsmStatus": cfprExtvmmKeyStoreFsmStatus,
       "cfprExtvmmKeyStoreFsmTry": cfprExtvmmKeyStoreFsmTry,
       "cfprExtvmmKeyStoreFsmTable": cfprExtvmmKeyStoreFsmTable,
       "cfprExtvmmKeyStoreFsmEntry": cfprExtvmmKeyStoreFsmEntry,
       "cfprExtvmmKeyStoreFsmInstanceId": cfprExtvmmKeyStoreFsmInstanceId,
       "cfprExtvmmKeyStoreFsmDn": cfprExtvmmKeyStoreFsmDn,
       "cfprExtvmmKeyStoreFsmRn": cfprExtvmmKeyStoreFsmRn,
       "cfprExtvmmKeyStoreFsmCompletionTime": cfprExtvmmKeyStoreFsmCompletionTime,
       "cfprExtvmmKeyStoreFsmCurrentFsm": cfprExtvmmKeyStoreFsmCurrentFsm,
       "cfprExtvmmKeyStoreFsmDescrData": cfprExtvmmKeyStoreFsmDescrData,
       "cfprExtvmmKeyStoreFsmFsmStatus": cfprExtvmmKeyStoreFsmFsmStatus,
       "cfprExtvmmKeyStoreFsmProgress": cfprExtvmmKeyStoreFsmProgress,
       "cfprExtvmmKeyStoreFsmRmtErrCode": cfprExtvmmKeyStoreFsmRmtErrCode,
       "cfprExtvmmKeyStoreFsmRmtErrDescr": cfprExtvmmKeyStoreFsmRmtErrDescr,
       "cfprExtvmmKeyStoreFsmRmtRslt": cfprExtvmmKeyStoreFsmRmtRslt,
       "cfprExtvmmKeyStoreFsmStageTable": cfprExtvmmKeyStoreFsmStageTable,
       "cfprExtvmmKeyStoreFsmStageEntry": cfprExtvmmKeyStoreFsmStageEntry,
       "cfprExtvmmKeyStoreFsmStageInstanceId": cfprExtvmmKeyStoreFsmStageInstanceId,
       "cfprExtvmmKeyStoreFsmStageDn": cfprExtvmmKeyStoreFsmStageDn,
       "cfprExtvmmKeyStoreFsmStageRn": cfprExtvmmKeyStoreFsmStageRn,
       "cfprExtvmmKeyStoreFsmStageDescrData": cfprExtvmmKeyStoreFsmStageDescrData,
       "cfprExtvmmKeyStoreFsmStageLastUpdateTime": cfprExtvmmKeyStoreFsmStageLastUpdateTime,
       "cfprExtvmmKeyStoreFsmStageName": cfprExtvmmKeyStoreFsmStageName,
       "cfprExtvmmKeyStoreFsmStageOrder": cfprExtvmmKeyStoreFsmStageOrder,
       "cfprExtvmmKeyStoreFsmStageRetry": cfprExtvmmKeyStoreFsmStageRetry,
       "cfprExtvmmKeyStoreFsmStageStageStatus": cfprExtvmmKeyStoreFsmStageStageStatus,
       "cfprExtvmmKeyStoreFsmTaskTable": cfprExtvmmKeyStoreFsmTaskTable,
       "cfprExtvmmKeyStoreFsmTaskEntry": cfprExtvmmKeyStoreFsmTaskEntry,
       "cfprExtvmmKeyStoreFsmTaskInstanceId": cfprExtvmmKeyStoreFsmTaskInstanceId,
       "cfprExtvmmKeyStoreFsmTaskDn": cfprExtvmmKeyStoreFsmTaskDn,
       "cfprExtvmmKeyStoreFsmTaskRn": cfprExtvmmKeyStoreFsmTaskRn,
       "cfprExtvmmKeyStoreFsmTaskCompletion": cfprExtvmmKeyStoreFsmTaskCompletion,
       "cfprExtvmmKeyStoreFsmTaskFlags": cfprExtvmmKeyStoreFsmTaskFlags,
       "cfprExtvmmKeyStoreFsmTaskItem": cfprExtvmmKeyStoreFsmTaskItem,
       "cfprExtvmmKeyStoreFsmTaskSeqId": cfprExtvmmKeyStoreFsmTaskSeqId,
       "cfprExtvmmMasterExtKeyTable": cfprExtvmmMasterExtKeyTable,
       "cfprExtvmmMasterExtKeyEntry": cfprExtvmmMasterExtKeyEntry,
       "cfprExtvmmMasterExtKeyInstanceId": cfprExtvmmMasterExtKeyInstanceId,
       "cfprExtvmmMasterExtKeyDn": cfprExtvmmMasterExtKeyDn,
       "cfprExtvmmMasterExtKeyRn": cfprExtvmmMasterExtKeyRn,
       "cfprExtvmmMasterExtKeyFsmDescr": cfprExtvmmMasterExtKeyFsmDescr,
       "cfprExtvmmMasterExtKeyFsmPrev": cfprExtvmmMasterExtKeyFsmPrev,
       "cfprExtvmmMasterExtKeyFsmProgr": cfprExtvmmMasterExtKeyFsmProgr,
       "cfprExtvmmMasterExtKeyFsmRmtInvErrCode": cfprExtvmmMasterExtKeyFsmRmtInvErrCode,
       "cfprExtvmmMasterExtKeyFsmRmtInvErrDescr": cfprExtvmmMasterExtKeyFsmRmtInvErrDescr,
       "cfprExtvmmMasterExtKeyFsmRmtInvRslt": cfprExtvmmMasterExtKeyFsmRmtInvRslt,
       "cfprExtvmmMasterExtKeyFsmStageDescr": cfprExtvmmMasterExtKeyFsmStageDescr,
       "cfprExtvmmMasterExtKeyFsmStamp": cfprExtvmmMasterExtKeyFsmStamp,
       "cfprExtvmmMasterExtKeyFsmStatus": cfprExtvmmMasterExtKeyFsmStatus,
       "cfprExtvmmMasterExtKeyFsmTry": cfprExtvmmMasterExtKeyFsmTry,
       "cfprExtvmmMasterExtKeyKey": cfprExtvmmMasterExtKeyKey,
       "cfprExtvmmMasterExtKeyFsmTable": cfprExtvmmMasterExtKeyFsmTable,
       "cfprExtvmmMasterExtKeyFsmEntry": cfprExtvmmMasterExtKeyFsmEntry,
       "cfprExtvmmMasterExtKeyFsmInstanceId": cfprExtvmmMasterExtKeyFsmInstanceId,
       "cfprExtvmmMasterExtKeyFsmDn": cfprExtvmmMasterExtKeyFsmDn,
       "cfprExtvmmMasterExtKeyFsmRn": cfprExtvmmMasterExtKeyFsmRn,
       "cfprExtvmmMasterExtKeyFsmCompletionTime": cfprExtvmmMasterExtKeyFsmCompletionTime,
       "cfprExtvmmMasterExtKeyFsmCurrentFsm": cfprExtvmmMasterExtKeyFsmCurrentFsm,
       "cfprExtvmmMasterExtKeyFsmDescrData": cfprExtvmmMasterExtKeyFsmDescrData,
       "cfprExtvmmMasterExtKeyFsmFsmStatus": cfprExtvmmMasterExtKeyFsmFsmStatus,
       "cfprExtvmmMasterExtKeyFsmProgress": cfprExtvmmMasterExtKeyFsmProgress,
       "cfprExtvmmMasterExtKeyFsmRmtErrCode": cfprExtvmmMasterExtKeyFsmRmtErrCode,
       "cfprExtvmmMasterExtKeyFsmRmtErrDescr": cfprExtvmmMasterExtKeyFsmRmtErrDescr,
       "cfprExtvmmMasterExtKeyFsmRmtRslt": cfprExtvmmMasterExtKeyFsmRmtRslt,
       "cfprExtvmmMasterExtKeyFsmStageTable": cfprExtvmmMasterExtKeyFsmStageTable,
       "cfprExtvmmMasterExtKeyFsmStageEntry": cfprExtvmmMasterExtKeyFsmStageEntry,
       "cfprExtvmmMasterExtKeyFsmStageInstanceId": cfprExtvmmMasterExtKeyFsmStageInstanceId,
       "cfprExtvmmMasterExtKeyFsmStageDn": cfprExtvmmMasterExtKeyFsmStageDn,
       "cfprExtvmmMasterExtKeyFsmStageRn": cfprExtvmmMasterExtKeyFsmStageRn,
       "cfprExtvmmMasterExtKeyFsmStageDescrData": cfprExtvmmMasterExtKeyFsmStageDescrData,
       "cfprExtvmmMasterExtKeyFsmStageLastUpdateTime": cfprExtvmmMasterExtKeyFsmStageLastUpdateTime,
       "cfprExtvmmMasterExtKeyFsmStageName": cfprExtvmmMasterExtKeyFsmStageName,
       "cfprExtvmmMasterExtKeyFsmStageOrder": cfprExtvmmMasterExtKeyFsmStageOrder,
       "cfprExtvmmMasterExtKeyFsmStageRetry": cfprExtvmmMasterExtKeyFsmStageRetry,
       "cfprExtvmmMasterExtKeyFsmStageStageStatus": cfprExtvmmMasterExtKeyFsmStageStageStatus,
       "cfprExtvmmMasterExtKeyFsmTaskTable": cfprExtvmmMasterExtKeyFsmTaskTable,
       "cfprExtvmmMasterExtKeyFsmTaskEntry": cfprExtvmmMasterExtKeyFsmTaskEntry,
       "cfprExtvmmMasterExtKeyFsmTaskInstanceId": cfprExtvmmMasterExtKeyFsmTaskInstanceId,
       "cfprExtvmmMasterExtKeyFsmTaskDn": cfprExtvmmMasterExtKeyFsmTaskDn,
       "cfprExtvmmMasterExtKeyFsmTaskRn": cfprExtvmmMasterExtKeyFsmTaskRn,
       "cfprExtvmmMasterExtKeyFsmTaskCompletion": cfprExtvmmMasterExtKeyFsmTaskCompletion,
       "cfprExtvmmMasterExtKeyFsmTaskFlags": cfprExtvmmMasterExtKeyFsmTaskFlags,
       "cfprExtvmmMasterExtKeyFsmTaskItem": cfprExtvmmMasterExtKeyFsmTaskItem,
       "cfprExtvmmMasterExtKeyFsmTaskSeqId": cfprExtvmmMasterExtKeyFsmTaskSeqId,
       "cfprExtvmmNetworkSetsTable": cfprExtvmmNetworkSetsTable,
       "cfprExtvmmNetworkSetsEntry": cfprExtvmmNetworkSetsEntry,
       "cfprExtvmmNetworkSetsInstanceId": cfprExtvmmNetworkSetsInstanceId,
       "cfprExtvmmNetworkSetsDn": cfprExtvmmNetworkSetsDn,
       "cfprExtvmmNetworkSetsRn": cfprExtvmmNetworkSetsRn,
       "cfprExtvmmNetworkSetsFltAggr": cfprExtvmmNetworkSetsFltAggr,
       "cfprExtvmmNetworkSetsFsmDescr": cfprExtvmmNetworkSetsFsmDescr,
       "cfprExtvmmNetworkSetsFsmPrev": cfprExtvmmNetworkSetsFsmPrev,
       "cfprExtvmmNetworkSetsFsmProgr": cfprExtvmmNetworkSetsFsmProgr,
       "cfprExtvmmNetworkSetsFsmRmtInvErrCode": cfprExtvmmNetworkSetsFsmRmtInvErrCode,
       "cfprExtvmmNetworkSetsFsmRmtInvErrDescr": cfprExtvmmNetworkSetsFsmRmtInvErrDescr,
       "cfprExtvmmNetworkSetsFsmRmtInvRslt": cfprExtvmmNetworkSetsFsmRmtInvRslt,
       "cfprExtvmmNetworkSetsFsmStageDescr": cfprExtvmmNetworkSetsFsmStageDescr,
       "cfprExtvmmNetworkSetsFsmStamp": cfprExtvmmNetworkSetsFsmStamp,
       "cfprExtvmmNetworkSetsFsmStatus": cfprExtvmmNetworkSetsFsmStatus,
       "cfprExtvmmNetworkSetsFsmTry": cfprExtvmmNetworkSetsFsmTry,
       "cfprExtvmmNetworkSetsGenNum": cfprExtvmmNetworkSetsGenNum,
       "cfprExtvmmNetworkSetsFsmTable": cfprExtvmmNetworkSetsFsmTable,
       "cfprExtvmmNetworkSetsFsmEntry": cfprExtvmmNetworkSetsFsmEntry,
       "cfprExtvmmNetworkSetsFsmInstanceId": cfprExtvmmNetworkSetsFsmInstanceId,
       "cfprExtvmmNetworkSetsFsmDn": cfprExtvmmNetworkSetsFsmDn,
       "cfprExtvmmNetworkSetsFsmRn": cfprExtvmmNetworkSetsFsmRn,
       "cfprExtvmmNetworkSetsFsmCompletionTime": cfprExtvmmNetworkSetsFsmCompletionTime,
       "cfprExtvmmNetworkSetsFsmCurrentFsm": cfprExtvmmNetworkSetsFsmCurrentFsm,
       "cfprExtvmmNetworkSetsFsmDescrData": cfprExtvmmNetworkSetsFsmDescrData,
       "cfprExtvmmNetworkSetsFsmFsmStatus": cfprExtvmmNetworkSetsFsmFsmStatus,
       "cfprExtvmmNetworkSetsFsmProgress": cfprExtvmmNetworkSetsFsmProgress,
       "cfprExtvmmNetworkSetsFsmRmtErrCode": cfprExtvmmNetworkSetsFsmRmtErrCode,
       "cfprExtvmmNetworkSetsFsmRmtErrDescr": cfprExtvmmNetworkSetsFsmRmtErrDescr,
       "cfprExtvmmNetworkSetsFsmRmtRslt": cfprExtvmmNetworkSetsFsmRmtRslt,
       "cfprExtvmmNetworkSetsFsmStageTable": cfprExtvmmNetworkSetsFsmStageTable,
       "cfprExtvmmNetworkSetsFsmStageEntry": cfprExtvmmNetworkSetsFsmStageEntry,
       "cfprExtvmmNetworkSetsFsmStageInstanceId": cfprExtvmmNetworkSetsFsmStageInstanceId,
       "cfprExtvmmNetworkSetsFsmStageDn": cfprExtvmmNetworkSetsFsmStageDn,
       "cfprExtvmmNetworkSetsFsmStageRn": cfprExtvmmNetworkSetsFsmStageRn,
       "cfprExtvmmNetworkSetsFsmStageDescrData": cfprExtvmmNetworkSetsFsmStageDescrData,
       "cfprExtvmmNetworkSetsFsmStageLastUpdateTime": cfprExtvmmNetworkSetsFsmStageLastUpdateTime,
       "cfprExtvmmNetworkSetsFsmStageName": cfprExtvmmNetworkSetsFsmStageName,
       "cfprExtvmmNetworkSetsFsmStageOrder": cfprExtvmmNetworkSetsFsmStageOrder,
       "cfprExtvmmNetworkSetsFsmStageRetry": cfprExtvmmNetworkSetsFsmStageRetry,
       "cfprExtvmmNetworkSetsFsmStageStageStatus": cfprExtvmmNetworkSetsFsmStageStageStatus,
       "cfprExtvmmNetworkSetsFsmTaskTable": cfprExtvmmNetworkSetsFsmTaskTable,
       "cfprExtvmmNetworkSetsFsmTaskEntry": cfprExtvmmNetworkSetsFsmTaskEntry,
       "cfprExtvmmNetworkSetsFsmTaskInstanceId": cfprExtvmmNetworkSetsFsmTaskInstanceId,
       "cfprExtvmmNetworkSetsFsmTaskDn": cfprExtvmmNetworkSetsFsmTaskDn,
       "cfprExtvmmNetworkSetsFsmTaskRn": cfprExtvmmNetworkSetsFsmTaskRn,
       "cfprExtvmmNetworkSetsFsmTaskCompletion": cfprExtvmmNetworkSetsFsmTaskCompletion,
       "cfprExtvmmNetworkSetsFsmTaskFlags": cfprExtvmmNetworkSetsFsmTaskFlags,
       "cfprExtvmmNetworkSetsFsmTaskItem": cfprExtvmmNetworkSetsFsmTaskItem,
       "cfprExtvmmNetworkSetsFsmTaskSeqId": cfprExtvmmNetworkSetsFsmTaskSeqId,
       "cfprExtvmmProviderTable": cfprExtvmmProviderTable,
       "cfprExtvmmProviderEntry": cfprExtvmmProviderEntry,
       "cfprExtvmmProviderInstanceId": cfprExtvmmProviderInstanceId,
       "cfprExtvmmProviderDn": cfprExtvmmProviderDn,
       "cfprExtvmmProviderRn": cfprExtvmmProviderRn,
       "cfprExtvmmProviderCert": cfprExtvmmProviderCert,
       "cfprExtvmmProviderDescr": cfprExtvmmProviderDescr,
       "cfprExtvmmProviderFsmDescr": cfprExtvmmProviderFsmDescr,
       "cfprExtvmmProviderFsmPrev": cfprExtvmmProviderFsmPrev,
       "cfprExtvmmProviderFsmProgr": cfprExtvmmProviderFsmProgr,
       "cfprExtvmmProviderFsmRmtInvErrCode": cfprExtvmmProviderFsmRmtInvErrCode,
       "cfprExtvmmProviderFsmRmtInvErrDescr": cfprExtvmmProviderFsmRmtInvErrDescr,
       "cfprExtvmmProviderFsmRmtInvRslt": cfprExtvmmProviderFsmRmtInvRslt,
       "cfprExtvmmProviderFsmStageDescr": cfprExtvmmProviderFsmStageDescr,
       "cfprExtvmmProviderFsmStamp": cfprExtvmmProviderFsmStamp,
       "cfprExtvmmProviderFsmStatus": cfprExtvmmProviderFsmStatus,
       "cfprExtvmmProviderFsmTry": cfprExtvmmProviderFsmTry,
       "cfprExtvmmProviderHost": cfprExtvmmProviderHost,
       "cfprExtvmmProviderIntId": cfprExtvmmProviderIntId,
       "cfprExtvmmProviderKey": cfprExtvmmProviderKey,
       "cfprExtvmmProviderName": cfprExtvmmProviderName,
       "cfprExtvmmProviderPolicyLevel": cfprExtvmmProviderPolicyLevel,
       "cfprExtvmmProviderPolicyOwner": cfprExtvmmProviderPolicyOwner,
       "cfprExtvmmProviderPortValue": cfprExtvmmProviderPortValue,
       "cfprExtvmmProviderUuid": cfprExtvmmProviderUuid,
       "cfprExtvmmProviderVendorType": cfprExtvmmProviderVendorType,
       "cfprExtvmmProviderVer": cfprExtvmmProviderVer,
       "cfprExtvmmProviderVerRaw": cfprExtvmmProviderVerRaw,
       "cfprExtvmmProviderFsmTable": cfprExtvmmProviderFsmTable,
       "cfprExtvmmProviderFsmEntry": cfprExtvmmProviderFsmEntry,
       "cfprExtvmmProviderFsmInstanceId": cfprExtvmmProviderFsmInstanceId,
       "cfprExtvmmProviderFsmDn": cfprExtvmmProviderFsmDn,
       "cfprExtvmmProviderFsmRn": cfprExtvmmProviderFsmRn,
       "cfprExtvmmProviderFsmCompletionTime": cfprExtvmmProviderFsmCompletionTime,
       "cfprExtvmmProviderFsmCurrentFsm": cfprExtvmmProviderFsmCurrentFsm,
       "cfprExtvmmProviderFsmDescrData": cfprExtvmmProviderFsmDescrData,
       "cfprExtvmmProviderFsmFsmStatus": cfprExtvmmProviderFsmFsmStatus,
       "cfprExtvmmProviderFsmProgress": cfprExtvmmProviderFsmProgress,
       "cfprExtvmmProviderFsmRmtErrCode": cfprExtvmmProviderFsmRmtErrCode,
       "cfprExtvmmProviderFsmRmtErrDescr": cfprExtvmmProviderFsmRmtErrDescr,
       "cfprExtvmmProviderFsmRmtRslt": cfprExtvmmProviderFsmRmtRslt,
       "cfprExtvmmProviderFsmStageTable": cfprExtvmmProviderFsmStageTable,
       "cfprExtvmmProviderFsmStageEntry": cfprExtvmmProviderFsmStageEntry,
       "cfprExtvmmProviderFsmStageInstanceId": cfprExtvmmProviderFsmStageInstanceId,
       "cfprExtvmmProviderFsmStageDn": cfprExtvmmProviderFsmStageDn,
       "cfprExtvmmProviderFsmStageRn": cfprExtvmmProviderFsmStageRn,
       "cfprExtvmmProviderFsmStageDescrData": cfprExtvmmProviderFsmStageDescrData,
       "cfprExtvmmProviderFsmStageLastUpdateTime": cfprExtvmmProviderFsmStageLastUpdateTime,
       "cfprExtvmmProviderFsmStageName": cfprExtvmmProviderFsmStageName,
       "cfprExtvmmProviderFsmStageOrder": cfprExtvmmProviderFsmStageOrder,
       "cfprExtvmmProviderFsmStageRetry": cfprExtvmmProviderFsmStageRetry,
       "cfprExtvmmProviderFsmStageStageStatus": cfprExtvmmProviderFsmStageStageStatus,
       "cfprExtvmmProviderFsmTaskTable": cfprExtvmmProviderFsmTaskTable,
       "cfprExtvmmProviderFsmTaskEntry": cfprExtvmmProviderFsmTaskEntry,
       "cfprExtvmmProviderFsmTaskInstanceId": cfprExtvmmProviderFsmTaskInstanceId,
       "cfprExtvmmProviderFsmTaskDn": cfprExtvmmProviderFsmTaskDn,
       "cfprExtvmmProviderFsmTaskRn": cfprExtvmmProviderFsmTaskRn,
       "cfprExtvmmProviderFsmTaskCompletion": cfprExtvmmProviderFsmTaskCompletion,
       "cfprExtvmmProviderFsmTaskFlags": cfprExtvmmProviderFsmTaskFlags,
       "cfprExtvmmProviderFsmTaskItem": cfprExtvmmProviderFsmTaskItem,
       "cfprExtvmmProviderFsmTaskSeqId": cfprExtvmmProviderFsmTaskSeqId,
       "cfprExtvmmSwitchDelTaskTable": cfprExtvmmSwitchDelTaskTable,
       "cfprExtvmmSwitchDelTaskEntry": cfprExtvmmSwitchDelTaskEntry,
       "cfprExtvmmSwitchDelTaskInstanceId": cfprExtvmmSwitchDelTaskInstanceId,
       "cfprExtvmmSwitchDelTaskDn": cfprExtvmmSwitchDelTaskDn,
       "cfprExtvmmSwitchDelTaskRn": cfprExtvmmSwitchDelTaskRn,
       "cfprExtvmmSwitchDelTaskCertFile": cfprExtvmmSwitchDelTaskCertFile,
       "cfprExtvmmSwitchDelTaskDcName": cfprExtvmmSwitchDelTaskDcName,
       "cfprExtvmmSwitchDelTaskDcOrg": cfprExtvmmSwitchDelTaskDcOrg,
       "cfprExtvmmSwitchDelTaskDescr": cfprExtvmmSwitchDelTaskDescr,
       "cfprExtvmmSwitchDelTaskExtKey": cfprExtvmmSwitchDelTaskExtKey,
       "cfprExtvmmSwitchDelTaskFsmDescr": cfprExtvmmSwitchDelTaskFsmDescr,
       "cfprExtvmmSwitchDelTaskFsmPrev": cfprExtvmmSwitchDelTaskFsmPrev,
       "cfprExtvmmSwitchDelTaskFsmProgr": cfprExtvmmSwitchDelTaskFsmProgr,
       "cfprExtvmmSwitchDelTaskFsmRmtInvErrCode": cfprExtvmmSwitchDelTaskFsmRmtInvErrCode,
       "cfprExtvmmSwitchDelTaskFsmRmtInvErrDescr": cfprExtvmmSwitchDelTaskFsmRmtInvErrDescr,
       "cfprExtvmmSwitchDelTaskFsmRmtInvRslt": cfprExtvmmSwitchDelTaskFsmRmtInvRslt,
       "cfprExtvmmSwitchDelTaskFsmStageDescr": cfprExtvmmSwitchDelTaskFsmStageDescr,
       "cfprExtvmmSwitchDelTaskFsmStamp": cfprExtvmmSwitchDelTaskFsmStamp,
       "cfprExtvmmSwitchDelTaskFsmStatus": cfprExtvmmSwitchDelTaskFsmStatus,
       "cfprExtvmmSwitchDelTaskFsmTry": cfprExtvmmSwitchDelTaskFsmTry,
       "cfprExtvmmSwitchDelTaskHost": cfprExtvmmSwitchDelTaskHost,
       "cfprExtvmmSwitchDelTaskIntId": cfprExtvmmSwitchDelTaskIntId,
       "cfprExtvmmSwitchDelTaskKeyInst": cfprExtvmmSwitchDelTaskKeyInst,
       "cfprExtvmmSwitchDelTaskName": cfprExtvmmSwitchDelTaskName,
       "cfprExtvmmSwitchDelTaskOrgPath": cfprExtvmmSwitchDelTaskOrgPath,
       "cfprExtvmmSwitchDelTaskPolicyLevel": cfprExtvmmSwitchDelTaskPolicyLevel,
       "cfprExtvmmSwitchDelTaskPolicyOwner": cfprExtvmmSwitchDelTaskPolicyOwner,
       "cfprExtvmmSwitchDelTaskPortValue": cfprExtvmmSwitchDelTaskPortValue,
       "cfprExtvmmSwitchDelTaskProvIntId": cfprExtvmmSwitchDelTaskProvIntId,
       "cfprExtvmmSwitchDelTaskProvider": cfprExtvmmSwitchDelTaskProvider,
       "cfprExtvmmSwitchDelTaskSwIntId": cfprExtvmmSwitchDelTaskSwIntId,
       "cfprExtvmmSwitchDelTaskSwName": cfprExtvmmSwitchDelTaskSwName,
       "cfprExtvmmSwitchDelTaskFsmTable": cfprExtvmmSwitchDelTaskFsmTable,
       "cfprExtvmmSwitchDelTaskFsmEntry": cfprExtvmmSwitchDelTaskFsmEntry,
       "cfprExtvmmSwitchDelTaskFsmInstanceId": cfprExtvmmSwitchDelTaskFsmInstanceId,
       "cfprExtvmmSwitchDelTaskFsmDn": cfprExtvmmSwitchDelTaskFsmDn,
       "cfprExtvmmSwitchDelTaskFsmRn": cfprExtvmmSwitchDelTaskFsmRn,
       "cfprExtvmmSwitchDelTaskFsmCompletionTime": cfprExtvmmSwitchDelTaskFsmCompletionTime,
       "cfprExtvmmSwitchDelTaskFsmCurrentFsm": cfprExtvmmSwitchDelTaskFsmCurrentFsm,
       "cfprExtvmmSwitchDelTaskFsmDescrData": cfprExtvmmSwitchDelTaskFsmDescrData,
       "cfprExtvmmSwitchDelTaskFsmFsmStatus": cfprExtvmmSwitchDelTaskFsmFsmStatus,
       "cfprExtvmmSwitchDelTaskFsmProgress": cfprExtvmmSwitchDelTaskFsmProgress,
       "cfprExtvmmSwitchDelTaskFsmRmtErrCode": cfprExtvmmSwitchDelTaskFsmRmtErrCode,
       "cfprExtvmmSwitchDelTaskFsmRmtErrDescr": cfprExtvmmSwitchDelTaskFsmRmtErrDescr,
       "cfprExtvmmSwitchDelTaskFsmRmtRslt": cfprExtvmmSwitchDelTaskFsmRmtRslt,
       "cfprExtvmmSwitchDelTaskFsmStageTable": cfprExtvmmSwitchDelTaskFsmStageTable,
       "cfprExtvmmSwitchDelTaskFsmStageEntry": cfprExtvmmSwitchDelTaskFsmStageEntry,
       "cfprExtvmmSwitchDelTaskFsmStageInstanceId": cfprExtvmmSwitchDelTaskFsmStageInstanceId,
       "cfprExtvmmSwitchDelTaskFsmStageDn": cfprExtvmmSwitchDelTaskFsmStageDn,
       "cfprExtvmmSwitchDelTaskFsmStageRn": cfprExtvmmSwitchDelTaskFsmStageRn,
       "cfprExtvmmSwitchDelTaskFsmStageDescrData": cfprExtvmmSwitchDelTaskFsmStageDescrData,
       "cfprExtvmmSwitchDelTaskFsmStageLastUpdateTime": cfprExtvmmSwitchDelTaskFsmStageLastUpdateTime,
       "cfprExtvmmSwitchDelTaskFsmStageName": cfprExtvmmSwitchDelTaskFsmStageName,
       "cfprExtvmmSwitchDelTaskFsmStageOrder": cfprExtvmmSwitchDelTaskFsmStageOrder,
       "cfprExtvmmSwitchDelTaskFsmStageRetry": cfprExtvmmSwitchDelTaskFsmStageRetry,
       "cfprExtvmmSwitchDelTaskFsmStageStageStatus": cfprExtvmmSwitchDelTaskFsmStageStageStatus,
       "cfprExtvmmSwitchDelTaskFsmTaskTable": cfprExtvmmSwitchDelTaskFsmTaskTable,
       "cfprExtvmmSwitchDelTaskFsmTaskEntry": cfprExtvmmSwitchDelTaskFsmTaskEntry,
       "cfprExtvmmSwitchDelTaskFsmTaskInstanceId": cfprExtvmmSwitchDelTaskFsmTaskInstanceId,
       "cfprExtvmmSwitchDelTaskFsmTaskDn": cfprExtvmmSwitchDelTaskFsmTaskDn,
       "cfprExtvmmSwitchDelTaskFsmTaskRn": cfprExtvmmSwitchDelTaskFsmTaskRn,
       "cfprExtvmmSwitchDelTaskFsmTaskCompletion": cfprExtvmmSwitchDelTaskFsmTaskCompletion,
       "cfprExtvmmSwitchDelTaskFsmTaskFlags": cfprExtvmmSwitchDelTaskFsmTaskFlags,
       "cfprExtvmmSwitchDelTaskFsmTaskItem": cfprExtvmmSwitchDelTaskFsmTaskItem,
       "cfprExtvmmSwitchDelTaskFsmTaskSeqId": cfprExtvmmSwitchDelTaskFsmTaskSeqId,
       "cfprExtvmmSwitchSetTable": cfprExtvmmSwitchSetTable,
       "cfprExtvmmSwitchSetEntry": cfprExtvmmSwitchSetEntry,
       "cfprExtvmmSwitchSetInstanceId": cfprExtvmmSwitchSetInstanceId,
       "cfprExtvmmSwitchSetDn": cfprExtvmmSwitchSetDn,
       "cfprExtvmmSwitchSetRn": cfprExtvmmSwitchSetRn,
       "cfprExtvmmUpLinkPPTable": cfprExtvmmUpLinkPPTable,
       "cfprExtvmmUpLinkPPEntry": cfprExtvmmUpLinkPPEntry,
       "cfprExtvmmUpLinkPPInstanceId": cfprExtvmmUpLinkPPInstanceId,
       "cfprExtvmmUpLinkPPDn": cfprExtvmmUpLinkPPDn,
       "cfprExtvmmUpLinkPPRn": cfprExtvmmUpLinkPPRn,
       "cfprExtvmmUpLinkPPDescr": cfprExtvmmUpLinkPPDescr,
       "cfprExtvmmUpLinkPPFltAggr": cfprExtvmmUpLinkPPFltAggr,
       "cfprExtvmmUpLinkPPGuid": cfprExtvmmUpLinkPPGuid,
       "cfprExtvmmUpLinkPPIntId": cfprExtvmmUpLinkPPIntId,
       "cfprExtvmmUpLinkPPName": cfprExtvmmUpLinkPPName,
       "cfprExtvmmUpLinkPPPolicyLevel": cfprExtvmmUpLinkPPPolicyLevel,
       "cfprExtvmmUpLinkPPPolicyOwner": cfprExtvmmUpLinkPPPolicyOwner,
       "cfprExtvmmUpLinkPPRefOperState": cfprExtvmmUpLinkPPRefOperState,
       "cfprExtvmmVMNDRefTable": cfprExtvmmVMNDRefTable,
       "cfprExtvmmVMNDRefEntry": cfprExtvmmVMNDRefEntry,
       "cfprExtvmmVMNDRefInstanceId": cfprExtvmmVMNDRefInstanceId,
       "cfprExtvmmVMNDRefDn": cfprExtvmmVMNDRefDn,
       "cfprExtvmmVMNDRefRn": cfprExtvmmVMNDRefRn,
       "cfprExtvmmVMNDRefConfigQualifier": cfprExtvmmVMNDRefConfigQualifier,
       "cfprExtvmmVMNDRefDescr": cfprExtvmmVMNDRefDescr,
       "cfprExtvmmVMNDRefFnDefName": cfprExtvmmVMNDRefFnDefName,
       "cfprExtvmmVMNDRefFnName": cfprExtvmmVMNDRefFnName,
       "cfprExtvmmVMNDRefIntId": cfprExtvmmVMNDRefIntId,
       "cfprExtvmmVMNDRefName": cfprExtvmmVMNDRefName,
       "cfprExtvmmVMNDRefOperVmNetworkDefName": cfprExtvmmVMNDRefOperVmNetworkDefName,
       "cfprExtvmmVMNDRefPolicyLevel": cfprExtvmmVMNDRefPolicyLevel,
       "cfprExtvmmVMNDRefPolicyOwner": cfprExtvmmVMNDRefPolicyOwner,
       "cfprExtvmmVMNDRefVmNetworkDefName": cfprExtvmmVMNDRefVmNetworkDefName,
       "cfprExtvmmVMNetworkTable": cfprExtvmmVMNetworkTable,
       "cfprExtvmmVMNetworkEntry": cfprExtvmmVMNetworkEntry,
       "cfprExtvmmVMNetworkInstanceId": cfprExtvmmVMNetworkInstanceId,
       "cfprExtvmmVMNetworkDn": cfprExtvmmVMNetworkDn,
       "cfprExtvmmVMNetworkRn": cfprExtvmmVMNetworkRn,
       "cfprExtvmmVMNetworkDescr": cfprExtvmmVMNetworkDescr,
       "cfprExtvmmVMNetworkFabricNetworkName": cfprExtvmmVMNetworkFabricNetworkName,
       "cfprExtvmmVMNetworkFltAggr": cfprExtvmmVMNetworkFltAggr,
       "cfprExtvmmVMNetworkGuid": cfprExtvmmVMNetworkGuid,
       "cfprExtvmmVMNetworkIntId": cfprExtvmmVMNetworkIntId,
       "cfprExtvmmVMNetworkName": cfprExtvmmVMNetworkName,
       "cfprExtvmmVMNetworkOperFabricNetworkName": cfprExtvmmVMNetworkOperFabricNetworkName,
       "cfprExtvmmVMNetworkPolicyLevel": cfprExtvmmVMNetworkPolicyLevel,
       "cfprExtvmmVMNetworkPolicyOwner": cfprExtvmmVMNetworkPolicyOwner,
       "cfprExtvmmVMNetworkDefinitionTable": cfprExtvmmVMNetworkDefinitionTable,
       "cfprExtvmmVMNetworkDefinitionEntry": cfprExtvmmVMNetworkDefinitionEntry,
       "cfprExtvmmVMNetworkDefinitionInstanceId": cfprExtvmmVMNetworkDefinitionInstanceId,
       "cfprExtvmmVMNetworkDefinitionDn": cfprExtvmmVMNetworkDefinitionDn,
       "cfprExtvmmVMNetworkDefinitionRn": cfprExtvmmVMNetworkDefinitionRn,
       "cfprExtvmmVMNetworkDefinitionDescr": cfprExtvmmVMNetworkDefinitionDescr,
       "cfprExtvmmVMNetworkDefinitionExtIpPoolName": cfprExtvmmVMNetworkDefinitionExtIpPoolName,
       "cfprExtvmmVMNetworkDefinitionGuid": cfprExtvmmVMNetworkDefinitionGuid,
       "cfprExtvmmVMNetworkDefinitionIntId": cfprExtvmmVMNetworkDefinitionIntId,
       "cfprExtvmmVMNetworkDefinitionIpPoolGuid": cfprExtvmmVMNetworkDefinitionIpPoolGuid,
       "cfprExtvmmVMNetworkDefinitionMaxPorts": cfprExtvmmVMNetworkDefinitionMaxPorts,
       "cfprExtvmmVMNetworkDefinitionName": cfprExtvmmVMNetworkDefinitionName,
       "cfprExtvmmVMNetworkDefinitionOperExtIpPoolName": cfprExtvmmVMNetworkDefinitionOperExtIpPoolName,
       "cfprExtvmmVMNetworkDefinitionPolicyLevel": cfprExtvmmVMNetworkDefinitionPolicyLevel,
       "cfprExtvmmVMNetworkDefinitionPolicyOwner": cfprExtvmmVMNetworkDefinitionPolicyOwner,
       "cfprExtvmmVMNetworkDefinitionPrimaryVlanId": cfprExtvmmVMNetworkDefinitionPrimaryVlanId,
       "cfprExtvmmVMNetworkDefinitionRefOperState": cfprExtvmmVMNetworkDefinitionRefOperState,
       "cfprExtvmmVMNetworkDefinitionVlanName": cfprExtvmmVMNetworkDefinitionVlanName,
       "cfprExtvmmVMNetworkSetsTable": cfprExtvmmVMNetworkSetsTable,
       "cfprExtvmmVMNetworkSetsEntry": cfprExtvmmVMNetworkSetsEntry,
       "cfprExtvmmVMNetworkSetsInstanceId": cfprExtvmmVMNetworkSetsInstanceId,
       "cfprExtvmmVMNetworkSetsDn": cfprExtvmmVMNetworkSetsDn,
       "cfprExtvmmVMNetworkSetsRn": cfprExtvmmVMNetworkSetsRn,
       "cfprExtvmmVMNetworkSetsFltAggr": cfprExtvmmVMNetworkSetsFltAggr,
       "cfprExtvmmVMNetworkSetsGenNum": cfprExtvmmVMNetworkSetsGenNum}
)
