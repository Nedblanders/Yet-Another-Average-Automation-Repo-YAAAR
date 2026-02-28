# SNMP MIB module (CISCO-FIREPOWER-AP-IDENT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-IDENT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:20:55 2026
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
 CfprApFsmCompletion,
 CfprApFsmFlags,
 CfprApFsmFsmStageStatus,
 CfprApIdentConsType,
 CfprApIdentIdDefinedInIdm,
 CfprApIdentIdentReqIntent,
 CfprApIdentIdentRequestFsmCurrentFsm,
 CfprApIdentIdentRequestFsmStageName,
 CfprApIdentIdentRequestFsmTaskItem,
 CfprApIdentIdentType,
 CfprApIdentMetaSystemFsmCurrentFsm,
 CfprApIdentMetaSystemFsmStageName,
 CfprApIdentMetaSystemFsmTaskItem,
 CfprApIdentRetStatus) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApConditionRemoteInvRslt",
    "CfprApFsmCompletion",
    "CfprApFsmFlags",
    "CfprApFsmFsmStageStatus",
    "CfprApIdentConsType",
    "CfprApIdentIdDefinedInIdm",
    "CfprApIdentIdentReqIntent",
    "CfprApIdentIdentRequestFsmCurrentFsm",
    "CfprApIdentIdentRequestFsmStageName",
    "CfprApIdentIdentRequestFsmTaskItem",
    "CfprApIdentIdentType",
    "CfprApIdentMetaSystemFsmCurrentFsm",
    "CfprApIdentMetaSystemFsmStageName",
    "CfprApIdentMetaSystemFsmTaskItem",
    "CfprApIdentRetStatus")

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

cfprApIdentObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36)
)
if mibBuilder.loadTexts:
    cfprApIdentObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApIdentObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApIdentObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApIdentObjects.setDescription("MIB representation of the Cisco Firepower IDENT management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApIdentIdentCtxTable_Object = MibTable
cfprApIdentIdentCtxTable = _CfprApIdentIdentCtxTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1)
)
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxTable.setDescription("Cisco Firepower ident:IdentCtx managed object table")
_CfprApIdentIdentCtxEntry_Object = MibTableRow
cfprApIdentIdentCtxEntry = _CfprApIdentIdentCtxEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1)
)
cfprApIdentIdentCtxEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentIdentCtxInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxEntry.setDescription("Entry for the cfprApIdentIdentCtxTable table.")
_CfprApIdentIdentCtxInstanceId_Type = CfprApManagedObjectId
_CfprApIdentIdentCtxInstanceId_Object = MibTableColumn
cfprApIdentIdentCtxInstanceId = _CfprApIdentIdentCtxInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 1),
    _CfprApIdentIdentCtxInstanceId_Type()
)
cfprApIdentIdentCtxInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentIdentCtxDn_Type = CfprApManagedObjectDn
_CfprApIdentIdentCtxDn_Object = MibTableColumn
cfprApIdentIdentCtxDn = _CfprApIdentIdentCtxDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 2),
    _CfprApIdentIdentCtxDn_Type()
)
cfprApIdentIdentCtxDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxDn.setDescription("Cisco Firepower ident:IdentCtx:dn managed object property")
_CfprApIdentIdentCtxRn_Type = SnmpAdminString
_CfprApIdentIdentCtxRn_Object = MibTableColumn
cfprApIdentIdentCtxRn = _CfprApIdentIdentCtxRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 3),
    _CfprApIdentIdentCtxRn_Type()
)
cfprApIdentIdentCtxRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxRn.setDescription("Cisco Firepower ident:IdentCtx:rn managed object property")
_CfprApIdentIdentCtxAssigned_Type = SnmpAdminString
_CfprApIdentIdentCtxAssigned_Object = MibTableColumn
cfprApIdentIdentCtxAssigned = _CfprApIdentIdentCtxAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 4),
    _CfprApIdentIdentCtxAssigned_Type()
)
cfprApIdentIdentCtxAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxAssigned.setDescription("Cisco Firepower ident:IdentCtx:assigned managed object property")
_CfprApIdentIdentCtxConsDn_Type = SnmpAdminString
_CfprApIdentIdentCtxConsDn_Object = MibTableColumn
cfprApIdentIdentCtxConsDn = _CfprApIdentIdentCtxConsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 5),
    _CfprApIdentIdentCtxConsDn_Type()
)
cfprApIdentIdentCtxConsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxConsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxConsDn.setDescription("Cisco Firepower ident:IdentCtx:consDn managed object property")
_CfprApIdentIdentCtxConsType_Type = CfprApIdentConsType
_CfprApIdentIdentCtxConsType_Object = MibTableColumn
cfprApIdentIdentCtxConsType = _CfprApIdentIdentCtxConsType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 6),
    _CfprApIdentIdentCtxConsType_Type()
)
cfprApIdentIdentCtxConsType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxConsType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxConsType.setDescription("Cisco Firepower ident:IdentCtx:consType managed object property")
_CfprApIdentIdentCtxDefinedInIdm_Type = CfprApIdentIdDefinedInIdm
_CfprApIdentIdentCtxDefinedInIdm_Object = MibTableColumn
cfprApIdentIdentCtxDefinedInIdm = _CfprApIdentIdentCtxDefinedInIdm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 7),
    _CfprApIdentIdentCtxDefinedInIdm_Type()
)
cfprApIdentIdentCtxDefinedInIdm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxDefinedInIdm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxDefinedInIdm.setDescription("Cisco Firepower ident:IdentCtx:definedInIdm managed object property")
_CfprApIdentIdentCtxGlobalAssignedCnt_Type = Gauge32
_CfprApIdentIdentCtxGlobalAssignedCnt_Object = MibTableColumn
cfprApIdentIdentCtxGlobalAssignedCnt = _CfprApIdentIdentCtxGlobalAssignedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 8),
    _CfprApIdentIdentCtxGlobalAssignedCnt_Type()
)
cfprApIdentIdentCtxGlobalAssignedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxGlobalAssignedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxGlobalAssignedCnt.setDescription("Cisco Firepower ident:IdentCtx:globalAssignedCnt managed object property")
_CfprApIdentIdentCtxGlobalDefinedCnt_Type = Gauge32
_CfprApIdentIdentCtxGlobalDefinedCnt_Object = MibTableColumn
cfprApIdentIdentCtxGlobalDefinedCnt = _CfprApIdentIdentCtxGlobalDefinedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 9),
    _CfprApIdentIdentCtxGlobalDefinedCnt_Type()
)
cfprApIdentIdentCtxGlobalDefinedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxGlobalDefinedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxGlobalDefinedCnt.setDescription("Cisco Firepower ident:IdentCtx:globalDefinedCnt managed object property")
_CfprApIdentIdentCtxIdentPoolName_Type = SnmpAdminString
_CfprApIdentIdentCtxIdentPoolName_Object = MibTableColumn
cfprApIdentIdentCtxIdentPoolName = _CfprApIdentIdentCtxIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 10),
    _CfprApIdentIdentCtxIdentPoolName_Type()
)
cfprApIdentIdentCtxIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxIdentPoolName.setDescription("Cisco Firepower ident:IdentCtx:identPoolName managed object property")
_CfprApIdentIdentCtxIdentType_Type = CfprApIdentIdentType
_CfprApIdentIdentCtxIdentType_Object = MibTableColumn
cfprApIdentIdentCtxIdentType = _CfprApIdentIdentCtxIdentType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 11),
    _CfprApIdentIdentCtxIdentType_Type()
)
cfprApIdentIdentCtxIdentType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxIdentType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxIdentType.setDescription("Cisco Firepower ident:IdentCtx:identType managed object property")
_CfprApIdentIdentCtxIntent_Type = CfprApIdentIdentReqIntent
_CfprApIdentIdentCtxIntent_Object = MibTableColumn
cfprApIdentIdentCtxIntent = _CfprApIdentIdentCtxIntent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 12),
    _CfprApIdentIdentCtxIntent_Type()
)
cfprApIdentIdentCtxIntent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxIntent.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxIntent.setDescription("Cisco Firepower ident:IdentCtx:intent managed object property")
_CfprApIdentIdentCtxIsAssignedLocally_Type = TruthValue
_CfprApIdentIdentCtxIsAssignedLocally_Object = MibTableColumn
cfprApIdentIdentCtxIsAssignedLocally = _CfprApIdentIdentCtxIsAssignedLocally_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 13),
    _CfprApIdentIdentCtxIsAssignedLocally_Type()
)
cfprApIdentIdentCtxIsAssignedLocally.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxIsAssignedLocally.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxIsAssignedLocally.setDescription("Cisco Firepower ident:IdentCtx:isAssignedLocally managed object property")
_CfprApIdentIdentCtxPoolDn_Type = SnmpAdminString
_CfprApIdentIdentCtxPoolDn_Object = MibTableColumn
cfprApIdentIdentCtxPoolDn = _CfprApIdentIdentCtxPoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 14),
    _CfprApIdentIdentCtxPoolDn_Type()
)
cfprApIdentIdentCtxPoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxPoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxPoolDn.setDescription("Cisco Firepower ident:IdentCtx:poolDn managed object property")
_CfprApIdentIdentCtxPoolOrgDn_Type = SnmpAdminString
_CfprApIdentIdentCtxPoolOrgDn_Object = MibTableColumn
cfprApIdentIdentCtxPoolOrgDn = _CfprApIdentIdentCtxPoolOrgDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 15),
    _CfprApIdentIdentCtxPoolOrgDn_Type()
)
cfprApIdentIdentCtxPoolOrgDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxPoolOrgDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxPoolOrgDn.setDescription("Cisco Firepower ident:IdentCtx:poolOrgDn managed object property")
_CfprApIdentIdentCtxPooledId_Type = Gauge32
_CfprApIdentIdentCtxPooledId_Object = MibTableColumn
cfprApIdentIdentCtxPooledId = _CfprApIdentIdentCtxPooledId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 16),
    _CfprApIdentIdentCtxPooledId_Type()
)
cfprApIdentIdentCtxPooledId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxPooledId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxPooledId.setDescription("Cisco Firepower ident:IdentCtx:pooledId managed object property")
_CfprApIdentIdentCtxRetStatus_Type = CfprApIdentRetStatus
_CfprApIdentIdentCtxRetStatus_Object = MibTableColumn
cfprApIdentIdentCtxRetStatus = _CfprApIdentIdentCtxRetStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 17),
    _CfprApIdentIdentCtxRetStatus_Type()
)
cfprApIdentIdentCtxRetStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxRetStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxRetStatus.setDescription("Cisco Firepower ident:IdentCtx:retStatus managed object property")
_CfprApIdentIdentCtxSeqNum_Type = Gauge32
_CfprApIdentIdentCtxSeqNum_Object = MibTableColumn
cfprApIdentIdentCtxSeqNum = _CfprApIdentIdentCtxSeqNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 18),
    _CfprApIdentIdentCtxSeqNum_Type()
)
cfprApIdentIdentCtxSeqNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSeqNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSeqNum.setDescription("Cisco Firepower ident:IdentCtx:seqNum managed object property")
_CfprApIdentIdentCtxSupplId1_Type = SnmpAdminString
_CfprApIdentIdentCtxSupplId1_Object = MibTableColumn
cfprApIdentIdentCtxSupplId1 = _CfprApIdentIdentCtxSupplId1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 19),
    _CfprApIdentIdentCtxSupplId1_Type()
)
cfprApIdentIdentCtxSupplId1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSupplId1.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSupplId1.setDescription("Cisco Firepower ident:IdentCtx:supplId1 managed object property")
_CfprApIdentIdentCtxSupplId2_Type = SnmpAdminString
_CfprApIdentIdentCtxSupplId2_Object = MibTableColumn
cfprApIdentIdentCtxSupplId2 = _CfprApIdentIdentCtxSupplId2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 20),
    _CfprApIdentIdentCtxSupplId2_Type()
)
cfprApIdentIdentCtxSupplId2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSupplId2.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSupplId2.setDescription("Cisco Firepower ident:IdentCtx:supplId2 managed object property")
_CfprApIdentIdentCtxSupplId3_Type = SnmpAdminString
_CfprApIdentIdentCtxSupplId3_Object = MibTableColumn
cfprApIdentIdentCtxSupplId3 = _CfprApIdentIdentCtxSupplId3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 21),
    _CfprApIdentIdentCtxSupplId3_Type()
)
cfprApIdentIdentCtxSupplId3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSupplId3.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSupplId3.setDescription("Cisco Firepower ident:IdentCtx:supplId3 managed object property")
_CfprApIdentIdentCtxSupplId4_Type = SnmpAdminString
_CfprApIdentIdentCtxSupplId4_Object = MibTableColumn
cfprApIdentIdentCtxSupplId4 = _CfprApIdentIdentCtxSupplId4_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 1, 1, 22),
    _CfprApIdentIdentCtxSupplId4_Type()
)
cfprApIdentIdentCtxSupplId4.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSupplId4.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentCtxSupplId4.setDescription("Cisco Firepower ident:IdentCtx:supplId4 managed object property")
_CfprApIdentIdentRequestTable_Object = MibTable
cfprApIdentIdentRequestTable = _CfprApIdentIdentRequestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2)
)
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestTable.setDescription("Cisco Firepower ident:IdentRequest managed object table")
_CfprApIdentIdentRequestEntry_Object = MibTableRow
cfprApIdentIdentRequestEntry = _CfprApIdentIdentRequestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1)
)
cfprApIdentIdentRequestEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentIdentRequestInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestEntry.setDescription("Entry for the cfprApIdentIdentRequestTable table.")
_CfprApIdentIdentRequestInstanceId_Type = CfprApManagedObjectId
_CfprApIdentIdentRequestInstanceId_Object = MibTableColumn
cfprApIdentIdentRequestInstanceId = _CfprApIdentIdentRequestInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 1),
    _CfprApIdentIdentRequestInstanceId_Type()
)
cfprApIdentIdentRequestInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentIdentRequestDn_Type = CfprApManagedObjectDn
_CfprApIdentIdentRequestDn_Object = MibTableColumn
cfprApIdentIdentRequestDn = _CfprApIdentIdentRequestDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 2),
    _CfprApIdentIdentRequestDn_Type()
)
cfprApIdentIdentRequestDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestDn.setDescription("Cisco Firepower ident:IdentRequest:dn managed object property")
_CfprApIdentIdentRequestRn_Type = SnmpAdminString
_CfprApIdentIdentRequestRn_Object = MibTableColumn
cfprApIdentIdentRequestRn = _CfprApIdentIdentRequestRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 3),
    _CfprApIdentIdentRequestRn_Type()
)
cfprApIdentIdentRequestRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestRn.setDescription("Cisco Firepower ident:IdentRequest:rn managed object property")
_CfprApIdentIdentRequestEpDn_Type = SnmpAdminString
_CfprApIdentIdentRequestEpDn_Object = MibTableColumn
cfprApIdentIdentRequestEpDn = _CfprApIdentIdentRequestEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 4),
    _CfprApIdentIdentRequestEpDn_Type()
)
cfprApIdentIdentRequestEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestEpDn.setDescription("Cisco Firepower ident:IdentRequest:epDn managed object property")
_CfprApIdentIdentRequestFsmDescr_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmDescr_Object = MibTableColumn
cfprApIdentIdentRequestFsmDescr = _CfprApIdentIdentRequestFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 5),
    _CfprApIdentIdentRequestFsmDescr_Type()
)
cfprApIdentIdentRequestFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmDescr.setDescription("Cisco Firepower ident:IdentRequest:fsmDescr managed object property")
_CfprApIdentIdentRequestFsmPrev_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmPrev_Object = MibTableColumn
cfprApIdentIdentRequestFsmPrev = _CfprApIdentIdentRequestFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 6),
    _CfprApIdentIdentRequestFsmPrev_Type()
)
cfprApIdentIdentRequestFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmPrev.setDescription("Cisco Firepower ident:IdentRequest:fsmPrev managed object property")
_CfprApIdentIdentRequestFsmProgr_Type = Gauge32
_CfprApIdentIdentRequestFsmProgr_Object = MibTableColumn
cfprApIdentIdentRequestFsmProgr = _CfprApIdentIdentRequestFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 7),
    _CfprApIdentIdentRequestFsmProgr_Type()
)
cfprApIdentIdentRequestFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmProgr.setDescription("Cisco Firepower ident:IdentRequest:fsmProgr managed object property")
_CfprApIdentIdentRequestFsmRmtInvErrCode_Type = Gauge32
_CfprApIdentIdentRequestFsmRmtInvErrCode_Object = MibTableColumn
cfprApIdentIdentRequestFsmRmtInvErrCode = _CfprApIdentIdentRequestFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 8),
    _CfprApIdentIdentRequestFsmRmtInvErrCode_Type()
)
cfprApIdentIdentRequestFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtInvErrCode.setDescription("Cisco Firepower ident:IdentRequest:fsmRmtInvErrCode managed object property")
_CfprApIdentIdentRequestFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmRmtInvErrDescr_Object = MibTableColumn
cfprApIdentIdentRequestFsmRmtInvErrDescr = _CfprApIdentIdentRequestFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 9),
    _CfprApIdentIdentRequestFsmRmtInvErrDescr_Type()
)
cfprApIdentIdentRequestFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtInvErrDescr.setDescription("Cisco Firepower ident:IdentRequest:fsmRmtInvErrDescr managed object property")
_CfprApIdentIdentRequestFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApIdentIdentRequestFsmRmtInvRslt_Object = MibTableColumn
cfprApIdentIdentRequestFsmRmtInvRslt = _CfprApIdentIdentRequestFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 10),
    _CfprApIdentIdentRequestFsmRmtInvRslt_Type()
)
cfprApIdentIdentRequestFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtInvRslt.setDescription("Cisco Firepower ident:IdentRequest:fsmRmtInvRslt managed object property")
_CfprApIdentIdentRequestFsmStageDescr_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmStageDescr_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageDescr = _CfprApIdentIdentRequestFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 11),
    _CfprApIdentIdentRequestFsmStageDescr_Type()
)
cfprApIdentIdentRequestFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageDescr.setDescription("Cisco Firepower ident:IdentRequest:fsmStageDescr managed object property")
_CfprApIdentIdentRequestFsmStamp_Type = DateAndTime
_CfprApIdentIdentRequestFsmStamp_Object = MibTableColumn
cfprApIdentIdentRequestFsmStamp = _CfprApIdentIdentRequestFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 12),
    _CfprApIdentIdentRequestFsmStamp_Type()
)
cfprApIdentIdentRequestFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStamp.setDescription("Cisco Firepower ident:IdentRequest:fsmStamp managed object property")
_CfprApIdentIdentRequestFsmStatus_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmStatus_Object = MibTableColumn
cfprApIdentIdentRequestFsmStatus = _CfprApIdentIdentRequestFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 13),
    _CfprApIdentIdentRequestFsmStatus_Type()
)
cfprApIdentIdentRequestFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStatus.setDescription("Cisco Firepower ident:IdentRequest:fsmStatus managed object property")
_CfprApIdentIdentRequestFsmTry_Type = Gauge32
_CfprApIdentIdentRequestFsmTry_Object = MibTableColumn
cfprApIdentIdentRequestFsmTry = _CfprApIdentIdentRequestFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 14),
    _CfprApIdentIdentRequestFsmTry_Type()
)
cfprApIdentIdentRequestFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTry.setDescription("Cisco Firepower ident:IdentRequest:fsmTry managed object property")
_CfprApIdentIdentRequestId_Type = Gauge32
_CfprApIdentIdentRequestId_Object = MibTableColumn
cfprApIdentIdentRequestId = _CfprApIdentIdentRequestId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 15),
    _CfprApIdentIdentRequestId_Type()
)
cfprApIdentIdentRequestId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestId.setDescription("Cisco Firepower ident:IdentRequest:id managed object property")
_CfprApIdentIdentRequestRequestSize_Type = Gauge32
_CfprApIdentIdentRequestRequestSize_Object = MibTableColumn
cfprApIdentIdentRequestRequestSize = _CfprApIdentIdentRequestRequestSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 16),
    _CfprApIdentIdentRequestRequestSize_Type()
)
cfprApIdentIdentRequestRequestSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestRequestSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestRequestSize.setDescription("Cisco Firepower ident:IdentRequest:requestSize managed object property")
_CfprApIdentIdentRequestSeqNum_Type = Gauge32
_CfprApIdentIdentRequestSeqNum_Object = MibTableColumn
cfprApIdentIdentRequestSeqNum = _CfprApIdentIdentRequestSeqNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 2, 1, 17),
    _CfprApIdentIdentRequestSeqNum_Type()
)
cfprApIdentIdentRequestSeqNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestSeqNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestSeqNum.setDescription("Cisco Firepower ident:IdentRequest:seqNum managed object property")
_CfprApIdentIdentRequestFsmTable_Object = MibTable
cfprApIdentIdentRequestFsmTable = _CfprApIdentIdentRequestFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3)
)
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTable.setDescription("Cisco Firepower ident:IdentRequestFsm managed object table")
_CfprApIdentIdentRequestFsmEntry_Object = MibTableRow
cfprApIdentIdentRequestFsmEntry = _CfprApIdentIdentRequestFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1)
)
cfprApIdentIdentRequestFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentIdentRequestFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmEntry.setDescription("Entry for the cfprApIdentIdentRequestFsmTable table.")
_CfprApIdentIdentRequestFsmInstanceId_Type = CfprApManagedObjectId
_CfprApIdentIdentRequestFsmInstanceId_Object = MibTableColumn
cfprApIdentIdentRequestFsmInstanceId = _CfprApIdentIdentRequestFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 1),
    _CfprApIdentIdentRequestFsmInstanceId_Type()
)
cfprApIdentIdentRequestFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentIdentRequestFsmDn_Type = CfprApManagedObjectDn
_CfprApIdentIdentRequestFsmDn_Object = MibTableColumn
cfprApIdentIdentRequestFsmDn = _CfprApIdentIdentRequestFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 2),
    _CfprApIdentIdentRequestFsmDn_Type()
)
cfprApIdentIdentRequestFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmDn.setDescription("Cisco Firepower ident:IdentRequestFsm:dn managed object property")
_CfprApIdentIdentRequestFsmRn_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmRn_Object = MibTableColumn
cfprApIdentIdentRequestFsmRn = _CfprApIdentIdentRequestFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 3),
    _CfprApIdentIdentRequestFsmRn_Type()
)
cfprApIdentIdentRequestFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRn.setDescription("Cisco Firepower ident:IdentRequestFsm:rn managed object property")
_CfprApIdentIdentRequestFsmCompletionTime_Type = DateAndTime
_CfprApIdentIdentRequestFsmCompletionTime_Object = MibTableColumn
cfprApIdentIdentRequestFsmCompletionTime = _CfprApIdentIdentRequestFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 4),
    _CfprApIdentIdentRequestFsmCompletionTime_Type()
)
cfprApIdentIdentRequestFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmCompletionTime.setDescription("Cisco Firepower ident:IdentRequestFsm:completionTime managed object property")
_CfprApIdentIdentRequestFsmCurrentFsm_Type = CfprApIdentIdentRequestFsmCurrentFsm
_CfprApIdentIdentRequestFsmCurrentFsm_Object = MibTableColumn
cfprApIdentIdentRequestFsmCurrentFsm = _CfprApIdentIdentRequestFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 5),
    _CfprApIdentIdentRequestFsmCurrentFsm_Type()
)
cfprApIdentIdentRequestFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmCurrentFsm.setDescription("Cisco Firepower ident:IdentRequestFsm:currentFsm managed object property")
_CfprApIdentIdentRequestFsmDescrData_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmDescrData_Object = MibTableColumn
cfprApIdentIdentRequestFsmDescrData = _CfprApIdentIdentRequestFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 6),
    _CfprApIdentIdentRequestFsmDescrData_Type()
)
cfprApIdentIdentRequestFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmDescrData.setDescription("Cisco Firepower ident:IdentRequestFsm:descr managed object property")
_CfprApIdentIdentRequestFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApIdentIdentRequestFsmFsmStatus_Object = MibTableColumn
cfprApIdentIdentRequestFsmFsmStatus = _CfprApIdentIdentRequestFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 7),
    _CfprApIdentIdentRequestFsmFsmStatus_Type()
)
cfprApIdentIdentRequestFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmFsmStatus.setDescription("Cisco Firepower ident:IdentRequestFsm:fsmStatus managed object property")
_CfprApIdentIdentRequestFsmProgress_Type = Gauge32
_CfprApIdentIdentRequestFsmProgress_Object = MibTableColumn
cfprApIdentIdentRequestFsmProgress = _CfprApIdentIdentRequestFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 8),
    _CfprApIdentIdentRequestFsmProgress_Type()
)
cfprApIdentIdentRequestFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmProgress.setDescription("Cisco Firepower ident:IdentRequestFsm:progress managed object property")
_CfprApIdentIdentRequestFsmRmtErrCode_Type = Gauge32
_CfprApIdentIdentRequestFsmRmtErrCode_Object = MibTableColumn
cfprApIdentIdentRequestFsmRmtErrCode = _CfprApIdentIdentRequestFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 9),
    _CfprApIdentIdentRequestFsmRmtErrCode_Type()
)
cfprApIdentIdentRequestFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtErrCode.setDescription("Cisco Firepower ident:IdentRequestFsm:rmtErrCode managed object property")
_CfprApIdentIdentRequestFsmRmtErrDescr_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmRmtErrDescr_Object = MibTableColumn
cfprApIdentIdentRequestFsmRmtErrDescr = _CfprApIdentIdentRequestFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 10),
    _CfprApIdentIdentRequestFsmRmtErrDescr_Type()
)
cfprApIdentIdentRequestFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtErrDescr.setDescription("Cisco Firepower ident:IdentRequestFsm:rmtErrDescr managed object property")
_CfprApIdentIdentRequestFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApIdentIdentRequestFsmRmtRslt_Object = MibTableColumn
cfprApIdentIdentRequestFsmRmtRslt = _CfprApIdentIdentRequestFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 3, 1, 11),
    _CfprApIdentIdentRequestFsmRmtRslt_Type()
)
cfprApIdentIdentRequestFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmRmtRslt.setDescription("Cisco Firepower ident:IdentRequestFsm:rmtRslt managed object property")
_CfprApIdentIdentRequestFsmStageTable_Object = MibTable
cfprApIdentIdentRequestFsmStageTable = _CfprApIdentIdentRequestFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4)
)
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageTable.setDescription("Cisco Firepower ident:IdentRequestFsmStage managed object table")
_CfprApIdentIdentRequestFsmStageEntry_Object = MibTableRow
cfprApIdentIdentRequestFsmStageEntry = _CfprApIdentIdentRequestFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1)
)
cfprApIdentIdentRequestFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentIdentRequestFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageEntry.setDescription("Entry for the cfprApIdentIdentRequestFsmStageTable table.")
_CfprApIdentIdentRequestFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApIdentIdentRequestFsmStageInstanceId_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageInstanceId = _CfprApIdentIdentRequestFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1, 1),
    _CfprApIdentIdentRequestFsmStageInstanceId_Type()
)
cfprApIdentIdentRequestFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentIdentRequestFsmStageDn_Type = CfprApManagedObjectDn
_CfprApIdentIdentRequestFsmStageDn_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageDn = _CfprApIdentIdentRequestFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1, 2),
    _CfprApIdentIdentRequestFsmStageDn_Type()
)
cfprApIdentIdentRequestFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageDn.setDescription("Cisco Firepower ident:IdentRequestFsmStage:dn managed object property")
_CfprApIdentIdentRequestFsmStageRn_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmStageRn_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageRn = _CfprApIdentIdentRequestFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1, 3),
    _CfprApIdentIdentRequestFsmStageRn_Type()
)
cfprApIdentIdentRequestFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageRn.setDescription("Cisco Firepower ident:IdentRequestFsmStage:rn managed object property")
_CfprApIdentIdentRequestFsmStageDescrData_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmStageDescrData_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageDescrData = _CfprApIdentIdentRequestFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1, 4),
    _CfprApIdentIdentRequestFsmStageDescrData_Type()
)
cfprApIdentIdentRequestFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageDescrData.setDescription("Cisco Firepower ident:IdentRequestFsmStage:descr managed object property")
_CfprApIdentIdentRequestFsmStageLastUpdateTime_Type = DateAndTime
_CfprApIdentIdentRequestFsmStageLastUpdateTime_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageLastUpdateTime = _CfprApIdentIdentRequestFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1, 5),
    _CfprApIdentIdentRequestFsmStageLastUpdateTime_Type()
)
cfprApIdentIdentRequestFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageLastUpdateTime.setDescription("Cisco Firepower ident:IdentRequestFsmStage:lastUpdateTime managed object property")
_CfprApIdentIdentRequestFsmStageName_Type = CfprApIdentIdentRequestFsmStageName
_CfprApIdentIdentRequestFsmStageName_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageName = _CfprApIdentIdentRequestFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1, 6),
    _CfprApIdentIdentRequestFsmStageName_Type()
)
cfprApIdentIdentRequestFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageName.setDescription("Cisco Firepower ident:IdentRequestFsmStage:name managed object property")
_CfprApIdentIdentRequestFsmStageOrder_Type = Gauge32
_CfprApIdentIdentRequestFsmStageOrder_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageOrder = _CfprApIdentIdentRequestFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1, 7),
    _CfprApIdentIdentRequestFsmStageOrder_Type()
)
cfprApIdentIdentRequestFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageOrder.setDescription("Cisco Firepower ident:IdentRequestFsmStage:order managed object property")
_CfprApIdentIdentRequestFsmStageRetry_Type = Gauge32
_CfprApIdentIdentRequestFsmStageRetry_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageRetry = _CfprApIdentIdentRequestFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1, 8),
    _CfprApIdentIdentRequestFsmStageRetry_Type()
)
cfprApIdentIdentRequestFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageRetry.setDescription("Cisco Firepower ident:IdentRequestFsmStage:retry managed object property")
_CfprApIdentIdentRequestFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApIdentIdentRequestFsmStageStageStatus_Object = MibTableColumn
cfprApIdentIdentRequestFsmStageStageStatus = _CfprApIdentIdentRequestFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 4, 1, 9),
    _CfprApIdentIdentRequestFsmStageStageStatus_Type()
)
cfprApIdentIdentRequestFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmStageStageStatus.setDescription("Cisco Firepower ident:IdentRequestFsmStage:stageStatus managed object property")
_CfprApIdentIdentRequestFsmTaskTable_Object = MibTable
cfprApIdentIdentRequestFsmTaskTable = _CfprApIdentIdentRequestFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 5)
)
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskTable.setDescription("Cisco Firepower ident:IdentRequestFsmTask managed object table")
_CfprApIdentIdentRequestFsmTaskEntry_Object = MibTableRow
cfprApIdentIdentRequestFsmTaskEntry = _CfprApIdentIdentRequestFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 5, 1)
)
cfprApIdentIdentRequestFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentIdentRequestFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskEntry.setDescription("Entry for the cfprApIdentIdentRequestFsmTaskTable table.")
_CfprApIdentIdentRequestFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApIdentIdentRequestFsmTaskInstanceId_Object = MibTableColumn
cfprApIdentIdentRequestFsmTaskInstanceId = _CfprApIdentIdentRequestFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 5, 1, 1),
    _CfprApIdentIdentRequestFsmTaskInstanceId_Type()
)
cfprApIdentIdentRequestFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentIdentRequestFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApIdentIdentRequestFsmTaskDn_Object = MibTableColumn
cfprApIdentIdentRequestFsmTaskDn = _CfprApIdentIdentRequestFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 5, 1, 2),
    _CfprApIdentIdentRequestFsmTaskDn_Type()
)
cfprApIdentIdentRequestFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskDn.setDescription("Cisco Firepower ident:IdentRequestFsmTask:dn managed object property")
_CfprApIdentIdentRequestFsmTaskRn_Type = SnmpAdminString
_CfprApIdentIdentRequestFsmTaskRn_Object = MibTableColumn
cfprApIdentIdentRequestFsmTaskRn = _CfprApIdentIdentRequestFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 5, 1, 3),
    _CfprApIdentIdentRequestFsmTaskRn_Type()
)
cfprApIdentIdentRequestFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskRn.setDescription("Cisco Firepower ident:IdentRequestFsmTask:rn managed object property")
_CfprApIdentIdentRequestFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApIdentIdentRequestFsmTaskCompletion_Object = MibTableColumn
cfprApIdentIdentRequestFsmTaskCompletion = _CfprApIdentIdentRequestFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 5, 1, 4),
    _CfprApIdentIdentRequestFsmTaskCompletion_Type()
)
cfprApIdentIdentRequestFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskCompletion.setDescription("Cisco Firepower ident:IdentRequestFsmTask:completion managed object property")
_CfprApIdentIdentRequestFsmTaskFlags_Type = CfprApFsmFlags
_CfprApIdentIdentRequestFsmTaskFlags_Object = MibTableColumn
cfprApIdentIdentRequestFsmTaskFlags = _CfprApIdentIdentRequestFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 5, 1, 5),
    _CfprApIdentIdentRequestFsmTaskFlags_Type()
)
cfprApIdentIdentRequestFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskFlags.setDescription("Cisco Firepower ident:IdentRequestFsmTask:flags managed object property")
_CfprApIdentIdentRequestFsmTaskItem_Type = CfprApIdentIdentRequestFsmTaskItem
_CfprApIdentIdentRequestFsmTaskItem_Object = MibTableColumn
cfprApIdentIdentRequestFsmTaskItem = _CfprApIdentIdentRequestFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 5, 1, 6),
    _CfprApIdentIdentRequestFsmTaskItem_Type()
)
cfprApIdentIdentRequestFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskItem.setDescription("Cisco Firepower ident:IdentRequestFsmTask:item managed object property")
_CfprApIdentIdentRequestFsmTaskSeqId_Type = Gauge32
_CfprApIdentIdentRequestFsmTaskSeqId_Object = MibTableColumn
cfprApIdentIdentRequestFsmTaskSeqId = _CfprApIdentIdentRequestFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 5, 1, 7),
    _CfprApIdentIdentRequestFsmTaskSeqId_Type()
)
cfprApIdentIdentRequestFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentIdentRequestFsmTaskSeqId.setDescription("Cisco Firepower ident:IdentRequestFsmTask:seqId managed object property")
_CfprApIdentMetaSystemTable_Object = MibTable
cfprApIdentMetaSystemTable = _CfprApIdentMetaSystemTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6)
)
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemTable.setDescription("Cisco Firepower ident:MetaSystem managed object table")
_CfprApIdentMetaSystemEntry_Object = MibTableRow
cfprApIdentMetaSystemEntry = _CfprApIdentMetaSystemEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1)
)
cfprApIdentMetaSystemEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentMetaSystemInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemEntry.setDescription("Entry for the cfprApIdentMetaSystemTable table.")
_CfprApIdentMetaSystemInstanceId_Type = CfprApManagedObjectId
_CfprApIdentMetaSystemInstanceId_Object = MibTableColumn
cfprApIdentMetaSystemInstanceId = _CfprApIdentMetaSystemInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 1),
    _CfprApIdentMetaSystemInstanceId_Type()
)
cfprApIdentMetaSystemInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentMetaSystemDn_Type = CfprApManagedObjectDn
_CfprApIdentMetaSystemDn_Object = MibTableColumn
cfprApIdentMetaSystemDn = _CfprApIdentMetaSystemDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 2),
    _CfprApIdentMetaSystemDn_Type()
)
cfprApIdentMetaSystemDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemDn.setDescription("Cisco Firepower ident:MetaSystem:dn managed object property")
_CfprApIdentMetaSystemRn_Type = SnmpAdminString
_CfprApIdentMetaSystemRn_Object = MibTableColumn
cfprApIdentMetaSystemRn = _CfprApIdentMetaSystemRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 3),
    _CfprApIdentMetaSystemRn_Type()
)
cfprApIdentMetaSystemRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemRn.setDescription("Cisco Firepower ident:MetaSystem:rn managed object property")
_CfprApIdentMetaSystemFsmDescr_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmDescr_Object = MibTableColumn
cfprApIdentMetaSystemFsmDescr = _CfprApIdentMetaSystemFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 4),
    _CfprApIdentMetaSystemFsmDescr_Type()
)
cfprApIdentMetaSystemFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmDescr.setDescription("Cisco Firepower ident:MetaSystem:fsmDescr managed object property")
_CfprApIdentMetaSystemFsmPrev_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmPrev_Object = MibTableColumn
cfprApIdentMetaSystemFsmPrev = _CfprApIdentMetaSystemFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 5),
    _CfprApIdentMetaSystemFsmPrev_Type()
)
cfprApIdentMetaSystemFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmPrev.setDescription("Cisco Firepower ident:MetaSystem:fsmPrev managed object property")
_CfprApIdentMetaSystemFsmProgr_Type = Gauge32
_CfprApIdentMetaSystemFsmProgr_Object = MibTableColumn
cfprApIdentMetaSystemFsmProgr = _CfprApIdentMetaSystemFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 6),
    _CfprApIdentMetaSystemFsmProgr_Type()
)
cfprApIdentMetaSystemFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmProgr.setDescription("Cisco Firepower ident:MetaSystem:fsmProgr managed object property")
_CfprApIdentMetaSystemFsmRmtInvErrCode_Type = Gauge32
_CfprApIdentMetaSystemFsmRmtInvErrCode_Object = MibTableColumn
cfprApIdentMetaSystemFsmRmtInvErrCode = _CfprApIdentMetaSystemFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 7),
    _CfprApIdentMetaSystemFsmRmtInvErrCode_Type()
)
cfprApIdentMetaSystemFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtInvErrCode.setDescription("Cisco Firepower ident:MetaSystem:fsmRmtInvErrCode managed object property")
_CfprApIdentMetaSystemFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmRmtInvErrDescr_Object = MibTableColumn
cfprApIdentMetaSystemFsmRmtInvErrDescr = _CfprApIdentMetaSystemFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 8),
    _CfprApIdentMetaSystemFsmRmtInvErrDescr_Type()
)
cfprApIdentMetaSystemFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtInvErrDescr.setDescription("Cisco Firepower ident:MetaSystem:fsmRmtInvErrDescr managed object property")
_CfprApIdentMetaSystemFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApIdentMetaSystemFsmRmtInvRslt_Object = MibTableColumn
cfprApIdentMetaSystemFsmRmtInvRslt = _CfprApIdentMetaSystemFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 9),
    _CfprApIdentMetaSystemFsmRmtInvRslt_Type()
)
cfprApIdentMetaSystemFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtInvRslt.setDescription("Cisco Firepower ident:MetaSystem:fsmRmtInvRslt managed object property")
_CfprApIdentMetaSystemFsmStageDescr_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmStageDescr_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageDescr = _CfprApIdentMetaSystemFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 10),
    _CfprApIdentMetaSystemFsmStageDescr_Type()
)
cfprApIdentMetaSystemFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageDescr.setDescription("Cisco Firepower ident:MetaSystem:fsmStageDescr managed object property")
_CfprApIdentMetaSystemFsmStamp_Type = DateAndTime
_CfprApIdentMetaSystemFsmStamp_Object = MibTableColumn
cfprApIdentMetaSystemFsmStamp = _CfprApIdentMetaSystemFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 11),
    _CfprApIdentMetaSystemFsmStamp_Type()
)
cfprApIdentMetaSystemFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStamp.setDescription("Cisco Firepower ident:MetaSystem:fsmStamp managed object property")
_CfprApIdentMetaSystemFsmStatus_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmStatus_Object = MibTableColumn
cfprApIdentMetaSystemFsmStatus = _CfprApIdentMetaSystemFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 12),
    _CfprApIdentMetaSystemFsmStatus_Type()
)
cfprApIdentMetaSystemFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStatus.setDescription("Cisco Firepower ident:MetaSystem:fsmStatus managed object property")
_CfprApIdentMetaSystemFsmTry_Type = Gauge32
_CfprApIdentMetaSystemFsmTry_Object = MibTableColumn
cfprApIdentMetaSystemFsmTry = _CfprApIdentMetaSystemFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 13),
    _CfprApIdentMetaSystemFsmTry_Type()
)
cfprApIdentMetaSystemFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTry.setDescription("Cisco Firepower ident:MetaSystem:fsmTry managed object property")
_CfprApIdentMetaSystemGeneration_Type = Gauge32
_CfprApIdentMetaSystemGeneration_Object = MibTableColumn
cfprApIdentMetaSystemGeneration = _CfprApIdentMetaSystemGeneration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 14),
    _CfprApIdentMetaSystemGeneration_Type()
)
cfprApIdentMetaSystemGeneration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemGeneration.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemGeneration.setDescription("Cisco Firepower ident:MetaSystem:generation managed object property")
_CfprApIdentMetaSystemNextReqId_Type = Gauge32
_CfprApIdentMetaSystemNextReqId_Object = MibTableColumn
cfprApIdentMetaSystemNextReqId = _CfprApIdentMetaSystemNextReqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 15),
    _CfprApIdentMetaSystemNextReqId_Type()
)
cfprApIdentMetaSystemNextReqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemNextReqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemNextReqId.setDescription("Cisco Firepower ident:MetaSystem:nextReqId managed object property")
_CfprApIdentMetaSystemSysid_Type = Gauge32
_CfprApIdentMetaSystemSysid_Object = MibTableColumn
cfprApIdentMetaSystemSysid = _CfprApIdentMetaSystemSysid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 16),
    _CfprApIdentMetaSystemSysid_Type()
)
cfprApIdentMetaSystemSysid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemSysid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemSysid.setDescription("Cisco Firepower ident:MetaSystem:sysid managed object property")
_CfprApIdentMetaSystemUcscGeneration_Type = Gauge32
_CfprApIdentMetaSystemUcscGeneration_Object = MibTableColumn
cfprApIdentMetaSystemUcscGeneration = _CfprApIdentMetaSystemUcscGeneration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 6, 1, 17),
    _CfprApIdentMetaSystemUcscGeneration_Type()
)
cfprApIdentMetaSystemUcscGeneration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemUcscGeneration.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemUcscGeneration.setDescription("Cisco Firepower ident:MetaSystem:ucscGeneration managed object property")
_CfprApIdentMetaSystemFsmTable_Object = MibTable
cfprApIdentMetaSystemFsmTable = _CfprApIdentMetaSystemFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7)
)
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTable.setDescription("Cisco Firepower ident:MetaSystemFsm managed object table")
_CfprApIdentMetaSystemFsmEntry_Object = MibTableRow
cfprApIdentMetaSystemFsmEntry = _CfprApIdentMetaSystemFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1)
)
cfprApIdentMetaSystemFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentMetaSystemFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmEntry.setDescription("Entry for the cfprApIdentMetaSystemFsmTable table.")
_CfprApIdentMetaSystemFsmInstanceId_Type = CfprApManagedObjectId
_CfprApIdentMetaSystemFsmInstanceId_Object = MibTableColumn
cfprApIdentMetaSystemFsmInstanceId = _CfprApIdentMetaSystemFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 1),
    _CfprApIdentMetaSystemFsmInstanceId_Type()
)
cfprApIdentMetaSystemFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentMetaSystemFsmDn_Type = CfprApManagedObjectDn
_CfprApIdentMetaSystemFsmDn_Object = MibTableColumn
cfprApIdentMetaSystemFsmDn = _CfprApIdentMetaSystemFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 2),
    _CfprApIdentMetaSystemFsmDn_Type()
)
cfprApIdentMetaSystemFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmDn.setDescription("Cisco Firepower ident:MetaSystemFsm:dn managed object property")
_CfprApIdentMetaSystemFsmRn_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmRn_Object = MibTableColumn
cfprApIdentMetaSystemFsmRn = _CfprApIdentMetaSystemFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 3),
    _CfprApIdentMetaSystemFsmRn_Type()
)
cfprApIdentMetaSystemFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRn.setDescription("Cisco Firepower ident:MetaSystemFsm:rn managed object property")
_CfprApIdentMetaSystemFsmCompletionTime_Type = DateAndTime
_CfprApIdentMetaSystemFsmCompletionTime_Object = MibTableColumn
cfprApIdentMetaSystemFsmCompletionTime = _CfprApIdentMetaSystemFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 4),
    _CfprApIdentMetaSystemFsmCompletionTime_Type()
)
cfprApIdentMetaSystemFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmCompletionTime.setDescription("Cisco Firepower ident:MetaSystemFsm:completionTime managed object property")
_CfprApIdentMetaSystemFsmCurrentFsm_Type = CfprApIdentMetaSystemFsmCurrentFsm
_CfprApIdentMetaSystemFsmCurrentFsm_Object = MibTableColumn
cfprApIdentMetaSystemFsmCurrentFsm = _CfprApIdentMetaSystemFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 5),
    _CfprApIdentMetaSystemFsmCurrentFsm_Type()
)
cfprApIdentMetaSystemFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmCurrentFsm.setDescription("Cisco Firepower ident:MetaSystemFsm:currentFsm managed object property")
_CfprApIdentMetaSystemFsmDescrData_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmDescrData_Object = MibTableColumn
cfprApIdentMetaSystemFsmDescrData = _CfprApIdentMetaSystemFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 6),
    _CfprApIdentMetaSystemFsmDescrData_Type()
)
cfprApIdentMetaSystemFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmDescrData.setDescription("Cisco Firepower ident:MetaSystemFsm:descr managed object property")
_CfprApIdentMetaSystemFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApIdentMetaSystemFsmFsmStatus_Object = MibTableColumn
cfprApIdentMetaSystemFsmFsmStatus = _CfprApIdentMetaSystemFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 7),
    _CfprApIdentMetaSystemFsmFsmStatus_Type()
)
cfprApIdentMetaSystemFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmFsmStatus.setDescription("Cisco Firepower ident:MetaSystemFsm:fsmStatus managed object property")
_CfprApIdentMetaSystemFsmProgress_Type = Gauge32
_CfprApIdentMetaSystemFsmProgress_Object = MibTableColumn
cfprApIdentMetaSystemFsmProgress = _CfprApIdentMetaSystemFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 8),
    _CfprApIdentMetaSystemFsmProgress_Type()
)
cfprApIdentMetaSystemFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmProgress.setDescription("Cisco Firepower ident:MetaSystemFsm:progress managed object property")
_CfprApIdentMetaSystemFsmRmtErrCode_Type = Gauge32
_CfprApIdentMetaSystemFsmRmtErrCode_Object = MibTableColumn
cfprApIdentMetaSystemFsmRmtErrCode = _CfprApIdentMetaSystemFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 9),
    _CfprApIdentMetaSystemFsmRmtErrCode_Type()
)
cfprApIdentMetaSystemFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtErrCode.setDescription("Cisco Firepower ident:MetaSystemFsm:rmtErrCode managed object property")
_CfprApIdentMetaSystemFsmRmtErrDescr_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmRmtErrDescr_Object = MibTableColumn
cfprApIdentMetaSystemFsmRmtErrDescr = _CfprApIdentMetaSystemFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 10),
    _CfprApIdentMetaSystemFsmRmtErrDescr_Type()
)
cfprApIdentMetaSystemFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtErrDescr.setDescription("Cisco Firepower ident:MetaSystemFsm:rmtErrDescr managed object property")
_CfprApIdentMetaSystemFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApIdentMetaSystemFsmRmtRslt_Object = MibTableColumn
cfprApIdentMetaSystemFsmRmtRslt = _CfprApIdentMetaSystemFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 7, 1, 11),
    _CfprApIdentMetaSystemFsmRmtRslt_Type()
)
cfprApIdentMetaSystemFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmRmtRslt.setDescription("Cisco Firepower ident:MetaSystemFsm:rmtRslt managed object property")
_CfprApIdentMetaSystemFsmStageTable_Object = MibTable
cfprApIdentMetaSystemFsmStageTable = _CfprApIdentMetaSystemFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8)
)
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageTable.setDescription("Cisco Firepower ident:MetaSystemFsmStage managed object table")
_CfprApIdentMetaSystemFsmStageEntry_Object = MibTableRow
cfprApIdentMetaSystemFsmStageEntry = _CfprApIdentMetaSystemFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1)
)
cfprApIdentMetaSystemFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentMetaSystemFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageEntry.setDescription("Entry for the cfprApIdentMetaSystemFsmStageTable table.")
_CfprApIdentMetaSystemFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApIdentMetaSystemFsmStageInstanceId_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageInstanceId = _CfprApIdentMetaSystemFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1, 1),
    _CfprApIdentMetaSystemFsmStageInstanceId_Type()
)
cfprApIdentMetaSystemFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentMetaSystemFsmStageDn_Type = CfprApManagedObjectDn
_CfprApIdentMetaSystemFsmStageDn_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageDn = _CfprApIdentMetaSystemFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1, 2),
    _CfprApIdentMetaSystemFsmStageDn_Type()
)
cfprApIdentMetaSystemFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageDn.setDescription("Cisco Firepower ident:MetaSystemFsmStage:dn managed object property")
_CfprApIdentMetaSystemFsmStageRn_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmStageRn_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageRn = _CfprApIdentMetaSystemFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1, 3),
    _CfprApIdentMetaSystemFsmStageRn_Type()
)
cfprApIdentMetaSystemFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageRn.setDescription("Cisco Firepower ident:MetaSystemFsmStage:rn managed object property")
_CfprApIdentMetaSystemFsmStageDescrData_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmStageDescrData_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageDescrData = _CfprApIdentMetaSystemFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1, 4),
    _CfprApIdentMetaSystemFsmStageDescrData_Type()
)
cfprApIdentMetaSystemFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageDescrData.setDescription("Cisco Firepower ident:MetaSystemFsmStage:descr managed object property")
_CfprApIdentMetaSystemFsmStageLastUpdateTime_Type = DateAndTime
_CfprApIdentMetaSystemFsmStageLastUpdateTime_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageLastUpdateTime = _CfprApIdentMetaSystemFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1, 5),
    _CfprApIdentMetaSystemFsmStageLastUpdateTime_Type()
)
cfprApIdentMetaSystemFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageLastUpdateTime.setDescription("Cisco Firepower ident:MetaSystemFsmStage:lastUpdateTime managed object property")
_CfprApIdentMetaSystemFsmStageName_Type = CfprApIdentMetaSystemFsmStageName
_CfprApIdentMetaSystemFsmStageName_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageName = _CfprApIdentMetaSystemFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1, 6),
    _CfprApIdentMetaSystemFsmStageName_Type()
)
cfprApIdentMetaSystemFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageName.setDescription("Cisco Firepower ident:MetaSystemFsmStage:name managed object property")
_CfprApIdentMetaSystemFsmStageOrder_Type = Gauge32
_CfprApIdentMetaSystemFsmStageOrder_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageOrder = _CfprApIdentMetaSystemFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1, 7),
    _CfprApIdentMetaSystemFsmStageOrder_Type()
)
cfprApIdentMetaSystemFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageOrder.setDescription("Cisco Firepower ident:MetaSystemFsmStage:order managed object property")
_CfprApIdentMetaSystemFsmStageRetry_Type = Gauge32
_CfprApIdentMetaSystemFsmStageRetry_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageRetry = _CfprApIdentMetaSystemFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1, 8),
    _CfprApIdentMetaSystemFsmStageRetry_Type()
)
cfprApIdentMetaSystemFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageRetry.setDescription("Cisco Firepower ident:MetaSystemFsmStage:retry managed object property")
_CfprApIdentMetaSystemFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApIdentMetaSystemFsmStageStageStatus_Object = MibTableColumn
cfprApIdentMetaSystemFsmStageStageStatus = _CfprApIdentMetaSystemFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 8, 1, 9),
    _CfprApIdentMetaSystemFsmStageStageStatus_Type()
)
cfprApIdentMetaSystemFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmStageStageStatus.setDescription("Cisco Firepower ident:MetaSystemFsmStage:stageStatus managed object property")
_CfprApIdentMetaSystemFsmTaskTable_Object = MibTable
cfprApIdentMetaSystemFsmTaskTable = _CfprApIdentMetaSystemFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 9)
)
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskTable.setDescription("Cisco Firepower ident:MetaSystemFsmTask managed object table")
_CfprApIdentMetaSystemFsmTaskEntry_Object = MibTableRow
cfprApIdentMetaSystemFsmTaskEntry = _CfprApIdentMetaSystemFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 9, 1)
)
cfprApIdentMetaSystemFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentMetaSystemFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskEntry.setDescription("Entry for the cfprApIdentMetaSystemFsmTaskTable table.")
_CfprApIdentMetaSystemFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApIdentMetaSystemFsmTaskInstanceId_Object = MibTableColumn
cfprApIdentMetaSystemFsmTaskInstanceId = _CfprApIdentMetaSystemFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 9, 1, 1),
    _CfprApIdentMetaSystemFsmTaskInstanceId_Type()
)
cfprApIdentMetaSystemFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentMetaSystemFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApIdentMetaSystemFsmTaskDn_Object = MibTableColumn
cfprApIdentMetaSystemFsmTaskDn = _CfprApIdentMetaSystemFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 9, 1, 2),
    _CfprApIdentMetaSystemFsmTaskDn_Type()
)
cfprApIdentMetaSystemFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskDn.setDescription("Cisco Firepower ident:MetaSystemFsmTask:dn managed object property")
_CfprApIdentMetaSystemFsmTaskRn_Type = SnmpAdminString
_CfprApIdentMetaSystemFsmTaskRn_Object = MibTableColumn
cfprApIdentMetaSystemFsmTaskRn = _CfprApIdentMetaSystemFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 9, 1, 3),
    _CfprApIdentMetaSystemFsmTaskRn_Type()
)
cfprApIdentMetaSystemFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskRn.setDescription("Cisco Firepower ident:MetaSystemFsmTask:rn managed object property")
_CfprApIdentMetaSystemFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApIdentMetaSystemFsmTaskCompletion_Object = MibTableColumn
cfprApIdentMetaSystemFsmTaskCompletion = _CfprApIdentMetaSystemFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 9, 1, 4),
    _CfprApIdentMetaSystemFsmTaskCompletion_Type()
)
cfprApIdentMetaSystemFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskCompletion.setDescription("Cisco Firepower ident:MetaSystemFsmTask:completion managed object property")
_CfprApIdentMetaSystemFsmTaskFlags_Type = CfprApFsmFlags
_CfprApIdentMetaSystemFsmTaskFlags_Object = MibTableColumn
cfprApIdentMetaSystemFsmTaskFlags = _CfprApIdentMetaSystemFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 9, 1, 5),
    _CfprApIdentMetaSystemFsmTaskFlags_Type()
)
cfprApIdentMetaSystemFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskFlags.setDescription("Cisco Firepower ident:MetaSystemFsmTask:flags managed object property")
_CfprApIdentMetaSystemFsmTaskItem_Type = CfprApIdentMetaSystemFsmTaskItem
_CfprApIdentMetaSystemFsmTaskItem_Object = MibTableColumn
cfprApIdentMetaSystemFsmTaskItem = _CfprApIdentMetaSystemFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 9, 1, 6),
    _CfprApIdentMetaSystemFsmTaskItem_Type()
)
cfprApIdentMetaSystemFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskItem.setDescription("Cisco Firepower ident:MetaSystemFsmTask:item managed object property")
_CfprApIdentMetaSystemFsmTaskSeqId_Type = Gauge32
_CfprApIdentMetaSystemFsmTaskSeqId_Object = MibTableColumn
cfprApIdentMetaSystemFsmTaskSeqId = _CfprApIdentMetaSystemFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 9, 1, 7),
    _CfprApIdentMetaSystemFsmTaskSeqId_Type()
)
cfprApIdentMetaSystemFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaSystemFsmTaskSeqId.setDescription("Cisco Firepower ident:MetaSystemFsmTask:seqId managed object property")
_CfprApIdentMetaVerseTable_Object = MibTable
cfprApIdentMetaVerseTable = _CfprApIdentMetaVerseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 10)
)
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseTable.setDescription("Cisco Firepower ident:MetaVerse managed object table")
_CfprApIdentMetaVerseEntry_Object = MibTableRow
cfprApIdentMetaVerseEntry = _CfprApIdentMetaVerseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 10, 1)
)
cfprApIdentMetaVerseEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentMetaVerseInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseEntry.setDescription("Entry for the cfprApIdentMetaVerseTable table.")
_CfprApIdentMetaVerseInstanceId_Type = CfprApManagedObjectId
_CfprApIdentMetaVerseInstanceId_Object = MibTableColumn
cfprApIdentMetaVerseInstanceId = _CfprApIdentMetaVerseInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 10, 1, 1),
    _CfprApIdentMetaVerseInstanceId_Type()
)
cfprApIdentMetaVerseInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentMetaVerseDn_Type = CfprApManagedObjectDn
_CfprApIdentMetaVerseDn_Object = MibTableColumn
cfprApIdentMetaVerseDn = _CfprApIdentMetaVerseDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 10, 1, 2),
    _CfprApIdentMetaVerseDn_Type()
)
cfprApIdentMetaVerseDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseDn.setDescription("Cisco Firepower ident:MetaVerse:dn managed object property")
_CfprApIdentMetaVerseRn_Type = SnmpAdminString
_CfprApIdentMetaVerseRn_Object = MibTableColumn
cfprApIdentMetaVerseRn = _CfprApIdentMetaVerseRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 10, 1, 3),
    _CfprApIdentMetaVerseRn_Type()
)
cfprApIdentMetaVerseRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentMetaVerseRn.setDescription("Cisco Firepower ident:MetaVerse:rn managed object property")
_CfprApIdentRequestEpTable_Object = MibTable
cfprApIdentRequestEpTable = _CfprApIdentRequestEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 11)
)
if mibBuilder.loadTexts:
    cfprApIdentRequestEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpTable.setDescription("Cisco Firepower ident:RequestEp managed object table")
