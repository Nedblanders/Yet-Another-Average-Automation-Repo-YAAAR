# SNMP MIB module (CISCO-FIREPOWER-AP-EPQOS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-EPQOS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:20:04 2026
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

(CfprApConditionRemoteInvRslt,
 CfprApEpqosDefinitionDelTaskFsmCurrentFsm,
 CfprApEpqosDefinitionDelTaskFsmStageName,
 CfprApEpqosDefinitionDelTaskFsmTaskItem,
 CfprApEpqosDefinitionFsmCurrentFsm,
 CfprApEpqosDefinitionFsmStageName,
 CfprApEpqosDefinitionFsmTaskItem,
 CfprApFsmCompletion,
 CfprApFsmFlags,
 CfprApFsmFsmStageStatus,
 CfprApPolicyPolicyOwner,
 CfprApQosHostControl,
 CfprApQosPriority) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApConditionRemoteInvRslt",
    "CfprApEpqosDefinitionDelTaskFsmCurrentFsm",
    "CfprApEpqosDefinitionDelTaskFsmStageName",
    "CfprApEpqosDefinitionDelTaskFsmTaskItem",
    "CfprApEpqosDefinitionFsmCurrentFsm",
    "CfprApEpqosDefinitionFsmStageName",
    "CfprApEpqosDefinitionFsmTaskItem",
    "CfprApFsmCompletion",
    "CfprApFsmFlags",
    "CfprApFsmFsmStageStatus",
    "CfprApPolicyPolicyOwner",
    "CfprApQosHostControl",
    "CfprApQosPriority")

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

cfprApEpqosObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19)
)
if mibBuilder.loadTexts:
    cfprApEpqosObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApEpqosObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApEpqosObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApEpqosObjects.setDescription("MIB representation of the Cisco Firepower EPQOS management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApEpqosDefinitionTable_Object = MibTable
cfprApEpqosDefinitionTable = _CfprApEpqosDefinitionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1)
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionTable.setDescription("Cisco Firepower epqos:Definition managed object table")
_CfprApEpqosDefinitionEntry_Object = MibTableRow
cfprApEpqosDefinitionEntry = _CfprApEpqosDefinitionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1)
)
cfprApEpqosDefinitionEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EPQOS-MIB", "cfprApEpqosDefinitionInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionEntry.setDescription("Entry for the cfprApEpqosDefinitionTable table.")
_CfprApEpqosDefinitionInstanceId_Type = CfprApManagedObjectId
_CfprApEpqosDefinitionInstanceId_Object = MibTableColumn
cfprApEpqosDefinitionInstanceId = _CfprApEpqosDefinitionInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 1),
    _CfprApEpqosDefinitionInstanceId_Type()
)
cfprApEpqosDefinitionInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApEpqosDefinitionDn_Type = CfprApManagedObjectDn
_CfprApEpqosDefinitionDn_Object = MibTableColumn
cfprApEpqosDefinitionDn = _CfprApEpqosDefinitionDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 2),
    _CfprApEpqosDefinitionDn_Type()
)
cfprApEpqosDefinitionDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDn.setDescription("Cisco Firepower epqos:Definition:dn managed object property")
_CfprApEpqosDefinitionRn_Type = SnmpAdminString
_CfprApEpqosDefinitionRn_Object = MibTableColumn
cfprApEpqosDefinitionRn = _CfprApEpqosDefinitionRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 3),
    _CfprApEpqosDefinitionRn_Type()
)
cfprApEpqosDefinitionRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionRn.setDescription("Cisco Firepower epqos:Definition:rn managed object property")
_CfprApEpqosDefinitionDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionDescr_Object = MibTableColumn
cfprApEpqosDefinitionDescr = _CfprApEpqosDefinitionDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 4),
    _CfprApEpqosDefinitionDescr_Type()
)
cfprApEpqosDefinitionDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDescr.setDescription("Cisco Firepower epqos:Definition:descr managed object property")
_CfprApEpqosDefinitionFsmDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmDescr_Object = MibTableColumn
cfprApEpqosDefinitionFsmDescr = _CfprApEpqosDefinitionFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 5),
    _CfprApEpqosDefinitionFsmDescr_Type()
)
cfprApEpqosDefinitionFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmDescr.setDescription("Cisco Firepower epqos:Definition:fsmDescr managed object property")
_CfprApEpqosDefinitionFsmPrev_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmPrev_Object = MibTableColumn
cfprApEpqosDefinitionFsmPrev = _CfprApEpqosDefinitionFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 6),
    _CfprApEpqosDefinitionFsmPrev_Type()
)
cfprApEpqosDefinitionFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmPrev.setDescription("Cisco Firepower epqos:Definition:fsmPrev managed object property")
_CfprApEpqosDefinitionFsmProgr_Type = Gauge32
_CfprApEpqosDefinitionFsmProgr_Object = MibTableColumn
cfprApEpqosDefinitionFsmProgr = _CfprApEpqosDefinitionFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 7),
    _CfprApEpqosDefinitionFsmProgr_Type()
)
cfprApEpqosDefinitionFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmProgr.setDescription("Cisco Firepower epqos:Definition:fsmProgr managed object property")
_CfprApEpqosDefinitionFsmRmtInvErrCode_Type = Gauge32
_CfprApEpqosDefinitionFsmRmtInvErrCode_Object = MibTableColumn
cfprApEpqosDefinitionFsmRmtInvErrCode = _CfprApEpqosDefinitionFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 8),
    _CfprApEpqosDefinitionFsmRmtInvErrCode_Type()
)
cfprApEpqosDefinitionFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtInvErrCode.setDescription("Cisco Firepower epqos:Definition:fsmRmtInvErrCode managed object property")
_CfprApEpqosDefinitionFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmRmtInvErrDescr_Object = MibTableColumn
cfprApEpqosDefinitionFsmRmtInvErrDescr = _CfprApEpqosDefinitionFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 9),
    _CfprApEpqosDefinitionFsmRmtInvErrDescr_Type()
)
cfprApEpqosDefinitionFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtInvErrDescr.setDescription("Cisco Firepower epqos:Definition:fsmRmtInvErrDescr managed object property")
_CfprApEpqosDefinitionFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApEpqosDefinitionFsmRmtInvRslt_Object = MibTableColumn
cfprApEpqosDefinitionFsmRmtInvRslt = _CfprApEpqosDefinitionFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 10),
    _CfprApEpqosDefinitionFsmRmtInvRslt_Type()
)
cfprApEpqosDefinitionFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtInvRslt.setDescription("Cisco Firepower epqos:Definition:fsmRmtInvRslt managed object property")
_CfprApEpqosDefinitionFsmStageDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmStageDescr_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageDescr = _CfprApEpqosDefinitionFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 11),
    _CfprApEpqosDefinitionFsmStageDescr_Type()
)
cfprApEpqosDefinitionFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageDescr.setDescription("Cisco Firepower epqos:Definition:fsmStageDescr managed object property")
_CfprApEpqosDefinitionFsmStamp_Type = DateAndTime
_CfprApEpqosDefinitionFsmStamp_Object = MibTableColumn
cfprApEpqosDefinitionFsmStamp = _CfprApEpqosDefinitionFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 12),
    _CfprApEpqosDefinitionFsmStamp_Type()
)
cfprApEpqosDefinitionFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStamp.setDescription("Cisco Firepower epqos:Definition:fsmStamp managed object property")
_CfprApEpqosDefinitionFsmStatus_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmStatus_Object = MibTableColumn
cfprApEpqosDefinitionFsmStatus = _CfprApEpqosDefinitionFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 13),
    _CfprApEpqosDefinitionFsmStatus_Type()
)
cfprApEpqosDefinitionFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStatus.setDescription("Cisco Firepower epqos:Definition:fsmStatus managed object property")
_CfprApEpqosDefinitionFsmTry_Type = Gauge32
_CfprApEpqosDefinitionFsmTry_Object = MibTableColumn
cfprApEpqosDefinitionFsmTry = _CfprApEpqosDefinitionFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 14),
    _CfprApEpqosDefinitionFsmTry_Type()
)
cfprApEpqosDefinitionFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTry.setDescription("Cisco Firepower epqos:Definition:fsmTry managed object property")
_CfprApEpqosDefinitionIntId_Type = SnmpAdminString
_CfprApEpqosDefinitionIntId_Object = MibTableColumn
cfprApEpqosDefinitionIntId = _CfprApEpqosDefinitionIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 15),
    _CfprApEpqosDefinitionIntId_Type()
)
cfprApEpqosDefinitionIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionIntId.setDescription("Cisco Firepower epqos:Definition:intId managed object property")
_CfprApEpqosDefinitionName_Type = SnmpAdminString
_CfprApEpqosDefinitionName_Object = MibTableColumn
cfprApEpqosDefinitionName = _CfprApEpqosDefinitionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 16),
    _CfprApEpqosDefinitionName_Type()
)
cfprApEpqosDefinitionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionName.setDescription("Cisco Firepower epqos:Definition:name managed object property")
_CfprApEpqosDefinitionPolicyLevel_Type = Gauge32
_CfprApEpqosDefinitionPolicyLevel_Object = MibTableColumn
cfprApEpqosDefinitionPolicyLevel = _CfprApEpqosDefinitionPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 17),
    _CfprApEpqosDefinitionPolicyLevel_Type()
)
cfprApEpqosDefinitionPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionPolicyLevel.setDescription("Cisco Firepower epqos:Definition:policyLevel managed object property")
_CfprApEpqosDefinitionPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApEpqosDefinitionPolicyOwner_Object = MibTableColumn
cfprApEpqosDefinitionPolicyOwner = _CfprApEpqosDefinitionPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 1, 1, 18),
    _CfprApEpqosDefinitionPolicyOwner_Type()
)
cfprApEpqosDefinitionPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionPolicyOwner.setDescription("Cisco Firepower epqos:Definition:policyOwner managed object property")
_CfprApEpqosDefinitionDelTaskTable_Object = MibTable
cfprApEpqosDefinitionDelTaskTable = _CfprApEpqosDefinitionDelTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2)
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskTable.setDescription("Cisco Firepower epqos:DefinitionDelTask managed object table")
_CfprApEpqosDefinitionDelTaskEntry_Object = MibTableRow
cfprApEpqosDefinitionDelTaskEntry = _CfprApEpqosDefinitionDelTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1)
)
cfprApEpqosDefinitionDelTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EPQOS-MIB", "cfprApEpqosDefinitionDelTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskEntry.setDescription("Entry for the cfprApEpqosDefinitionDelTaskTable table.")
_CfprApEpqosDefinitionDelTaskInstanceId_Type = CfprApManagedObjectId
_CfprApEpqosDefinitionDelTaskInstanceId_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskInstanceId = _CfprApEpqosDefinitionDelTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 1),
    _CfprApEpqosDefinitionDelTaskInstanceId_Type()
)
cfprApEpqosDefinitionDelTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApEpqosDefinitionDelTaskDn_Type = CfprApManagedObjectDn
_CfprApEpqosDefinitionDelTaskDn_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskDn = _CfprApEpqosDefinitionDelTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 2),
    _CfprApEpqosDefinitionDelTaskDn_Type()
)
cfprApEpqosDefinitionDelTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskDn.setDescription("Cisco Firepower epqos:DefinitionDelTask:dn managed object property")
_CfprApEpqosDefinitionDelTaskRn_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskRn_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskRn = _CfprApEpqosDefinitionDelTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 3),
    _CfprApEpqosDefinitionDelTaskRn_Type()
)
cfprApEpqosDefinitionDelTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskRn.setDescription("Cisco Firepower epqos:DefinitionDelTask:rn managed object property")
_CfprApEpqosDefinitionDelTaskDefDn_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskDefDn_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskDefDn = _CfprApEpqosDefinitionDelTaskDefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 4),
    _CfprApEpqosDefinitionDelTaskDefDn_Type()
)
cfprApEpqosDefinitionDelTaskDefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskDefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskDefDn.setDescription("Cisco Firepower epqos:DefinitionDelTask:defDn managed object property")
_CfprApEpqosDefinitionDelTaskDefIntId_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskDefIntId_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskDefIntId = _CfprApEpqosDefinitionDelTaskDefIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 5),
    _CfprApEpqosDefinitionDelTaskDefIntId_Type()
)
cfprApEpqosDefinitionDelTaskDefIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskDefIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskDefIntId.setDescription("Cisco Firepower epqos:DefinitionDelTask:defIntId managed object property")
_CfprApEpqosDefinitionDelTaskDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskDescr_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskDescr = _CfprApEpqosDefinitionDelTaskDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 6),
    _CfprApEpqosDefinitionDelTaskDescr_Type()
)
cfprApEpqosDefinitionDelTaskDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskDescr.setDescription("Cisco Firepower epqos:DefinitionDelTask:descr managed object property")
_CfprApEpqosDefinitionDelTaskFsmDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmDescr_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmDescr = _CfprApEpqosDefinitionDelTaskFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 7),
    _CfprApEpqosDefinitionDelTaskFsmDescr_Type()
)
cfprApEpqosDefinitionDelTaskFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmDescr.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmDescr managed object property")
_CfprApEpqosDefinitionDelTaskFsmPrev_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmPrev_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmPrev = _CfprApEpqosDefinitionDelTaskFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 8),
    _CfprApEpqosDefinitionDelTaskFsmPrev_Type()
)
cfprApEpqosDefinitionDelTaskFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmPrev.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmPrev managed object property")
_CfprApEpqosDefinitionDelTaskFsmProgr_Type = Gauge32
_CfprApEpqosDefinitionDelTaskFsmProgr_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmProgr = _CfprApEpqosDefinitionDelTaskFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 9),
    _CfprApEpqosDefinitionDelTaskFsmProgr_Type()
)
cfprApEpqosDefinitionDelTaskFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmProgr.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmProgr managed object property")
_CfprApEpqosDefinitionDelTaskFsmRmtInvErrCode_Type = Gauge32
_CfprApEpqosDefinitionDelTaskFsmRmtInvErrCode_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmRmtInvErrCode = _CfprApEpqosDefinitionDelTaskFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 10),
    _CfprApEpqosDefinitionDelTaskFsmRmtInvErrCode_Type()
)
cfprApEpqosDefinitionDelTaskFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtInvErrCode.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmRmtInvErrCode managed object property")
_CfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr = _CfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 11),
    _CfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr_Type()
)
cfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmRmtInvErrDescr managed object property")
_CfprApEpqosDefinitionDelTaskFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApEpqosDefinitionDelTaskFsmRmtInvRslt_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmRmtInvRslt = _CfprApEpqosDefinitionDelTaskFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 12),
    _CfprApEpqosDefinitionDelTaskFsmRmtInvRslt_Type()
)
cfprApEpqosDefinitionDelTaskFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtInvRslt.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmRmtInvRslt managed object property")
_CfprApEpqosDefinitionDelTaskFsmStageDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmStageDescr_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageDescr = _CfprApEpqosDefinitionDelTaskFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 13),
    _CfprApEpqosDefinitionDelTaskFsmStageDescr_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageDescr.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmStageDescr managed object property")