_CfprApIdentRequestEpEntry_Object = MibTableRow
cfprApIdentRequestEpEntry = _CfprApIdentRequestEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 11, 1)
)
cfprApIdentRequestEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentRequestEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentRequestEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpEntry.setDescription("Entry for the cfprApIdentRequestEpTable table.")
_CfprApIdentRequestEpInstanceId_Type = CfprApManagedObjectId
_CfprApIdentRequestEpInstanceId_Object = MibTableColumn
cfprApIdentRequestEpInstanceId = _CfprApIdentRequestEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 11, 1, 1),
    _CfprApIdentRequestEpInstanceId_Type()
)
cfprApIdentRequestEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentRequestEpDn_Type = CfprApManagedObjectDn
_CfprApIdentRequestEpDn_Object = MibTableColumn
cfprApIdentRequestEpDn = _CfprApIdentRequestEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 11, 1, 2),
    _CfprApIdentRequestEpDn_Type()
)
cfprApIdentRequestEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpDn.setDescription("Cisco Firepower ident:RequestEp:dn managed object property")
_CfprApIdentRequestEpRn_Type = SnmpAdminString
_CfprApIdentRequestEpRn_Object = MibTableColumn
cfprApIdentRequestEpRn = _CfprApIdentRequestEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 11, 1, 3),
    _CfprApIdentRequestEpRn_Type()
)
cfprApIdentRequestEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpRn.setDescription("Cisco Firepower ident:RequestEp:rn managed object property")
_CfprApIdentRequestEpReqDn_Type = SnmpAdminString
_CfprApIdentRequestEpReqDn_Object = MibTableColumn
cfprApIdentRequestEpReqDn = _CfprApIdentRequestEpReqDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 11, 1, 4),
    _CfprApIdentRequestEpReqDn_Type()
)
cfprApIdentRequestEpReqDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpReqDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpReqDn.setDescription("Cisco Firepower ident:RequestEp:reqDn managed object property")
_CfprApIdentRequestEpReqId_Type = Gauge32
_CfprApIdentRequestEpReqId_Object = MibTableColumn
cfprApIdentRequestEpReqId = _CfprApIdentRequestEpReqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 11, 1, 5),
    _CfprApIdentRequestEpReqId_Type()
)
cfprApIdentRequestEpReqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpReqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentRequestEpReqId.setDescription("Cisco Firepower ident:RequestEp:reqId managed object property")
_CfprApIdentSysInfoTable_Object = MibTable
cfprApIdentSysInfoTable = _CfprApIdentSysInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12)
)
if mibBuilder.loadTexts:
    cfprApIdentSysInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoTable.setDescription("Cisco Firepower ident:SysInfo managed object table")
_CfprApIdentSysInfoEntry_Object = MibTableRow
cfprApIdentSysInfoEntry = _CfprApIdentSysInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12, 1)
)
cfprApIdentSysInfoEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-IDENT-MIB", "cfprApIdentSysInfoInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApIdentSysInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoEntry.setDescription("Entry for the cfprApIdentSysInfoTable table.")
_CfprApIdentSysInfoInstanceId_Type = CfprApManagedObjectId
_CfprApIdentSysInfoInstanceId_Object = MibTableColumn
cfprApIdentSysInfoInstanceId = _CfprApIdentSysInfoInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12, 1, 1),
    _CfprApIdentSysInfoInstanceId_Type()
)
cfprApIdentSysInfoInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApIdentSysInfoDn_Type = CfprApManagedObjectDn
_CfprApIdentSysInfoDn_Object = MibTableColumn
cfprApIdentSysInfoDn = _CfprApIdentSysInfoDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12, 1, 2),
    _CfprApIdentSysInfoDn_Type()
)
cfprApIdentSysInfoDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoDn.setDescription("Cisco Firepower ident:SysInfo:dn managed object property")
_CfprApIdentSysInfoRn_Type = SnmpAdminString
_CfprApIdentSysInfoRn_Object = MibTableColumn
cfprApIdentSysInfoRn = _CfprApIdentSysInfoRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12, 1, 3),
    _CfprApIdentSysInfoRn_Type()
)
cfprApIdentSysInfoRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoRn.setDescription("Cisco Firepower ident:SysInfo:rn managed object property")
_CfprApIdentSysInfoGeneration_Type = Gauge32
_CfprApIdentSysInfoGeneration_Object = MibTableColumn
cfprApIdentSysInfoGeneration = _CfprApIdentSysInfoGeneration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12, 1, 4),
    _CfprApIdentSysInfoGeneration_Type()
)
cfprApIdentSysInfoGeneration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoGeneration.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoGeneration.setDescription("Cisco Firepower ident:SysInfo:generation managed object property")
_CfprApIdentSysInfoIsFirstSync_Type = TruthValue
_CfprApIdentSysInfoIsFirstSync_Object = MibTableColumn
cfprApIdentSysInfoIsFirstSync = _CfprApIdentSysInfoIsFirstSync_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12, 1, 5),
    _CfprApIdentSysInfoIsFirstSync_Type()
)
cfprApIdentSysInfoIsFirstSync.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoIsFirstSync.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoIsFirstSync.setDescription("Cisco Firepower ident:SysInfo:isFirstSync managed object property")
_CfprApIdentSysInfoIsSync_Type = TruthValue
_CfprApIdentSysInfoIsSync_Object = MibTableColumn
cfprApIdentSysInfoIsSync = _CfprApIdentSysInfoIsSync_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12, 1, 6),
    _CfprApIdentSysInfoIsSync_Type()
)
cfprApIdentSysInfoIsSync.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoIsSync.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoIsSync.setDescription("Cisco Firepower ident:SysInfo:isSync managed object property")
_CfprApIdentSysInfoIsSyncAllowed_Type = TruthValue
_CfprApIdentSysInfoIsSyncAllowed_Object = MibTableColumn
cfprApIdentSysInfoIsSyncAllowed = _CfprApIdentSysInfoIsSyncAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12, 1, 7),
    _CfprApIdentSysInfoIsSyncAllowed_Type()
)
cfprApIdentSysInfoIsSyncAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoIsSyncAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoIsSyncAllowed.setDescription("Cisco Firepower ident:SysInfo:isSyncAllowed managed object property")
_CfprApIdentSysInfoUcscGeneration_Type = Gauge32
_CfprApIdentSysInfoUcscGeneration_Object = MibTableColumn
cfprApIdentSysInfoUcscGeneration = _CfprApIdentSysInfoUcscGeneration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 36, 12, 1, 8),
    _CfprApIdentSysInfoUcscGeneration_Type()
)
cfprApIdentSysInfoUcscGeneration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoUcscGeneration.setStatus("current")
if mibBuilder.loadTexts:
    cfprApIdentSysInfoUcscGeneration.setDescription("Cisco Firepower ident:SysInfo:ucscGeneration managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-IDENT-MIB",
    **{"cfprApIdentObjects": cfprApIdentObjects,
       "cfprApIdentIdentCtxTable": cfprApIdentIdentCtxTable,
       "cfprApIdentIdentCtxEntry": cfprApIdentIdentCtxEntry,
       "cfprApIdentIdentCtxInstanceId": cfprApIdentIdentCtxInstanceId,
       "cfprApIdentIdentCtxDn": cfprApIdentIdentCtxDn,
       "cfprApIdentIdentCtxRn": cfprApIdentIdentCtxRn,
       "cfprApIdentIdentCtxAssigned": cfprApIdentIdentCtxAssigned,
       "cfprApIdentIdentCtxConsDn": cfprApIdentIdentCtxConsDn,
       "cfprApIdentIdentCtxConsType": cfprApIdentIdentCtxConsType,
       "cfprApIdentIdentCtxDefinedInIdm": cfprApIdentIdentCtxDefinedInIdm,
       "cfprApIdentIdentCtxGlobalAssignedCnt": cfprApIdentIdentCtxGlobalAssignedCnt,
       "cfprApIdentIdentCtxGlobalDefinedCnt": cfprApIdentIdentCtxGlobalDefinedCnt,
       "cfprApIdentIdentCtxIdentPoolName": cfprApIdentIdentCtxIdentPoolName,
       "cfprApIdentIdentCtxIdentType": cfprApIdentIdentCtxIdentType,
       "cfprApIdentIdentCtxIntent": cfprApIdentIdentCtxIntent,
       "cfprApIdentIdentCtxIsAssignedLocally": cfprApIdentIdentCtxIsAssignedLocally,
       "cfprApIdentIdentCtxPoolDn": cfprApIdentIdentCtxPoolDn,
       "cfprApIdentIdentCtxPoolOrgDn": cfprApIdentIdentCtxPoolOrgDn,
       "cfprApIdentIdentCtxPooledId": cfprApIdentIdentCtxPooledId,
       "cfprApIdentIdentCtxRetStatus": cfprApIdentIdentCtxRetStatus,
       "cfprApIdentIdentCtxSeqNum": cfprApIdentIdentCtxSeqNum,
       "cfprApIdentIdentCtxSupplId1": cfprApIdentIdentCtxSupplId1,
       "cfprApIdentIdentCtxSupplId2": cfprApIdentIdentCtxSupplId2,
       "cfprApIdentIdentCtxSupplId3": cfprApIdentIdentCtxSupplId3,
       "cfprApIdentIdentCtxSupplId4": cfprApIdentIdentCtxSupplId4,
       "cfprApIdentIdentRequestTable": cfprApIdentIdentRequestTable,
       "cfprApIdentIdentRequestEntry": cfprApIdentIdentRequestEntry,
       "cfprApIdentIdentRequestInstanceId": cfprApIdentIdentRequestInstanceId,
       "cfprApIdentIdentRequestDn": cfprApIdentIdentRequestDn,
       "cfprApIdentIdentRequestRn": cfprApIdentIdentRequestRn,
       "cfprApIdentIdentRequestEpDn": cfprApIdentIdentRequestEpDn,
       "cfprApIdentIdentRequestFsmDescr": cfprApIdentIdentRequestFsmDescr,
       "cfprApIdentIdentRequestFsmPrev": cfprApIdentIdentRequestFsmPrev,
       "cfprApIdentIdentRequestFsmProgr": cfprApIdentIdentRequestFsmProgr,
       "cfprApIdentIdentRequestFsmRmtInvErrCode": cfprApIdentIdentRequestFsmRmtInvErrCode,
       "cfprApIdentIdentRequestFsmRmtInvErrDescr": cfprApIdentIdentRequestFsmRmtInvErrDescr,
       "cfprApIdentIdentRequestFsmRmtInvRslt": cfprApIdentIdentRequestFsmRmtInvRslt,
       "cfprApIdentIdentRequestFsmStageDescr": cfprApIdentIdentRequestFsmStageDescr,
       "cfprApIdentIdentRequestFsmStamp": cfprApIdentIdentRequestFsmStamp,
       "cfprApIdentIdentRequestFsmStatus": cfprApIdentIdentRequestFsmStatus,
       "cfprApIdentIdentRequestFsmTry": cfprApIdentIdentRequestFsmTry,
       "cfprApIdentIdentRequestId": cfprApIdentIdentRequestId,
       "cfprApIdentIdentRequestRequestSize": cfprApIdentIdentRequestRequestSize,
       "cfprApIdentIdentRequestSeqNum": cfprApIdentIdentRequestSeqNum,
       "cfprApIdentIdentRequestFsmTable": cfprApIdentIdentRequestFsmTable,
       "cfprApIdentIdentRequestFsmEntry": cfprApIdentIdentRequestFsmEntry,
       "cfprApIdentIdentRequestFsmInstanceId": cfprApIdentIdentRequestFsmInstanceId,
       "cfprApIdentIdentRequestFsmDn": cfprApIdentIdentRequestFsmDn,
       "cfprApIdentIdentRequestFsmRn": cfprApIdentIdentRequestFsmRn,
       "cfprApIdentIdentRequestFsmCompletionTime": cfprApIdentIdentRequestFsmCompletionTime,
       "cfprApIdentIdentRequestFsmCurrentFsm": cfprApIdentIdentRequestFsmCurrentFsm,
       "cfprApIdentIdentRequestFsmDescrData": cfprApIdentIdentRequestFsmDescrData,
       "cfprApIdentIdentRequestFsmFsmStatus": cfprApIdentIdentRequestFsmFsmStatus,
       "cfprApIdentIdentRequestFsmProgress": cfprApIdentIdentRequestFsmProgress,
       "cfprApIdentIdentRequestFsmRmtErrCode": cfprApIdentIdentRequestFsmRmtErrCode,
       "cfprApIdentIdentRequestFsmRmtErrDescr": cfprApIdentIdentRequestFsmRmtErrDescr,
       "cfprApIdentIdentRequestFsmRmtRslt": cfprApIdentIdentRequestFsmRmtRslt,
       "cfprApIdentIdentRequestFsmStageTable": cfprApIdentIdentRequestFsmStageTable,
       "cfprApIdentIdentRequestFsmStageEntry": cfprApIdentIdentRequestFsmStageEntry,
       "cfprApIdentIdentRequestFsmStageInstanceId": cfprApIdentIdentRequestFsmStageInstanceId,
       "cfprApIdentIdentRequestFsmStageDn": cfprApIdentIdentRequestFsmStageDn,
       "cfprApIdentIdentRequestFsmStageRn": cfprApIdentIdentRequestFsmStageRn,
       "cfprApIdentIdentRequestFsmStageDescrData": cfprApIdentIdentRequestFsmStageDescrData,
       "cfprApIdentIdentRequestFsmStageLastUpdateTime": cfprApIdentIdentRequestFsmStageLastUpdateTime,
       "cfprApIdentIdentRequestFsmStageName": cfprApIdentIdentRequestFsmStageName,
       "cfprApIdentIdentRequestFsmStageOrder": cfprApIdentIdentRequestFsmStageOrder,
       "cfprApIdentIdentRequestFsmStageRetry": cfprApIdentIdentRequestFsmStageRetry,
       "cfprApIdentIdentRequestFsmStageStageStatus": cfprApIdentIdentRequestFsmStageStageStatus,
       "cfprApIdentIdentRequestFsmTaskTable": cfprApIdentIdentRequestFsmTaskTable,
       "cfprApIdentIdentRequestFsmTaskEntry": cfprApIdentIdentRequestFsmTaskEntry,
       "cfprApIdentIdentRequestFsmTaskInstanceId": cfprApIdentIdentRequestFsmTaskInstanceId,
       "cfprApIdentIdentRequestFsmTaskDn": cfprApIdentIdentRequestFsmTaskDn,
       "cfprApIdentIdentRequestFsmTaskRn": cfprApIdentIdentRequestFsmTaskRn,
       "cfprApIdentIdentRequestFsmTaskCompletion": cfprApIdentIdentRequestFsmTaskCompletion,
       "cfprApIdentIdentRequestFsmTaskFlags": cfprApIdentIdentRequestFsmTaskFlags,
       "cfprApIdentIdentRequestFsmTaskItem": cfprApIdentIdentRequestFsmTaskItem,
       "cfprApIdentIdentRequestFsmTaskSeqId": cfprApIdentIdentRequestFsmTaskSeqId,
       "cfprApIdentMetaSystemTable": cfprApIdentMetaSystemTable,
       "cfprApIdentMetaSystemEntry": cfprApIdentMetaSystemEntry,
       "cfprApIdentMetaSystemInstanceId": cfprApIdentMetaSystemInstanceId,
       "cfprApIdentMetaSystemDn": cfprApIdentMetaSystemDn,
       "cfprApIdentMetaSystemRn": cfprApIdentMetaSystemRn,
       "cfprApIdentMetaSystemFsmDescr": cfprApIdentMetaSystemFsmDescr,
       "cfprApIdentMetaSystemFsmPrev": cfprApIdentMetaSystemFsmPrev,
       "cfprApIdentMetaSystemFsmProgr": cfprApIdentMetaSystemFsmProgr,
       "cfprApIdentMetaSystemFsmRmtInvErrCode": cfprApIdentMetaSystemFsmRmtInvErrCode,
       "cfprApIdentMetaSystemFsmRmtInvErrDescr": cfprApIdentMetaSystemFsmRmtInvErrDescr,
       "cfprApIdentMetaSystemFsmRmtInvRslt": cfprApIdentMetaSystemFsmRmtInvRslt,
       "cfprApIdentMetaSystemFsmStageDescr": cfprApIdentMetaSystemFsmStageDescr,
       "cfprApIdentMetaSystemFsmStamp": cfprApIdentMetaSystemFsmStamp,
       "cfprApIdentMetaSystemFsmStatus": cfprApIdentMetaSystemFsmStatus,
       "cfprApIdentMetaSystemFsmTry": cfprApIdentMetaSystemFsmTry,
       "cfprApIdentMetaSystemGeneration": cfprApIdentMetaSystemGeneration,
       "cfprApIdentMetaSystemNextReqId": cfprApIdentMetaSystemNextReqId,
       "cfprApIdentMetaSystemSysid": cfprApIdentMetaSystemSysid,
       "cfprApIdentMetaSystemUcscGeneration": cfprApIdentMetaSystemUcscGeneration,
       "cfprApIdentMetaSystemFsmTable": cfprApIdentMetaSystemFsmTable,
       "cfprApIdentMetaSystemFsmEntry": cfprApIdentMetaSystemFsmEntry,
       "cfprApIdentMetaSystemFsmInstanceId": cfprApIdentMetaSystemFsmInstanceId,
       "cfprApIdentMetaSystemFsmDn": cfprApIdentMetaSystemFsmDn,
       "cfprApIdentMetaSystemFsmRn": cfprApIdentMetaSystemFsmRn,
       "cfprApIdentMetaSystemFsmCompletionTime": cfprApIdentMetaSystemFsmCompletionTime,
       "cfprApIdentMetaSystemFsmCurrentFsm": cfprApIdentMetaSystemFsmCurrentFsm,
       "cfprApIdentMetaSystemFsmDescrData": cfprApIdentMetaSystemFsmDescrData,
       "cfprApIdentMetaSystemFsmFsmStatus": cfprApIdentMetaSystemFsmFsmStatus,
       "cfprApIdentMetaSystemFsmProgress": cfprApIdentMetaSystemFsmProgress,
       "cfprApIdentMetaSystemFsmRmtErrCode": cfprApIdentMetaSystemFsmRmtErrCode,
       "cfprApIdentMetaSystemFsmRmtErrDescr": cfprApIdentMetaSystemFsmRmtErrDescr,
       "cfprApIdentMetaSystemFsmRmtRslt": cfprApIdentMetaSystemFsmRmtRslt,
       "cfprApIdentMetaSystemFsmStageTable": cfprApIdentMetaSystemFsmStageTable,
       "cfprApIdentMetaSystemFsmStageEntry": cfprApIdentMetaSystemFsmStageEntry,
       "cfprApIdentMetaSystemFsmStageInstanceId": cfprApIdentMetaSystemFsmStageInstanceId,
       "cfprApIdentMetaSystemFsmStageDn": cfprApIdentMetaSystemFsmStageDn,
       "cfprApIdentMetaSystemFsmStageRn": cfprApIdentMetaSystemFsmStageRn,
       "cfprApIdentMetaSystemFsmStageDescrData": cfprApIdentMetaSystemFsmStageDescrData,
       "cfprApIdentMetaSystemFsmStageLastUpdateTime": cfprApIdentMetaSystemFsmStageLastUpdateTime,
       "cfprApIdentMetaSystemFsmStageName": cfprApIdentMetaSystemFsmStageName,
       "cfprApIdentMetaSystemFsmStageOrder": cfprApIdentMetaSystemFsmStageOrder,
       "cfprApIdentMetaSystemFsmStageRetry": cfprApIdentMetaSystemFsmStageRetry,
       "cfprApIdentMetaSystemFsmStageStageStatus": cfprApIdentMetaSystemFsmStageStageStatus,
       "cfprApIdentMetaSystemFsmTaskTable": cfprApIdentMetaSystemFsmTaskTable,
       "cfprApIdentMetaSystemFsmTaskEntry": cfprApIdentMetaSystemFsmTaskEntry,
       "cfprApIdentMetaSystemFsmTaskInstanceId": cfprApIdentMetaSystemFsmTaskInstanceId,
       "cfprApIdentMetaSystemFsmTaskDn": cfprApIdentMetaSystemFsmTaskDn,
       "cfprApIdentMetaSystemFsmTaskRn": cfprApIdentMetaSystemFsmTaskRn,
       "cfprApIdentMetaSystemFsmTaskCompletion": cfprApIdentMetaSystemFsmTaskCompletion,
       "cfprApIdentMetaSystemFsmTaskFlags": cfprApIdentMetaSystemFsmTaskFlags,
       "cfprApIdentMetaSystemFsmTaskItem": cfprApIdentMetaSystemFsmTaskItem,
       "cfprApIdentMetaSystemFsmTaskSeqId": cfprApIdentMetaSystemFsmTaskSeqId,
       "cfprApIdentMetaVerseTable": cfprApIdentMetaVerseTable,
       "cfprApIdentMetaVerseEntry": cfprApIdentMetaVerseEntry,
       "cfprApIdentMetaVerseInstanceId": cfprApIdentMetaVerseInstanceId,
       "cfprApIdentMetaVerseDn": cfprApIdentMetaVerseDn,
       "cfprApIdentMetaVerseRn": cfprApIdentMetaVerseRn,
       "cfprApIdentRequestEpTable": cfprApIdentRequestEpTable,
       "cfprApIdentRequestEpEntry": cfprApIdentRequestEpEntry,
       "cfprApIdentRequestEpInstanceId": cfprApIdentRequestEpInstanceId,
       "cfprApIdentRequestEpDn": cfprApIdentRequestEpDn,
       "cfprApIdentRequestEpRn": cfprApIdentRequestEpRn,
       "cfprApIdentRequestEpReqDn": cfprApIdentRequestEpReqDn,
       "cfprApIdentRequestEpReqId": cfprApIdentRequestEpReqId,
       "cfprApIdentSysInfoTable": cfprApIdentSysInfoTable,
       "cfprApIdentSysInfoEntry": cfprApIdentSysInfoEntry,
       "cfprApIdentSysInfoInstanceId": cfprApIdentSysInfoInstanceId,
       "cfprApIdentSysInfoDn": cfprApIdentSysInfoDn,
       "cfprApIdentSysInfoRn": cfprApIdentSysInfoRn,
       "cfprApIdentSysInfoGeneration": cfprApIdentSysInfoGeneration,
       "cfprApIdentSysInfoIsFirstSync": cfprApIdentSysInfoIsFirstSync,
       "cfprApIdentSysInfoIsSync": cfprApIdentSysInfoIsSync,
       "cfprApIdentSysInfoIsSyncAllowed": cfprApIdentSysInfoIsSyncAllowed,
       "cfprApIdentSysInfoUcscGeneration": cfprApIdentSysInfoUcscGeneration}
)