_CfprApEpqosDefinitionDelTaskFsmStamp_Type = DateAndTime
_CfprApEpqosDefinitionDelTaskFsmStamp_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStamp = _CfprApEpqosDefinitionDelTaskFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 14),
    _CfprApEpqosDefinitionDelTaskFsmStamp_Type()
)
cfprApEpqosDefinitionDelTaskFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStamp.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmStamp managed object property")
_CfprApEpqosDefinitionDelTaskFsmStatus_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmStatus_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStatus = _CfprApEpqosDefinitionDelTaskFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 15),
    _CfprApEpqosDefinitionDelTaskFsmStatus_Type()
)
cfprApEpqosDefinitionDelTaskFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStatus.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmStatus managed object property")
_CfprApEpqosDefinitionDelTaskFsmTry_Type = Gauge32
_CfprApEpqosDefinitionDelTaskFsmTry_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmTry = _CfprApEpqosDefinitionDelTaskFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 16),
    _CfprApEpqosDefinitionDelTaskFsmTry_Type()
)
cfprApEpqosDefinitionDelTaskFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTry.setDescription("Cisco Firepower epqos:DefinitionDelTask:fsmTry managed object property")
_CfprApEpqosDefinitionDelTaskIntId_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskIntId_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskIntId = _CfprApEpqosDefinitionDelTaskIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 17),
    _CfprApEpqosDefinitionDelTaskIntId_Type()
)
cfprApEpqosDefinitionDelTaskIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskIntId.setDescription("Cisco Firepower epqos:DefinitionDelTask:intId managed object property")
_CfprApEpqosDefinitionDelTaskName_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskName_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskName = _CfprApEpqosDefinitionDelTaskName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 18),
    _CfprApEpqosDefinitionDelTaskName_Type()
)
cfprApEpqosDefinitionDelTaskName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskName.setDescription("Cisco Firepower epqos:DefinitionDelTask:name managed object property")
_CfprApEpqosDefinitionDelTaskPolicyLevel_Type = Gauge32
_CfprApEpqosDefinitionDelTaskPolicyLevel_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskPolicyLevel = _CfprApEpqosDefinitionDelTaskPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 19),
    _CfprApEpqosDefinitionDelTaskPolicyLevel_Type()
)
cfprApEpqosDefinitionDelTaskPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskPolicyLevel.setDescription("Cisco Firepower epqos:DefinitionDelTask:policyLevel managed object property")
_CfprApEpqosDefinitionDelTaskPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApEpqosDefinitionDelTaskPolicyOwner_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskPolicyOwner = _CfprApEpqosDefinitionDelTaskPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 2, 1, 20),
    _CfprApEpqosDefinitionDelTaskPolicyOwner_Type()
)
cfprApEpqosDefinitionDelTaskPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskPolicyOwner.setDescription("Cisco Firepower epqos:DefinitionDelTask:policyOwner managed object property")
_CfprApEpqosDefinitionDelTaskFsmTable_Object = MibTable
cfprApEpqosDefinitionDelTaskFsmTable = _CfprApEpqosDefinitionDelTaskFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3)
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTable.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm managed object table")
_CfprApEpqosDefinitionDelTaskFsmEntry_Object = MibTableRow
cfprApEpqosDefinitionDelTaskFsmEntry = _CfprApEpqosDefinitionDelTaskFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1)
)
cfprApEpqosDefinitionDelTaskFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EPQOS-MIB", "cfprApEpqosDefinitionDelTaskFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmEntry.setDescription("Entry for the cfprApEpqosDefinitionDelTaskFsmTable table.")
_CfprApEpqosDefinitionDelTaskFsmInstanceId_Type = CfprApManagedObjectId
_CfprApEpqosDefinitionDelTaskFsmInstanceId_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmInstanceId = _CfprApEpqosDefinitionDelTaskFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 1),
    _CfprApEpqosDefinitionDelTaskFsmInstanceId_Type()
)
cfprApEpqosDefinitionDelTaskFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApEpqosDefinitionDelTaskFsmDn_Type = CfprApManagedObjectDn
_CfprApEpqosDefinitionDelTaskFsmDn_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmDn = _CfprApEpqosDefinitionDelTaskFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 2),
    _CfprApEpqosDefinitionDelTaskFsmDn_Type()
)
cfprApEpqosDefinitionDelTaskFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmDn.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:dn managed object property")
_CfprApEpqosDefinitionDelTaskFsmRn_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmRn_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmRn = _CfprApEpqosDefinitionDelTaskFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 3),
    _CfprApEpqosDefinitionDelTaskFsmRn_Type()
)
cfprApEpqosDefinitionDelTaskFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRn.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:rn managed object property")
_CfprApEpqosDefinitionDelTaskFsmCompletionTime_Type = DateAndTime
_CfprApEpqosDefinitionDelTaskFsmCompletionTime_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmCompletionTime = _CfprApEpqosDefinitionDelTaskFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 4),
    _CfprApEpqosDefinitionDelTaskFsmCompletionTime_Type()
)
cfprApEpqosDefinitionDelTaskFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmCompletionTime.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:completionTime managed object property")
_CfprApEpqosDefinitionDelTaskFsmCurrentFsm_Type = CfprApEpqosDefinitionDelTaskFsmCurrentFsm
_CfprApEpqosDefinitionDelTaskFsmCurrentFsm_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmCurrentFsm = _CfprApEpqosDefinitionDelTaskFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 5),
    _CfprApEpqosDefinitionDelTaskFsmCurrentFsm_Type()
)
cfprApEpqosDefinitionDelTaskFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmCurrentFsm.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:currentFsm managed object property")
_CfprApEpqosDefinitionDelTaskFsmDescrData_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmDescrData_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmDescrData = _CfprApEpqosDefinitionDelTaskFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 6),
    _CfprApEpqosDefinitionDelTaskFsmDescrData_Type()
)
cfprApEpqosDefinitionDelTaskFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmDescrData.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:descr managed object property")
_CfprApEpqosDefinitionDelTaskFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApEpqosDefinitionDelTaskFsmFsmStatus_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmFsmStatus = _CfprApEpqosDefinitionDelTaskFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 7),
    _CfprApEpqosDefinitionDelTaskFsmFsmStatus_Type()
)
cfprApEpqosDefinitionDelTaskFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmFsmStatus.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:fsmStatus managed object property")
_CfprApEpqosDefinitionDelTaskFsmProgress_Type = Gauge32
_CfprApEpqosDefinitionDelTaskFsmProgress_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmProgress = _CfprApEpqosDefinitionDelTaskFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 8),
    _CfprApEpqosDefinitionDelTaskFsmProgress_Type()
)
cfprApEpqosDefinitionDelTaskFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmProgress.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:progress managed object property")
_CfprApEpqosDefinitionDelTaskFsmRmtErrCode_Type = Gauge32
_CfprApEpqosDefinitionDelTaskFsmRmtErrCode_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmRmtErrCode = _CfprApEpqosDefinitionDelTaskFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 9),
    _CfprApEpqosDefinitionDelTaskFsmRmtErrCode_Type()
)
cfprApEpqosDefinitionDelTaskFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtErrCode.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:rmtErrCode managed object property")
_CfprApEpqosDefinitionDelTaskFsmRmtErrDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmRmtErrDescr_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmRmtErrDescr = _CfprApEpqosDefinitionDelTaskFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 10),
    _CfprApEpqosDefinitionDelTaskFsmRmtErrDescr_Type()
)
cfprApEpqosDefinitionDelTaskFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtErrDescr.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:rmtErrDescr managed object property")
_CfprApEpqosDefinitionDelTaskFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApEpqosDefinitionDelTaskFsmRmtRslt_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmRmtRslt = _CfprApEpqosDefinitionDelTaskFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 3, 1, 11),
    _CfprApEpqosDefinitionDelTaskFsmRmtRslt_Type()
)
cfprApEpqosDefinitionDelTaskFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmRmtRslt.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsm:rmtRslt managed object property")
_CfprApEpqosDefinitionDelTaskFsmStageTable_Object = MibTable
cfprApEpqosDefinitionDelTaskFsmStageTable = _CfprApEpqosDefinitionDelTaskFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4)
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageTable.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmStage managed object table")
_CfprApEpqosDefinitionDelTaskFsmStageEntry_Object = MibTableRow
cfprApEpqosDefinitionDelTaskFsmStageEntry = _CfprApEpqosDefinitionDelTaskFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1)
)
cfprApEpqosDefinitionDelTaskFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EPQOS-MIB", "cfprApEpqosDefinitionDelTaskFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageEntry.setDescription("Entry for the cfprApEpqosDefinitionDelTaskFsmStageTable table.")
_CfprApEpqosDefinitionDelTaskFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApEpqosDefinitionDelTaskFsmStageInstanceId_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageInstanceId = _CfprApEpqosDefinitionDelTaskFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1, 1),
    _CfprApEpqosDefinitionDelTaskFsmStageInstanceId_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApEpqosDefinitionDelTaskFsmStageDn_Type = CfprApManagedObjectDn
_CfprApEpqosDefinitionDelTaskFsmStageDn_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageDn = _CfprApEpqosDefinitionDelTaskFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1, 2),
    _CfprApEpqosDefinitionDelTaskFsmStageDn_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageDn.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmStage:dn managed object property")
_CfprApEpqosDefinitionDelTaskFsmStageRn_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmStageRn_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageRn = _CfprApEpqosDefinitionDelTaskFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1, 3),
    _CfprApEpqosDefinitionDelTaskFsmStageRn_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageRn.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmStage:rn managed object property")
_CfprApEpqosDefinitionDelTaskFsmStageDescrData_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmStageDescrData_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageDescrData = _CfprApEpqosDefinitionDelTaskFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1, 4),
    _CfprApEpqosDefinitionDelTaskFsmStageDescrData_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageDescrData.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmStage:descr managed object property")
_CfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime_Type = DateAndTime
_CfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime = _CfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1, 5),
    _CfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmStage:lastUpdateTime managed object property")
_CfprApEpqosDefinitionDelTaskFsmStageName_Type = CfprApEpqosDefinitionDelTaskFsmStageName
_CfprApEpqosDefinitionDelTaskFsmStageName_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageName = _CfprApEpqosDefinitionDelTaskFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1, 6),
    _CfprApEpqosDefinitionDelTaskFsmStageName_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageName.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmStage:name managed object property")
_CfprApEpqosDefinitionDelTaskFsmStageOrder_Type = Gauge32
_CfprApEpqosDefinitionDelTaskFsmStageOrder_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageOrder = _CfprApEpqosDefinitionDelTaskFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1, 7),
    _CfprApEpqosDefinitionDelTaskFsmStageOrder_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageOrder.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmStage:order managed object property")
_CfprApEpqosDefinitionDelTaskFsmStageRetry_Type = Gauge32
_CfprApEpqosDefinitionDelTaskFsmStageRetry_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageRetry = _CfprApEpqosDefinitionDelTaskFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1, 8),
    _CfprApEpqosDefinitionDelTaskFsmStageRetry_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageRetry.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmStage:retry managed object property")
_CfprApEpqosDefinitionDelTaskFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApEpqosDefinitionDelTaskFsmStageStageStatus_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmStageStageStatus = _CfprApEpqosDefinitionDelTaskFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 4, 1, 9),
    _CfprApEpqosDefinitionDelTaskFsmStageStageStatus_Type()
)
cfprApEpqosDefinitionDelTaskFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmStageStageStatus.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmStage:stageStatus managed object property")
_CfprApEpqosDefinitionDelTaskFsmTaskTable_Object = MibTable
cfprApEpqosDefinitionDelTaskFsmTaskTable = _CfprApEpqosDefinitionDelTaskFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 5)
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskTable.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmTask managed object table")
_CfprApEpqosDefinitionDelTaskFsmTaskEntry_Object = MibTableRow
cfprApEpqosDefinitionDelTaskFsmTaskEntry = _CfprApEpqosDefinitionDelTaskFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 5, 1)
)
cfprApEpqosDefinitionDelTaskFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EPQOS-MIB", "cfprApEpqosDefinitionDelTaskFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskEntry.setDescription("Entry for the cfprApEpqosDefinitionDelTaskFsmTaskTable table.")
_CfprApEpqosDefinitionDelTaskFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApEpqosDefinitionDelTaskFsmTaskInstanceId_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmTaskInstanceId = _CfprApEpqosDefinitionDelTaskFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 5, 1, 1),
    _CfprApEpqosDefinitionDelTaskFsmTaskInstanceId_Type()
)
cfprApEpqosDefinitionDelTaskFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApEpqosDefinitionDelTaskFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApEpqosDefinitionDelTaskFsmTaskDn_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmTaskDn = _CfprApEpqosDefinitionDelTaskFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 5, 1, 2),
    _CfprApEpqosDefinitionDelTaskFsmTaskDn_Type()
)
cfprApEpqosDefinitionDelTaskFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskDn.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmTask:dn managed object property")
_CfprApEpqosDefinitionDelTaskFsmTaskRn_Type = SnmpAdminString
_CfprApEpqosDefinitionDelTaskFsmTaskRn_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmTaskRn = _CfprApEpqosDefinitionDelTaskFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 5, 1, 3),
    _CfprApEpqosDefinitionDelTaskFsmTaskRn_Type()
)
cfprApEpqosDefinitionDelTaskFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskRn.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmTask:rn managed object property")
_CfprApEpqosDefinitionDelTaskFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApEpqosDefinitionDelTaskFsmTaskCompletion_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmTaskCompletion = _CfprApEpqosDefinitionDelTaskFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 5, 1, 4),
    _CfprApEpqosDefinitionDelTaskFsmTaskCompletion_Type()
)
cfprApEpqosDefinitionDelTaskFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskCompletion.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmTask:completion managed object property")
_CfprApEpqosDefinitionDelTaskFsmTaskFlags_Type = CfprApFsmFlags
_CfprApEpqosDefinitionDelTaskFsmTaskFlags_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmTaskFlags = _CfprApEpqosDefinitionDelTaskFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 5, 1, 5),
    _CfprApEpqosDefinitionDelTaskFsmTaskFlags_Type()
)
cfprApEpqosDefinitionDelTaskFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskFlags.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmTask:flags managed object property")
_CfprApEpqosDefinitionDelTaskFsmTaskItem_Type = CfprApEpqosDefinitionDelTaskFsmTaskItem
_CfprApEpqosDefinitionDelTaskFsmTaskItem_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmTaskItem = _CfprApEpqosDefinitionDelTaskFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 5, 1, 6),
    _CfprApEpqosDefinitionDelTaskFsmTaskItem_Type()
)
cfprApEpqosDefinitionDelTaskFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskItem.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmTask:item managed object property")
_CfprApEpqosDefinitionDelTaskFsmTaskSeqId_Type = Gauge32
_CfprApEpqosDefinitionDelTaskFsmTaskSeqId_Object = MibTableColumn
cfprApEpqosDefinitionDelTaskFsmTaskSeqId = _CfprApEpqosDefinitionDelTaskFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 5, 1, 7),
    _CfprApEpqosDefinitionDelTaskFsmTaskSeqId_Type()
)
cfprApEpqosDefinitionDelTaskFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionDelTaskFsmTaskSeqId.setDescription("Cisco Firepower epqos:DefinitionDelTaskFsmTask:seqId managed object property")
_CfprApEpqosDefinitionFsmTable_Object = MibTable
cfprApEpqosDefinitionFsmTable = _CfprApEpqosDefinitionFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6)
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTable.setDescription("Cisco Firepower epqos:DefinitionFsm managed object table")
_CfprApEpqosDefinitionFsmEntry_Object = MibTableRow
cfprApEpqosDefinitionFsmEntry = _CfprApEpqosDefinitionFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1)
)
cfprApEpqosDefinitionFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EPQOS-MIB", "cfprApEpqosDefinitionFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmEntry.setDescription("Entry for the cfprApEpqosDefinitionFsmTable table.")
_CfprApEpqosDefinitionFsmInstanceId_Type = CfprApManagedObjectId
_CfprApEpqosDefinitionFsmInstanceId_Object = MibTableColumn
cfprApEpqosDefinitionFsmInstanceId = _CfprApEpqosDefinitionFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 1),
    _CfprApEpqosDefinitionFsmInstanceId_Type()
)
cfprApEpqosDefinitionFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApEpqosDefinitionFsmDn_Type = CfprApManagedObjectDn
_CfprApEpqosDefinitionFsmDn_Object = MibTableColumn
cfprApEpqosDefinitionFsmDn = _CfprApEpqosDefinitionFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 2),
    _CfprApEpqosDefinitionFsmDn_Type()
)
cfprApEpqosDefinitionFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmDn.setDescription("Cisco Firepower epqos:DefinitionFsm:dn managed object property")
_CfprApEpqosDefinitionFsmRn_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmRn_Object = MibTableColumn
cfprApEpqosDefinitionFsmRn = _CfprApEpqosDefinitionFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 3),
    _CfprApEpqosDefinitionFsmRn_Type()
)
cfprApEpqosDefinitionFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRn.setDescription("Cisco Firepower epqos:DefinitionFsm:rn managed object property")
_CfprApEpqosDefinitionFsmCompletionTime_Type = DateAndTime
_CfprApEpqosDefinitionFsmCompletionTime_Object = MibTableColumn
cfprApEpqosDefinitionFsmCompletionTime = _CfprApEpqosDefinitionFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 4),
    _CfprApEpqosDefinitionFsmCompletionTime_Type()
)
cfprApEpqosDefinitionFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmCompletionTime.setDescription("Cisco Firepower epqos:DefinitionFsm:completionTime managed object property")
_CfprApEpqosDefinitionFsmCurrentFsm_Type = CfprApEpqosDefinitionFsmCurrentFsm
_CfprApEpqosDefinitionFsmCurrentFsm_Object = MibTableColumn
cfprApEpqosDefinitionFsmCurrentFsm = _CfprApEpqosDefinitionFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 5),
    _CfprApEpqosDefinitionFsmCurrentFsm_Type()
)
cfprApEpqosDefinitionFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmCurrentFsm.setDescription("Cisco Firepower epqos:DefinitionFsm:currentFsm managed object property")
_CfprApEpqosDefinitionFsmDescrData_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmDescrData_Object = MibTableColumn
cfprApEpqosDefinitionFsmDescrData = _CfprApEpqosDefinitionFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 6),
    _CfprApEpqosDefinitionFsmDescrData_Type()
)
cfprApEpqosDefinitionFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmDescrData.setDescription("Cisco Firepower epqos:DefinitionFsm:descr managed object property")
_CfprApEpqosDefinitionFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApEpqosDefinitionFsmFsmStatus_Object = MibTableColumn
cfprApEpqosDefinitionFsmFsmStatus = _CfprApEpqosDefinitionFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 7),
    _CfprApEpqosDefinitionFsmFsmStatus_Type()
)
cfprApEpqosDefinitionFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmFsmStatus.setDescription("Cisco Firepower epqos:DefinitionFsm:fsmStatus managed object property")
_CfprApEpqosDefinitionFsmProgress_Type = Gauge32
_CfprApEpqosDefinitionFsmProgress_Object = MibTableColumn
cfprApEpqosDefinitionFsmProgress = _CfprApEpqosDefinitionFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 8),
    _CfprApEpqosDefinitionFsmProgress_Type()
)
cfprApEpqosDefinitionFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmProgress.setDescription("Cisco Firepower epqos:DefinitionFsm:progress managed object property")
_CfprApEpqosDefinitionFsmRmtErrCode_Type = Gauge32
_CfprApEpqosDefinitionFsmRmtErrCode_Object = MibTableColumn
cfprApEpqosDefinitionFsmRmtErrCode = _CfprApEpqosDefinitionFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 9),
    _CfprApEpqosDefinitionFsmRmtErrCode_Type()
)
cfprApEpqosDefinitionFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtErrCode.setDescription("Cisco Firepower epqos:DefinitionFsm:rmtErrCode managed object property")
_CfprApEpqosDefinitionFsmRmtErrDescr_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmRmtErrDescr_Object = MibTableColumn
cfprApEpqosDefinitionFsmRmtErrDescr = _CfprApEpqosDefinitionFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 10),
    _CfprApEpqosDefinitionFsmRmtErrDescr_Type()
)
cfprApEpqosDefinitionFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtErrDescr.setDescription("Cisco Firepower epqos:DefinitionFsm:rmtErrDescr managed object property")
_CfprApEpqosDefinitionFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApEpqosDefinitionFsmRmtRslt_Object = MibTableColumn
cfprApEpqosDefinitionFsmRmtRslt = _CfprApEpqosDefinitionFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 6, 1, 11),
    _CfprApEpqosDefinitionFsmRmtRslt_Type()
)
cfprApEpqosDefinitionFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmRmtRslt.setDescription("Cisco Firepower epqos:DefinitionFsm:rmtRslt managed object property")
_CfprApEpqosDefinitionFsmStageTable_Object = MibTable
cfprApEpqosDefinitionFsmStageTable = _CfprApEpqosDefinitionFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7)
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageTable.setDescription("Cisco Firepower epqos:DefinitionFsmStage managed object table")
_CfprApEpqosDefinitionFsmStageEntry_Object = MibTableRow
cfprApEpqosDefinitionFsmStageEntry = _CfprApEpqosDefinitionFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1)
)
cfprApEpqosDefinitionFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EPQOS-MIB", "cfprApEpqosDefinitionFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageEntry.setDescription("Entry for the cfprApEpqosDefinitionFsmStageTable table.")
_CfprApEpqosDefinitionFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApEpqosDefinitionFsmStageInstanceId_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageInstanceId = _CfprApEpqosDefinitionFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1, 1),
    _CfprApEpqosDefinitionFsmStageInstanceId_Type()
)
cfprApEpqosDefinitionFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApEpqosDefinitionFsmStageDn_Type = CfprApManagedObjectDn
_CfprApEpqosDefinitionFsmStageDn_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageDn = _CfprApEpqosDefinitionFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1, 2),
    _CfprApEpqosDefinitionFsmStageDn_Type()
)
cfprApEpqosDefinitionFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageDn.setDescription("Cisco Firepower epqos:DefinitionFsmStage:dn managed object property")
_CfprApEpqosDefinitionFsmStageRn_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmStageRn_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageRn = _CfprApEpqosDefinitionFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1, 3),
    _CfprApEpqosDefinitionFsmStageRn_Type()
)
cfprApEpqosDefinitionFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageRn.setDescription("Cisco Firepower epqos:DefinitionFsmStage:rn managed object property")
_CfprApEpqosDefinitionFsmStageDescrData_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmStageDescrData_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageDescrData = _CfprApEpqosDefinitionFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1, 4),
    _CfprApEpqosDefinitionFsmStageDescrData_Type()
)
cfprApEpqosDefinitionFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageDescrData.setDescription("Cisco Firepower epqos:DefinitionFsmStage:descr managed object property")
_CfprApEpqosDefinitionFsmStageLastUpdateTime_Type = DateAndTime
_CfprApEpqosDefinitionFsmStageLastUpdateTime_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageLastUpdateTime = _CfprApEpqosDefinitionFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1, 5),
    _CfprApEpqosDefinitionFsmStageLastUpdateTime_Type()
)
cfprApEpqosDefinitionFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageLastUpdateTime.setDescription("Cisco Firepower epqos:DefinitionFsmStage:lastUpdateTime managed object property")
_CfprApEpqosDefinitionFsmStageName_Type = CfprApEpqosDefinitionFsmStageName
_CfprApEpqosDefinitionFsmStageName_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageName = _CfprApEpqosDefinitionFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1, 6),
    _CfprApEpqosDefinitionFsmStageName_Type()
)
cfprApEpqosDefinitionFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageName.setDescription("Cisco Firepower epqos:DefinitionFsmStage:name managed object property")
_CfprApEpqosDefinitionFsmStageOrder_Type = Gauge32
_CfprApEpqosDefinitionFsmStageOrder_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageOrder = _CfprApEpqosDefinitionFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1, 7),
    _CfprApEpqosDefinitionFsmStageOrder_Type()
)
cfprApEpqosDefinitionFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageOrder.setDescription("Cisco Firepower epqos:DefinitionFsmStage:order managed object property")
_CfprApEpqosDefinitionFsmStageRetry_Type = Gauge32
_CfprApEpqosDefinitionFsmStageRetry_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageRetry = _CfprApEpqosDefinitionFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1, 8),
    _CfprApEpqosDefinitionFsmStageRetry_Type()
)
cfprApEpqosDefinitionFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageRetry.setDescription("Cisco Firepower epqos:DefinitionFsmStage:retry managed object property")
_CfprApEpqosDefinitionFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApEpqosDefinitionFsmStageStageStatus_Object = MibTableColumn
cfprApEpqosDefinitionFsmStageStageStatus = _CfprApEpqosDefinitionFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 7, 1, 9),
    _CfprApEpqosDefinitionFsmStageStageStatus_Type()
)
cfprApEpqosDefinitionFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmStageStageStatus.setDescription("Cisco Firepower epqos:DefinitionFsmStage:stageStatus managed object property")
_CfprApEpqosDefinitionFsmTaskTable_Object = MibTable
cfprApEpqosDefinitionFsmTaskTable = _CfprApEpqosDefinitionFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 8)
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskTable.setDescription("Cisco Firepower epqos:DefinitionFsmTask managed object table")
_CfprApEpqosDefinitionFsmTaskEntry_Object = MibTableRow
cfprApEpqosDefinitionFsmTaskEntry = _CfprApEpqosDefinitionFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 8, 1)
)
cfprApEpqosDefinitionFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EPQOS-MIB", "cfprApEpqosDefinitionFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskEntry.setDescription("Entry for the cfprApEpqosDefinitionFsmTaskTable table.")
_CfprApEpqosDefinitionFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApEpqosDefinitionFsmTaskInstanceId_Object = MibTableColumn
cfprApEpqosDefinitionFsmTaskInstanceId = _CfprApEpqosDefinitionFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 8, 1, 1),
    _CfprApEpqosDefinitionFsmTaskInstanceId_Type()
)
cfprApEpqosDefinitionFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApEpqosDefinitionFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApEpqosDefinitionFsmTaskDn_Object = MibTableColumn
cfprApEpqosDefinitionFsmTaskDn = _CfprApEpqosDefinitionFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 8, 1, 2),
    _CfprApEpqosDefinitionFsmTaskDn_Type()
)
cfprApEpqosDefinitionFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskDn.setDescription("Cisco Firepower epqos:DefinitionFsmTask:dn managed object property")
_CfprApEpqosDefinitionFsmTaskRn_Type = SnmpAdminString
_CfprApEpqosDefinitionFsmTaskRn_Object = MibTableColumn
cfprApEpqosDefinitionFsmTaskRn = _CfprApEpqosDefinitionFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 8, 1, 3),
    _CfprApEpqosDefinitionFsmTaskRn_Type()
)
cfprApEpqosDefinitionFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskRn.setDescription("Cisco Firepower epqos:DefinitionFsmTask:rn managed object property")
_CfprApEpqosDefinitionFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApEpqosDefinitionFsmTaskCompletion_Object = MibTableColumn
cfprApEpqosDefinitionFsmTaskCompletion = _CfprApEpqosDefinitionFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 8, 1, 4),
    _CfprApEpqosDefinitionFsmTaskCompletion_Type()
)
cfprApEpqosDefinitionFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskCompletion.setDescription("Cisco Firepower epqos:DefinitionFsmTask:completion managed object property")
_CfprApEpqosDefinitionFsmTaskFlags_Type = CfprApFsmFlags
_CfprApEpqosDefinitionFsmTaskFlags_Object = MibTableColumn
cfprApEpqosDefinitionFsmTaskFlags = _CfprApEpqosDefinitionFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 8, 1, 5),
    _CfprApEpqosDefinitionFsmTaskFlags_Type()
)
cfprApEpqosDefinitionFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskFlags.setDescription("Cisco Firepower epqos:DefinitionFsmTask:flags managed object property")
_CfprApEpqosDefinitionFsmTaskItem_Type = CfprApEpqosDefinitionFsmTaskItem
_CfprApEpqosDefinitionFsmTaskItem_Object = MibTableColumn
cfprApEpqosDefinitionFsmTaskItem = _CfprApEpqosDefinitionFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 8, 1, 6),
    _CfprApEpqosDefinitionFsmTaskItem_Type()
)
cfprApEpqosDefinitionFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskItem.setDescription("Cisco Firepower epqos:DefinitionFsmTask:item managed object property")
_CfprApEpqosDefinitionFsmTaskSeqId_Type = Gauge32
_CfprApEpqosDefinitionFsmTaskSeqId_Object = MibTableColumn
cfprApEpqosDefinitionFsmTaskSeqId = _CfprApEpqosDefinitionFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 8, 1, 7),
    _CfprApEpqosDefinitionFsmTaskSeqId_Type()
)
cfprApEpqosDefinitionFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosDefinitionFsmTaskSeqId.setDescription("Cisco Firepower epqos:DefinitionFsmTask:seqId managed object property")
_CfprApEpqosEgressTable_Object = MibTable
cfprApEpqosEgressTable = _CfprApEpqosEgressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9)
)
if mibBuilder.loadTexts:
    cfprApEpqosEgressTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressTable.setDescription("Cisco Firepower epqos:Egress managed object table")
_CfprApEpqosEgressEntry_Object = MibTableRow
cfprApEpqosEgressEntry = _CfprApEpqosEgressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1)
)
cfprApEpqosEgressEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-EPQOS-MIB", "cfprApEpqosEgressInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApEpqosEgressEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressEntry.setDescription("Entry for the cfprApEpqosEgressTable table.")
_CfprApEpqosEgressInstanceId_Type = CfprApManagedObjectId
_CfprApEpqosEgressInstanceId_Object = MibTableColumn
cfprApEpqosEgressInstanceId = _CfprApEpqosEgressInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1, 1),
    _CfprApEpqosEgressInstanceId_Type()
)
cfprApEpqosEgressInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApEpqosEgressInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApEpqosEgressDn_Type = CfprApManagedObjectDn
_CfprApEpqosEgressDn_Object = MibTableColumn
cfprApEpqosEgressDn = _CfprApEpqosEgressDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1, 2),
    _CfprApEpqosEgressDn_Type()
)
cfprApEpqosEgressDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosEgressDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressDn.setDescription("Cisco Firepower epqos:Egress:dn managed object property")
_CfprApEpqosEgressRn_Type = SnmpAdminString
_CfprApEpqosEgressRn_Object = MibTableColumn
cfprApEpqosEgressRn = _CfprApEpqosEgressRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1, 3),
    _CfprApEpqosEgressRn_Type()
)
cfprApEpqosEgressRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosEgressRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressRn.setDescription("Cisco Firepower epqos:Egress:rn managed object property")
_CfprApEpqosEgressBurst_Type = Gauge32
_CfprApEpqosEgressBurst_Object = MibTableColumn
cfprApEpqosEgressBurst = _CfprApEpqosEgressBurst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1, 4),
    _CfprApEpqosEgressBurst_Type()
)
cfprApEpqosEgressBurst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosEgressBurst.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressBurst.setDescription("Cisco Firepower epqos:Egress:burst managed object property")
_CfprApEpqosEgressHostControl_Type = CfprApQosHostControl
_CfprApEpqosEgressHostControl_Object = MibTableColumn
cfprApEpqosEgressHostControl = _CfprApEpqosEgressHostControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1, 5),
    _CfprApEpqosEgressHostControl_Type()
)
cfprApEpqosEgressHostControl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosEgressHostControl.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressHostControl.setDescription("Cisco Firepower epqos:Egress:hostControl managed object property")
_CfprApEpqosEgressName_Type = SnmpAdminString
_CfprApEpqosEgressName_Object = MibTableColumn
cfprApEpqosEgressName = _CfprApEpqosEgressName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1, 6),
    _CfprApEpqosEgressName_Type()
)
cfprApEpqosEgressName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosEgressName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressName.setDescription("Cisco Firepower epqos:Egress:name managed object property")
_CfprApEpqosEgressOperPrio_Type = CfprApQosPriority
_CfprApEpqosEgressOperPrio_Object = MibTableColumn
cfprApEpqosEgressOperPrio = _CfprApEpqosEgressOperPrio_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1, 7),
    _CfprApEpqosEgressOperPrio_Type()
)
cfprApEpqosEgressOperPrio.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosEgressOperPrio.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressOperPrio.setDescription("Cisco Firepower epqos:Egress:operPrio managed object property")
_CfprApEpqosEgressPrio_Type = CfprApQosPriority
_CfprApEpqosEgressPrio_Object = MibTableColumn
cfprApEpqosEgressPrio = _CfprApEpqosEgressPrio_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1, 8),
    _CfprApEpqosEgressPrio_Type()
)
cfprApEpqosEgressPrio.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosEgressPrio.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressPrio.setDescription("Cisco Firepower epqos:Egress:prio managed object property")
_CfprApEpqosEgressRate_Type = Gauge32
_CfprApEpqosEgressRate_Object = MibTableColumn
cfprApEpqosEgressRate = _CfprApEpqosEgressRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 19, 9, 1, 9),
    _CfprApEpqosEgressRate_Type()
)
cfprApEpqosEgressRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApEpqosEgressRate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApEpqosEgressRate.setDescription("Cisco Firepower epqos:Egress:rate managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-EPQOS-MIB",
    **{"cfprApEpqosObjects": cfprApEpqosObjects,
       "cfprApEpqosDefinitionTable": cfprApEpqosDefinitionTable,
       "cfprApEpqosDefinitionEntry": cfprApEpqosDefinitionEntry,
       "cfprApEpqosDefinitionInstanceId": cfprApEpqosDefinitionInstanceId,
       "cfprApEpqosDefinitionDn": cfprApEpqosDefinitionDn,
       "cfprApEpqosDefinitionRn": cfprApEpqosDefinitionRn,
       "cfprApEpqosDefinitionDescr": cfprApEpqosDefinitionDescr,
       "cfprApEpqosDefinitionFsmDescr": cfprApEpqosDefinitionFsmDescr,
       "cfprApEpqosDefinitionFsmPrev": cfprApEpqosDefinitionFsmPrev,
       "cfprApEpqosDefinitionFsmProgr": cfprApEpqosDefinitionFsmProgr,
       "cfprApEpqosDefinitionFsmRmtInvErrCode": cfprApEpqosDefinitionFsmRmtInvErrCode,
       "cfprApEpqosDefinitionFsmRmtInvErrDescr": cfprApEpqosDefinitionFsmRmtInvErrDescr,
       "cfprApEpqosDefinitionFsmRmtInvRslt": cfprApEpqosDefinitionFsmRmtInvRslt,
       "cfprApEpqosDefinitionFsmStageDescr": cfprApEpqosDefinitionFsmStageDescr,
       "cfprApEpqosDefinitionFsmStamp": cfprApEpqosDefinitionFsmStamp,
       "cfprApEpqosDefinitionFsmStatus": cfprApEpqosDefinitionFsmStatus,
       "cfprApEpqosDefinitionFsmTry": cfprApEpqosDefinitionFsmTry,
       "cfprApEpqosDefinitionIntId": cfprApEpqosDefinitionIntId,
       "cfprApEpqosDefinitionName": cfprApEpqosDefinitionName,
       "cfprApEpqosDefinitionPolicyLevel": cfprApEpqosDefinitionPolicyLevel,
       "cfprApEpqosDefinitionPolicyOwner": cfprApEpqosDefinitionPolicyOwner,
       "cfprApEpqosDefinitionDelTaskTable": cfprApEpqosDefinitionDelTaskTable,
       "cfprApEpqosDefinitionDelTaskEntry": cfprApEpqosDefinitionDelTaskEntry,
       "cfprApEpqosDefinitionDelTaskInstanceId": cfprApEpqosDefinitionDelTaskInstanceId,
       "cfprApEpqosDefinitionDelTaskDn": cfprApEpqosDefinitionDelTaskDn,
       "cfprApEpqosDefinitionDelTaskRn": cfprApEpqosDefinitionDelTaskRn,
       "cfprApEpqosDefinitionDelTaskDefDn": cfprApEpqosDefinitionDelTaskDefDn,
       "cfprApEpqosDefinitionDelTaskDefIntId": cfprApEpqosDefinitionDelTaskDefIntId,
       "cfprApEpqosDefinitionDelTaskDescr": cfprApEpqosDefinitionDelTaskDescr,
       "cfprApEpqosDefinitionDelTaskFsmDescr": cfprApEpqosDefinitionDelTaskFsmDescr,
       "cfprApEpqosDefinitionDelTaskFsmPrev": cfprApEpqosDefinitionDelTaskFsmPrev,
       "cfprApEpqosDefinitionDelTaskFsmProgr": cfprApEpqosDefinitionDelTaskFsmProgr,
       "cfprApEpqosDefinitionDelTaskFsmRmtInvErrCode": cfprApEpqosDefinitionDelTaskFsmRmtInvErrCode,
       "cfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr": cfprApEpqosDefinitionDelTaskFsmRmtInvErrDescr,
       "cfprApEpqosDefinitionDelTaskFsmRmtInvRslt": cfprApEpqosDefinitionDelTaskFsmRmtInvRslt,
       "cfprApEpqosDefinitionDelTaskFsmStageDescr": cfprApEpqosDefinitionDelTaskFsmStageDescr,
       "cfprApEpqosDefinitionDelTaskFsmStamp": cfprApEpqosDefinitionDelTaskFsmStamp,
       "cfprApEpqosDefinitionDelTaskFsmStatus": cfprApEpqosDefinitionDelTaskFsmStatus,
       "cfprApEpqosDefinitionDelTaskFsmTry": cfprApEpqosDefinitionDelTaskFsmTry,
       "cfprApEpqosDefinitionDelTaskIntId": cfprApEpqosDefinitionDelTaskIntId,
       "cfprApEpqosDefinitionDelTaskName": cfprApEpqosDefinitionDelTaskName,
       "cfprApEpqosDefinitionDelTaskPolicyLevel": cfprApEpqosDefinitionDelTaskPolicyLevel,
       "cfprApEpqosDefinitionDelTaskPolicyOwner": cfprApEpqosDefinitionDelTaskPolicyOwner,
       "cfprApEpqosDefinitionDelTaskFsmTable": cfprApEpqosDefinitionDelTaskFsmTable,
       "cfprApEpqosDefinitionDelTaskFsmEntry": cfprApEpqosDefinitionDelTaskFsmEntry,
       "cfprApEpqosDefinitionDelTaskFsmInstanceId": cfprApEpqosDefinitionDelTaskFsmInstanceId,
       "cfprApEpqosDefinitionDelTaskFsmDn": cfprApEpqosDefinitionDelTaskFsmDn,
       "cfprApEpqosDefinitionDelTaskFsmRn": cfprApEpqosDefinitionDelTaskFsmRn,
       "cfprApEpqosDefinitionDelTaskFsmCompletionTime": cfprApEpqosDefinitionDelTaskFsmCompletionTime,
       "cfprApEpqosDefinitionDelTaskFsmCurrentFsm": cfprApEpqosDefinitionDelTaskFsmCurrentFsm,
       "cfprApEpqosDefinitionDelTaskFsmDescrData": cfprApEpqosDefinitionDelTaskFsmDescrData,
       "cfprApEpqosDefinitionDelTaskFsmFsmStatus": cfprApEpqosDefinitionDelTaskFsmFsmStatus,
       "cfprApEpqosDefinitionDelTaskFsmProgress": cfprApEpqosDefinitionDelTaskFsmProgress,
       "cfprApEpqosDefinitionDelTaskFsmRmtErrCode": cfprApEpqosDefinitionDelTaskFsmRmtErrCode,
       "cfprApEpqosDefinitionDelTaskFsmRmtErrDescr": cfprApEpqosDefinitionDelTaskFsmRmtErrDescr,
       "cfprApEpqosDefinitionDelTaskFsmRmtRslt": cfprApEpqosDefinitionDelTaskFsmRmtRslt,
       "cfprApEpqosDefinitionDelTaskFsmStageTable": cfprApEpqosDefinitionDelTaskFsmStageTable,
       "cfprApEpqosDefinitionDelTaskFsmStageEntry": cfprApEpqosDefinitionDelTaskFsmStageEntry,
       "cfprApEpqosDefinitionDelTaskFsmStageInstanceId": cfprApEpqosDefinitionDelTaskFsmStageInstanceId,
       "cfprApEpqosDefinitionDelTaskFsmStageDn": cfprApEpqosDefinitionDelTaskFsmStageDn,
       "cfprApEpqosDefinitionDelTaskFsmStageRn": cfprApEpqosDefinitionDelTaskFsmStageRn,
       "cfprApEpqosDefinitionDelTaskFsmStageDescrData": cfprApEpqosDefinitionDelTaskFsmStageDescrData,
       "cfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime": cfprApEpqosDefinitionDelTaskFsmStageLastUpdateTime,
       "cfprApEpqosDefinitionDelTaskFsmStageName": cfprApEpqosDefinitionDelTaskFsmStageName,
       "cfprApEpqosDefinitionDelTaskFsmStageOrder": cfprApEpqosDefinitionDelTaskFsmStageOrder,
       "cfprApEpqosDefinitionDelTaskFsmStageRetry": cfprApEpqosDefinitionDelTaskFsmStageRetry,
       "cfprApEpqosDefinitionDelTaskFsmStageStageStatus": cfprApEpqosDefinitionDelTaskFsmStageStageStatus,
       "cfprApEpqosDefinitionDelTaskFsmTaskTable": cfprApEpqosDefinitionDelTaskFsmTaskTable,
       "cfprApEpqosDefinitionDelTaskFsmTaskEntry": cfprApEpqosDefinitionDelTaskFsmTaskEntry,
       "cfprApEpqosDefinitionDelTaskFsmTaskInstanceId": cfprApEpqosDefinitionDelTaskFsmTaskInstanceId,
       "cfprApEpqosDefinitionDelTaskFsmTaskDn": cfprApEpqosDefinitionDelTaskFsmTaskDn,
       "cfprApEpqosDefinitionDelTaskFsmTaskRn": cfprApEpqosDefinitionDelTaskFsmTaskRn,
       "cfprApEpqosDefinitionDelTaskFsmTaskCompletion": cfprApEpqosDefinitionDelTaskFsmTaskCompletion,
       "cfprApEpqosDefinitionDelTaskFsmTaskFlags": cfprApEpqosDefinitionDelTaskFsmTaskFlags,
       "cfprApEpqosDefinitionDelTaskFsmTaskItem": cfprApEpqosDefinitionDelTaskFsmTaskItem,
       "cfprApEpqosDefinitionDelTaskFsmTaskSeqId": cfprApEpqosDefinitionDelTaskFsmTaskSeqId,
       "cfprApEpqosDefinitionFsmTable": cfprApEpqosDefinitionFsmTable,
       "cfprApEpqosDefinitionFsmEntry": cfprApEpqosDefinitionFsmEntry,
       "cfprApEpqosDefinitionFsmInstanceId": cfprApEpqosDefinitionFsmInstanceId,
       "cfprApEpqosDefinitionFsmDn": cfprApEpqosDefinitionFsmDn,
       "cfprApEpqosDefinitionFsmRn": cfprApEpqosDefinitionFsmRn,
       "cfprApEpqosDefinitionFsmCompletionTime": cfprApEpqosDefinitionFsmCompletionTime,
       "cfprApEpqosDefinitionFsmCurrentFsm": cfprApEpqosDefinitionFsmCurrentFsm,
       "cfprApEpqosDefinitionFsmDescrData": cfprApEpqosDefinitionFsmDescrData,
       "cfprApEpqosDefinitionFsmFsmStatus": cfprApEpqosDefinitionFsmFsmStatus,
       "cfprApEpqosDefinitionFsmProgress": cfprApEpqosDefinitionFsmProgress,
       "cfprApEpqosDefinitionFsmRmtErrCode": cfprApEpqosDefinitionFsmRmtErrCode,
       "cfprApEpqosDefinitionFsmRmtErrDescr": cfprApEpqosDefinitionFsmRmtErrDescr,
       "cfprApEpqosDefinitionFsmRmtRslt": cfprApEpqosDefinitionFsmRmtRslt,
       "cfprApEpqosDefinitionFsmStageTable": cfprApEpqosDefinitionFsmStageTable,
       "cfprApEpqosDefinitionFsmStageEntry": cfprApEpqosDefinitionFsmStageEntry,
       "cfprApEpqosDefinitionFsmStageInstanceId": cfprApEpqosDefinitionFsmStageInstanceId,
       "cfprApEpqosDefinitionFsmStageDn": cfprApEpqosDefinitionFsmStageDn,
       "cfprApEpqosDefinitionFsmStageRn": cfprApEpqosDefinitionFsmStageRn,
       "cfprApEpqosDefinitionFsmStageDescrData": cfprApEpqosDefinitionFsmStageDescrData,
       "cfprApEpqosDefinitionFsmStageLastUpdateTime": cfprApEpqosDefinitionFsmStageLastUpdateTime,
       "cfprApEpqosDefinitionFsmStageName": cfprApEpqosDefinitionFsmStageName,
       "cfprApEpqosDefinitionFsmStageOrder": cfprApEpqosDefinitionFsmStageOrder,
       "cfprApEpqosDefinitionFsmStageRetry": cfprApEpqosDefinitionFsmStageRetry,
       "cfprApEpqosDefinitionFsmStageStageStatus": cfprApEpqosDefinitionFsmStageStageStatus,
       "cfprApEpqosDefinitionFsmTaskTable": cfprApEpqosDefinitionFsmTaskTable,
       "cfprApEpqosDefinitionFsmTaskEntry": cfprApEpqosDefinitionFsmTaskEntry,
       "cfprApEpqosDefinitionFsmTaskInstanceId": cfprApEpqosDefinitionFsmTaskInstanceId,
       "cfprApEpqosDefinitionFsmTaskDn": cfprApEpqosDefinitionFsmTaskDn,
       "cfprApEpqosDefinitionFsmTaskRn": cfprApEpqosDefinitionFsmTaskRn,
       "cfprApEpqosDefinitionFsmTaskCompletion": cfprApEpqosDefinitionFsmTaskCompletion,
       "cfprApEpqosDefinitionFsmTaskFlags": cfprApEpqosDefinitionFsmTaskFlags,
       "cfprApEpqosDefinitionFsmTaskItem": cfprApEpqosDefinitionFsmTaskItem,
       "cfprApEpqosDefinitionFsmTaskSeqId": cfprApEpqosDefinitionFsmTaskSeqId,
       "cfprApEpqosEgressTable": cfprApEpqosEgressTable,
       "cfprApEpqosEgressEntry": cfprApEpqosEgressEntry,
       "cfprApEpqosEgressInstanceId": cfprApEpqosEgressInstanceId,
       "cfprApEpqosEgressDn": cfprApEpqosEgressDn,
       "cfprApEpqosEgressRn": cfprApEpqosEgressRn,
       "cfprApEpqosEgressBurst": cfprApEpqosEgressBurst,
       "cfprApEpqosEgressHostControl": cfprApEpqosEgressHostControl,
       "cfprApEpqosEgressName": cfprApEpqosEgressName,
       "cfprApEpqosEgressOperPrio": cfprApEpqosEgressOperPrio,
       "cfprApEpqosEgressPrio": cfprApEpqosEgressPrio,
       "cfprApEpqosEgressRate": cfprApEpqosEgressRate}
)
