# SNMP MIB module (CISCO-FIREPOWER-AP-OBSERVE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-OBSERVE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:21:54 2026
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
 CfprApMoMoClassId,
 CfprApObserveObservedFsmCurrentFsm,
 CfprApObserveObservedFsmStageName,
 CfprApObserveObservedFsmTaskItem) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApConditionRemoteInvRslt",
    "CfprApFsmCompletion",
    "CfprApFsmFlags",
    "CfprApFsmFsmStageStatus",
    "CfprApMoMoClassId",
    "CfprApObserveObservedFsmCurrentFsm",
    "CfprApObserveObservedFsmStageName",
    "CfprApObserveObservedFsmTaskItem")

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

cfprApObserveObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57)
)
if mibBuilder.loadTexts:
    cfprApObserveObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApObserveObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApObserveObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApObserveObjects.setDescription("MIB representation of the Cisco Firepower OBSERVE management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApObserveFilterTable_Object = MibTable
cfprApObserveFilterTable = _CfprApObserveFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1)
)
if mibBuilder.loadTexts:
    cfprApObserveFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterTable.setDescription("Cisco Firepower observe:Filter managed object table")
_CfprApObserveFilterEntry_Object = MibTableRow
cfprApObserveFilterEntry = _CfprApObserveFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1)
)
cfprApObserveFilterEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-OBSERVE-MIB", "cfprApObserveFilterInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApObserveFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterEntry.setDescription("Entry for the cfprApObserveFilterTable table.")
_CfprApObserveFilterInstanceId_Type = CfprApManagedObjectId
_CfprApObserveFilterInstanceId_Object = MibTableColumn
cfprApObserveFilterInstanceId = _CfprApObserveFilterInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 1),
    _CfprApObserveFilterInstanceId_Type()
)
cfprApObserveFilterInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApObserveFilterInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApObserveFilterDn_Type = CfprApManagedObjectDn
_CfprApObserveFilterDn_Object = MibTableColumn
cfprApObserveFilterDn = _CfprApObserveFilterDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 2),
    _CfprApObserveFilterDn_Type()
)
cfprApObserveFilterDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterDn.setDescription("Cisco Firepower observe:Filter:dn managed object property")
_CfprApObserveFilterRn_Type = SnmpAdminString
_CfprApObserveFilterRn_Object = MibTableColumn
cfprApObserveFilterRn = _CfprApObserveFilterRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 3),
    _CfprApObserveFilterRn_Type()
)
cfprApObserveFilterRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterRn.setDescription("Cisco Firepower observe:Filter:rn managed object property")
_CfprApObserveFilterAndOperation_Type = TruthValue
_CfprApObserveFilterAndOperation_Object = MibTableColumn
cfprApObserveFilterAndOperation = _CfprApObserveFilterAndOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 4),
    _CfprApObserveFilterAndOperation_Type()
)
cfprApObserveFilterAndOperation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterAndOperation.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterAndOperation.setDescription("Cisco Firepower observe:Filter:andOperation managed object property")
_CfprApObserveFilterChildClassId_Type = CfprApMoMoClassId
_CfprApObserveFilterChildClassId_Object = MibTableColumn
cfprApObserveFilterChildClassId = _CfprApObserveFilterChildClassId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 5),
    _CfprApObserveFilterChildClassId_Type()
)
cfprApObserveFilterChildClassId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterChildClassId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterChildClassId.setDescription("Cisco Firepower observe:Filter:childClassId managed object property")
_CfprApObserveFilterFilterClassId_Type = CfprApMoMoClassId
_CfprApObserveFilterFilterClassId_Object = MibTableColumn
cfprApObserveFilterFilterClassId = _CfprApObserveFilterFilterClassId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 6),
    _CfprApObserveFilterFilterClassId_Type()
)
cfprApObserveFilterFilterClassId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterClassId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterClassId.setDescription("Cisco Firepower observe:Filter:filterClassId managed object property")
_CfprApObserveFilterFilterPropId1_Type = SnmpAdminString
_CfprApObserveFilterFilterPropId1_Object = MibTableColumn
cfprApObserveFilterFilterPropId1 = _CfprApObserveFilterFilterPropId1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 7),
    _CfprApObserveFilterFilterPropId1_Type()
)
cfprApObserveFilterFilterPropId1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropId1.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropId1.setDescription("Cisco Firepower observe:Filter:filterPropId1 managed object property")
_CfprApObserveFilterFilterPropId2_Type = SnmpAdminString
_CfprApObserveFilterFilterPropId2_Object = MibTableColumn
cfprApObserveFilterFilterPropId2 = _CfprApObserveFilterFilterPropId2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 8),
    _CfprApObserveFilterFilterPropId2_Type()
)
cfprApObserveFilterFilterPropId2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropId2.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropId2.setDescription("Cisco Firepower observe:Filter:filterPropId2 managed object property")
_CfprApObserveFilterFilterPropId3_Type = SnmpAdminString
_CfprApObserveFilterFilterPropId3_Object = MibTableColumn
cfprApObserveFilterFilterPropId3 = _CfprApObserveFilterFilterPropId3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 9),
    _CfprApObserveFilterFilterPropId3_Type()
)
cfprApObserveFilterFilterPropId3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropId3.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropId3.setDescription("Cisco Firepower observe:Filter:filterPropId3 managed object property")
_CfprApObserveFilterFilterPropValue1_Type = SnmpAdminString
_CfprApObserveFilterFilterPropValue1_Object = MibTableColumn
cfprApObserveFilterFilterPropValue1 = _CfprApObserveFilterFilterPropValue1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 10),
    _CfprApObserveFilterFilterPropValue1_Type()
)
cfprApObserveFilterFilterPropValue1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropValue1.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropValue1.setDescription("Cisco Firepower observe:Filter:filterPropValue1 managed object property")
_CfprApObserveFilterFilterPropValue2_Type = SnmpAdminString
_CfprApObserveFilterFilterPropValue2_Object = MibTableColumn
cfprApObserveFilterFilterPropValue2 = _CfprApObserveFilterFilterPropValue2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 11),
    _CfprApObserveFilterFilterPropValue2_Type()
)
cfprApObserveFilterFilterPropValue2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropValue2.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropValue2.setDescription("Cisco Firepower observe:Filter:filterPropValue2 managed object property")
_CfprApObserveFilterFilterPropValue3_Type = SnmpAdminString
_CfprApObserveFilterFilterPropValue3_Object = MibTableColumn
cfprApObserveFilterFilterPropValue3 = _CfprApObserveFilterFilterPropValue3_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 12),
    _CfprApObserveFilterFilterPropValue3_Type()
)
cfprApObserveFilterFilterPropValue3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropValue3.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterFilterPropValue3.setDescription("Cisco Firepower observe:Filter:filterPropValue3 managed object property")
_CfprApObserveFilterHierarchical_Type = TruthValue
_CfprApObserveFilterHierarchical_Object = MibTableColumn
cfprApObserveFilterHierarchical = _CfprApObserveFilterHierarchical_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 13),
    _CfprApObserveFilterHierarchical_Type()
)
cfprApObserveFilterHierarchical.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterHierarchical.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterHierarchical.setDescription("Cisco Firepower observe:Filter:hierarchical managed object property")
_CfprApObserveFilterReplicateIfNoChild_Type = TruthValue
_CfprApObserveFilterReplicateIfNoChild_Object = MibTableColumn
cfprApObserveFilterReplicateIfNoChild = _CfprApObserveFilterReplicateIfNoChild_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 1, 1, 14),
    _CfprApObserveFilterReplicateIfNoChild_Type()
)
cfprApObserveFilterReplicateIfNoChild.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveFilterReplicateIfNoChild.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveFilterReplicateIfNoChild.setDescription("Cisco Firepower observe:Filter:replicateIfNoChild managed object property")
_CfprApObserveObservedTable_Object = MibTable
cfprApObserveObservedTable = _CfprApObserveObservedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2)
)
if mibBuilder.loadTexts:
    cfprApObserveObservedTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedTable.setDescription("Cisco Firepower observe:Observed managed object table")
_CfprApObserveObservedEntry_Object = MibTableRow
cfprApObserveObservedEntry = _CfprApObserveObservedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1)
)
cfprApObserveObservedEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-OBSERVE-MIB", "cfprApObserveObservedInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApObserveObservedEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedEntry.setDescription("Entry for the cfprApObserveObservedTable table.")
_CfprApObserveObservedInstanceId_Type = CfprApManagedObjectId
_CfprApObserveObservedInstanceId_Object = MibTableColumn
cfprApObserveObservedInstanceId = _CfprApObserveObservedInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 1),
    _CfprApObserveObservedInstanceId_Type()
)
cfprApObserveObservedInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApObserveObservedInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApObserveObservedDn_Type = CfprApManagedObjectDn
_CfprApObserveObservedDn_Object = MibTableColumn
cfprApObserveObservedDn = _CfprApObserveObservedDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 2),
    _CfprApObserveObservedDn_Type()
)
cfprApObserveObservedDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedDn.setDescription("Cisco Firepower observe:Observed:dn managed object property")
_CfprApObserveObservedRn_Type = SnmpAdminString
_CfprApObserveObservedRn_Object = MibTableColumn
cfprApObserveObservedRn = _CfprApObserveObservedRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 3),
    _CfprApObserveObservedRn_Type()
)
cfprApObserveObservedRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedRn.setDescription("Cisco Firepower observe:Observed:rn managed object property")
_CfprApObserveObservedDataSrcAppType_Type = SnmpAdminString
_CfprApObserveObservedDataSrcAppType_Object = MibTableColumn
cfprApObserveObservedDataSrcAppType = _CfprApObserveObservedDataSrcAppType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 4),
    _CfprApObserveObservedDataSrcAppType_Type()
)
cfprApObserveObservedDataSrcAppType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedDataSrcAppType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedDataSrcAppType.setDescription("Cisco Firepower observe:Observed:dataSrcAppType managed object property")
_CfprApObserveObservedDataSrcSysId_Type = Gauge32
_CfprApObserveObservedDataSrcSysId_Object = MibTableColumn
cfprApObserveObservedDataSrcSysId = _CfprApObserveObservedDataSrcSysId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 5),
    _CfprApObserveObservedDataSrcSysId_Type()
)
cfprApObserveObservedDataSrcSysId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedDataSrcSysId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedDataSrcSysId.setDescription("Cisco Firepower observe:Observed:dataSrcSysId managed object property")
_CfprApObserveObservedFsmDescr_Type = SnmpAdminString
_CfprApObserveObservedFsmDescr_Object = MibTableColumn
cfprApObserveObservedFsmDescr = _CfprApObserveObservedFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 6),
    _CfprApObserveObservedFsmDescr_Type()
)
cfprApObserveObservedFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmDescr.setDescription("Cisco Firepower observe:Observed:fsmDescr managed object property")
_CfprApObserveObservedFsmPrev_Type = SnmpAdminString
_CfprApObserveObservedFsmPrev_Object = MibTableColumn
cfprApObserveObservedFsmPrev = _CfprApObserveObservedFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 7),
    _CfprApObserveObservedFsmPrev_Type()
)
cfprApObserveObservedFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmPrev.setDescription("Cisco Firepower observe:Observed:fsmPrev managed object property")
_CfprApObserveObservedFsmProgr_Type = Gauge32
_CfprApObserveObservedFsmProgr_Object = MibTableColumn
cfprApObserveObservedFsmProgr = _CfprApObserveObservedFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 8),
    _CfprApObserveObservedFsmProgr_Type()
)
cfprApObserveObservedFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmProgr.setDescription("Cisco Firepower observe:Observed:fsmProgr managed object property")
_CfprApObserveObservedFsmRmtInvErrCode_Type = Gauge32
_CfprApObserveObservedFsmRmtInvErrCode_Object = MibTableColumn
cfprApObserveObservedFsmRmtInvErrCode = _CfprApObserveObservedFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 9),
    _CfprApObserveObservedFsmRmtInvErrCode_Type()
)
cfprApObserveObservedFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtInvErrCode.setDescription("Cisco Firepower observe:Observed:fsmRmtInvErrCode managed object property")
_CfprApObserveObservedFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApObserveObservedFsmRmtInvErrDescr_Object = MibTableColumn
cfprApObserveObservedFsmRmtInvErrDescr = _CfprApObserveObservedFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 10),
    _CfprApObserveObservedFsmRmtInvErrDescr_Type()
)
cfprApObserveObservedFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtInvErrDescr.setDescription("Cisco Firepower observe:Observed:fsmRmtInvErrDescr managed object property")
_CfprApObserveObservedFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApObserveObservedFsmRmtInvRslt_Object = MibTableColumn
cfprApObserveObservedFsmRmtInvRslt = _CfprApObserveObservedFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 11),
    _CfprApObserveObservedFsmRmtInvRslt_Type()
)
cfprApObserveObservedFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtInvRslt.setDescription("Cisco Firepower observe:Observed:fsmRmtInvRslt managed object property")
_CfprApObserveObservedFsmStageDescr_Type = SnmpAdminString
_CfprApObserveObservedFsmStageDescr_Object = MibTableColumn
cfprApObserveObservedFsmStageDescr = _CfprApObserveObservedFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 12),
    _CfprApObserveObservedFsmStageDescr_Type()
)
cfprApObserveObservedFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageDescr.setDescription("Cisco Firepower observe:Observed:fsmStageDescr managed object property")
_CfprApObserveObservedFsmStamp_Type = DateAndTime
_CfprApObserveObservedFsmStamp_Object = MibTableColumn
cfprApObserveObservedFsmStamp = _CfprApObserveObservedFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 13),
    _CfprApObserveObservedFsmStamp_Type()
)
cfprApObserveObservedFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStamp.setDescription("Cisco Firepower observe:Observed:fsmStamp managed object property")
_CfprApObserveObservedFsmStatus_Type = SnmpAdminString
_CfprApObserveObservedFsmStatus_Object = MibTableColumn
cfprApObserveObservedFsmStatus = _CfprApObserveObservedFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 14),
    _CfprApObserveObservedFsmStatus_Type()
)
cfprApObserveObservedFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStatus.setDescription("Cisco Firepower observe:Observed:fsmStatus managed object property")
_CfprApObserveObservedFsmTry_Type = Gauge32
_CfprApObserveObservedFsmTry_Object = MibTableColumn
cfprApObserveObservedFsmTry = _CfprApObserveObservedFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 15),
    _CfprApObserveObservedFsmTry_Type()
)
cfprApObserveObservedFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTry.setDescription("Cisco Firepower observe:Observed:fsmTry managed object property")
_CfprApObserveObservedGenNum_Type = Gauge32
_CfprApObserveObservedGenNum_Object = MibTableColumn
cfprApObserveObservedGenNum = _CfprApObserveObservedGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 16),
    _CfprApObserveObservedGenNum_Type()
)
cfprApObserveObservedGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedGenNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedGenNum.setDescription("Cisco Firepower observe:Observed:genNum managed object property")
_CfprApObserveObservedHierarchical_Type = TruthValue
_CfprApObserveObservedHierarchical_Object = MibTableColumn
cfprApObserveObservedHierarchical = _CfprApObserveObservedHierarchical_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 17),
    _CfprApObserveObservedHierarchical_Type()
)
cfprApObserveObservedHierarchical.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedHierarchical.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedHierarchical.setDescription("Cisco Firepower observe:Observed:hierarchical managed object property")
_CfprApObserveObservedId_Type = Gauge32
_CfprApObserveObservedId_Object = MibTableColumn
cfprApObserveObservedId = _CfprApObserveObservedId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 18),
    _CfprApObserveObservedId_Type()
)
cfprApObserveObservedId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedId.setDescription("Cisco Firepower observe:Observed:id managed object property")
_CfprApObserveObservedIsDeleted_Type = TruthValue
_CfprApObserveObservedIsDeleted_Object = MibTableColumn
cfprApObserveObservedIsDeleted = _CfprApObserveObservedIsDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 19),
    _CfprApObserveObservedIsDeleted_Type()
)
cfprApObserveObservedIsDeleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedIsDeleted.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedIsDeleted.setDescription("Cisco Firepower observe:Observed:isDeleted managed object property")
_CfprApObserveObservedObservedDn_Type = SnmpAdminString
_CfprApObserveObservedObservedDn_Object = MibTableColumn
cfprApObserveObservedObservedDn = _CfprApObserveObservedObservedDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 2, 1, 20),
    _CfprApObserveObservedObservedDn_Type()
)
cfprApObserveObservedObservedDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedObservedDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedObservedDn.setDescription("Cisco Firepower observe:Observed:observedDn managed object property")
_CfprApObserveObservedContTable_Object = MibTable
cfprApObserveObservedContTable = _CfprApObserveObservedContTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 3)
)
if mibBuilder.loadTexts:
    cfprApObserveObservedContTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedContTable.setDescription("Cisco Firepower observe:ObservedCont managed object table")
_CfprApObserveObservedContEntry_Object = MibTableRow
cfprApObserveObservedContEntry = _CfprApObserveObservedContEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 3, 1)
)
cfprApObserveObservedContEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-OBSERVE-MIB", "cfprApObserveObservedContInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApObserveObservedContEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedContEntry.setDescription("Entry for the cfprApObserveObservedContTable table.")
_CfprApObserveObservedContInstanceId_Type = CfprApManagedObjectId
_CfprApObserveObservedContInstanceId_Object = MibTableColumn
cfprApObserveObservedContInstanceId = _CfprApObserveObservedContInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 3, 1, 1),
    _CfprApObserveObservedContInstanceId_Type()
)
cfprApObserveObservedContInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApObserveObservedContInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedContInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApObserveObservedContDn_Type = CfprApManagedObjectDn
_CfprApObserveObservedContDn_Object = MibTableColumn
cfprApObserveObservedContDn = _CfprApObserveObservedContDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 3, 1, 2),
    _CfprApObserveObservedContDn_Type()
)
cfprApObserveObservedContDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedContDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedContDn.setDescription("Cisco Firepower observe:ObservedCont:dn managed object property")
_CfprApObserveObservedContRn_Type = SnmpAdminString
_CfprApObserveObservedContRn_Object = MibTableColumn
cfprApObserveObservedContRn = _CfprApObserveObservedContRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 3, 1, 3),
    _CfprApObserveObservedContRn_Type()
)
cfprApObserveObservedContRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedContRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedContRn.setDescription("Cisco Firepower observe:ObservedCont:rn managed object property")
_CfprApObserveObservedContIdCount_Type = Gauge32
_CfprApObserveObservedContIdCount_Object = MibTableColumn
cfprApObserveObservedContIdCount = _CfprApObserveObservedContIdCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 3, 1, 4),
    _CfprApObserveObservedContIdCount_Type()
)
cfprApObserveObservedContIdCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedContIdCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedContIdCount.setDescription("Cisco Firepower observe:ObservedCont:idCount managed object property")
_CfprApObserveObservedFsmTable_Object = MibTable
cfprApObserveObservedFsmTable = _CfprApObserveObservedFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4)
)
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTable.setDescription("Cisco Firepower observe:ObservedFsm managed object table")
_CfprApObserveObservedFsmEntry_Object = MibTableRow
cfprApObserveObservedFsmEntry = _CfprApObserveObservedFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1)
)
cfprApObserveObservedFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-OBSERVE-MIB", "cfprApObserveObservedFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmEntry.setDescription("Entry for the cfprApObserveObservedFsmTable table.")
_CfprApObserveObservedFsmInstanceId_Type = CfprApManagedObjectId
_CfprApObserveObservedFsmInstanceId_Object = MibTableColumn
cfprApObserveObservedFsmInstanceId = _CfprApObserveObservedFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 1),
    _CfprApObserveObservedFsmInstanceId_Type()
)
cfprApObserveObservedFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApObserveObservedFsmDn_Type = CfprApManagedObjectDn
_CfprApObserveObservedFsmDn_Object = MibTableColumn
cfprApObserveObservedFsmDn = _CfprApObserveObservedFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 2),
    _CfprApObserveObservedFsmDn_Type()
)
cfprApObserveObservedFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmDn.setDescription("Cisco Firepower observe:ObservedFsm:dn managed object property")
_CfprApObserveObservedFsmRn_Type = SnmpAdminString
_CfprApObserveObservedFsmRn_Object = MibTableColumn
cfprApObserveObservedFsmRn = _CfprApObserveObservedFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 3),
    _CfprApObserveObservedFsmRn_Type()
)
cfprApObserveObservedFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRn.setDescription("Cisco Firepower observe:ObservedFsm:rn managed object property")
_CfprApObserveObservedFsmCompletionTime_Type = DateAndTime
_CfprApObserveObservedFsmCompletionTime_Object = MibTableColumn
cfprApObserveObservedFsmCompletionTime = _CfprApObserveObservedFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 4),
    _CfprApObserveObservedFsmCompletionTime_Type()
)
cfprApObserveObservedFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmCompletionTime.setDescription("Cisco Firepower observe:ObservedFsm:completionTime managed object property")
_CfprApObserveObservedFsmCurrentFsm_Type = CfprApObserveObservedFsmCurrentFsm
_CfprApObserveObservedFsmCurrentFsm_Object = MibTableColumn
cfprApObserveObservedFsmCurrentFsm = _CfprApObserveObservedFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 5),
    _CfprApObserveObservedFsmCurrentFsm_Type()
)
cfprApObserveObservedFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmCurrentFsm.setDescription("Cisco Firepower observe:ObservedFsm:currentFsm managed object property")
_CfprApObserveObservedFsmDescrData_Type = SnmpAdminString
_CfprApObserveObservedFsmDescrData_Object = MibTableColumn
cfprApObserveObservedFsmDescrData = _CfprApObserveObservedFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 6),
    _CfprApObserveObservedFsmDescrData_Type()
)
cfprApObserveObservedFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmDescrData.setDescription("Cisco Firepower observe:ObservedFsm:descr managed object property")
_CfprApObserveObservedFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApObserveObservedFsmFsmStatus_Object = MibTableColumn
cfprApObserveObservedFsmFsmStatus = _CfprApObserveObservedFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 7),
    _CfprApObserveObservedFsmFsmStatus_Type()
)
cfprApObserveObservedFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmFsmStatus.setDescription("Cisco Firepower observe:ObservedFsm:fsmStatus managed object property")
_CfprApObserveObservedFsmProgress_Type = Gauge32
_CfprApObserveObservedFsmProgress_Object = MibTableColumn
cfprApObserveObservedFsmProgress = _CfprApObserveObservedFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 8),
    _CfprApObserveObservedFsmProgress_Type()
)
cfprApObserveObservedFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmProgress.setDescription("Cisco Firepower observe:ObservedFsm:progress managed object property")
_CfprApObserveObservedFsmRmtErrCode_Type = Gauge32
_CfprApObserveObservedFsmRmtErrCode_Object = MibTableColumn
cfprApObserveObservedFsmRmtErrCode = _CfprApObserveObservedFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 9),
    _CfprApObserveObservedFsmRmtErrCode_Type()
)
cfprApObserveObservedFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtErrCode.setDescription("Cisco Firepower observe:ObservedFsm:rmtErrCode managed object property")
_CfprApObserveObservedFsmRmtErrDescr_Type = SnmpAdminString
_CfprApObserveObservedFsmRmtErrDescr_Object = MibTableColumn
cfprApObserveObservedFsmRmtErrDescr = _CfprApObserveObservedFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 10),
    _CfprApObserveObservedFsmRmtErrDescr_Type()
)
cfprApObserveObservedFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtErrDescr.setDescription("Cisco Firepower observe:ObservedFsm:rmtErrDescr managed object property")
_CfprApObserveObservedFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApObserveObservedFsmRmtRslt_Object = MibTableColumn
cfprApObserveObservedFsmRmtRslt = _CfprApObserveObservedFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 4, 1, 11),
    _CfprApObserveObservedFsmRmtRslt_Type()
)
cfprApObserveObservedFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmRmtRslt.setDescription("Cisco Firepower observe:ObservedFsm:rmtRslt managed object property")
_CfprApObserveObservedFsmStageTable_Object = MibTable
cfprApObserveObservedFsmStageTable = _CfprApObserveObservedFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5)
)
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageTable.setDescription("Cisco Firepower observe:ObservedFsmStage managed object table")
_CfprApObserveObservedFsmStageEntry_Object = MibTableRow
cfprApObserveObservedFsmStageEntry = _CfprApObserveObservedFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1)
)
cfprApObserveObservedFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-OBSERVE-MIB", "cfprApObserveObservedFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageEntry.setDescription("Entry for the cfprApObserveObservedFsmStageTable table.")
_CfprApObserveObservedFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApObserveObservedFsmStageInstanceId_Object = MibTableColumn
cfprApObserveObservedFsmStageInstanceId = _CfprApObserveObservedFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1, 1),
    _CfprApObserveObservedFsmStageInstanceId_Type()
)
cfprApObserveObservedFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApObserveObservedFsmStageDn_Type = CfprApManagedObjectDn
_CfprApObserveObservedFsmStageDn_Object = MibTableColumn
cfprApObserveObservedFsmStageDn = _CfprApObserveObservedFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1, 2),
    _CfprApObserveObservedFsmStageDn_Type()
)
cfprApObserveObservedFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageDn.setDescription("Cisco Firepower observe:ObservedFsmStage:dn managed object property")
_CfprApObserveObservedFsmStageRn_Type = SnmpAdminString
_CfprApObserveObservedFsmStageRn_Object = MibTableColumn
cfprApObserveObservedFsmStageRn = _CfprApObserveObservedFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1, 3),
    _CfprApObserveObservedFsmStageRn_Type()
)
cfprApObserveObservedFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageRn.setDescription("Cisco Firepower observe:ObservedFsmStage:rn managed object property")
_CfprApObserveObservedFsmStageDescrData_Type = SnmpAdminString
_CfprApObserveObservedFsmStageDescrData_Object = MibTableColumn
cfprApObserveObservedFsmStageDescrData = _CfprApObserveObservedFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1, 4),
    _CfprApObserveObservedFsmStageDescrData_Type()
)
cfprApObserveObservedFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageDescrData.setDescription("Cisco Firepower observe:ObservedFsmStage:descr managed object property")
_CfprApObserveObservedFsmStageLastUpdateTime_Type = DateAndTime
_CfprApObserveObservedFsmStageLastUpdateTime_Object = MibTableColumn
cfprApObserveObservedFsmStageLastUpdateTime = _CfprApObserveObservedFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1, 5),
    _CfprApObserveObservedFsmStageLastUpdateTime_Type()
)
cfprApObserveObservedFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageLastUpdateTime.setDescription("Cisco Firepower observe:ObservedFsmStage:lastUpdateTime managed object property")
_CfprApObserveObservedFsmStageName_Type = CfprApObserveObservedFsmStageName
_CfprApObserveObservedFsmStageName_Object = MibTableColumn
cfprApObserveObservedFsmStageName = _CfprApObserveObservedFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1, 6),
    _CfprApObserveObservedFsmStageName_Type()
)
cfprApObserveObservedFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageName.setDescription("Cisco Firepower observe:ObservedFsmStage:name managed object property")
_CfprApObserveObservedFsmStageOrder_Type = Gauge32
_CfprApObserveObservedFsmStageOrder_Object = MibTableColumn
cfprApObserveObservedFsmStageOrder = _CfprApObserveObservedFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1, 7),
    _CfprApObserveObservedFsmStageOrder_Type()
)
cfprApObserveObservedFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageOrder.setDescription("Cisco Firepower observe:ObservedFsmStage:order managed object property")
_CfprApObserveObservedFsmStageRetry_Type = Gauge32
_CfprApObserveObservedFsmStageRetry_Object = MibTableColumn
cfprApObserveObservedFsmStageRetry = _CfprApObserveObservedFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1, 8),
    _CfprApObserveObservedFsmStageRetry_Type()
)
cfprApObserveObservedFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageRetry.setDescription("Cisco Firepower observe:ObservedFsmStage:retry managed object property")
_CfprApObserveObservedFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApObserveObservedFsmStageStageStatus_Object = MibTableColumn
cfprApObserveObservedFsmStageStageStatus = _CfprApObserveObservedFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 5, 1, 9),
    _CfprApObserveObservedFsmStageStageStatus_Type()
)
cfprApObserveObservedFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmStageStageStatus.setDescription("Cisco Firepower observe:ObservedFsmStage:stageStatus managed object property")
_CfprApObserveObservedFsmTaskTable_Object = MibTable
cfprApObserveObservedFsmTaskTable = _CfprApObserveObservedFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 6)
)
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskTable.setDescription("Cisco Firepower observe:ObservedFsmTask managed object table")
_CfprApObserveObservedFsmTaskEntry_Object = MibTableRow
cfprApObserveObservedFsmTaskEntry = _CfprApObserveObservedFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 6, 1)
)
cfprApObserveObservedFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-OBSERVE-MIB", "cfprApObserveObservedFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskEntry.setDescription("Entry for the cfprApObserveObservedFsmTaskTable table.")
_CfprApObserveObservedFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApObserveObservedFsmTaskInstanceId_Object = MibTableColumn
cfprApObserveObservedFsmTaskInstanceId = _CfprApObserveObservedFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 6, 1, 1),
    _CfprApObserveObservedFsmTaskInstanceId_Type()
)
cfprApObserveObservedFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApObserveObservedFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApObserveObservedFsmTaskDn_Object = MibTableColumn
cfprApObserveObservedFsmTaskDn = _CfprApObserveObservedFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 6, 1, 2),
    _CfprApObserveObservedFsmTaskDn_Type()
)
cfprApObserveObservedFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskDn.setDescription("Cisco Firepower observe:ObservedFsmTask:dn managed object property")
_CfprApObserveObservedFsmTaskRn_Type = SnmpAdminString
_CfprApObserveObservedFsmTaskRn_Object = MibTableColumn
cfprApObserveObservedFsmTaskRn = _CfprApObserveObservedFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 6, 1, 3),
    _CfprApObserveObservedFsmTaskRn_Type()
)
cfprApObserveObservedFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskRn.setDescription("Cisco Firepower observe:ObservedFsmTask:rn managed object property")
_CfprApObserveObservedFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApObserveObservedFsmTaskCompletion_Object = MibTableColumn
cfprApObserveObservedFsmTaskCompletion = _CfprApObserveObservedFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 6, 1, 4),
    _CfprApObserveObservedFsmTaskCompletion_Type()
)
cfprApObserveObservedFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskCompletion.setDescription("Cisco Firepower observe:ObservedFsmTask:completion managed object property")
_CfprApObserveObservedFsmTaskFlags_Type = CfprApFsmFlags
_CfprApObserveObservedFsmTaskFlags_Object = MibTableColumn
cfprApObserveObservedFsmTaskFlags = _CfprApObserveObservedFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 6, 1, 5),
    _CfprApObserveObservedFsmTaskFlags_Type()
)
cfprApObserveObservedFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskFlags.setDescription("Cisco Firepower observe:ObservedFsmTask:flags managed object property")
_CfprApObserveObservedFsmTaskItem_Type = CfprApObserveObservedFsmTaskItem
_CfprApObserveObservedFsmTaskItem_Object = MibTableColumn
cfprApObserveObservedFsmTaskItem = _CfprApObserveObservedFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 6, 1, 6),
    _CfprApObserveObservedFsmTaskItem_Type()
)
cfprApObserveObservedFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskItem.setDescription("Cisco Firepower observe:ObservedFsmTask:item managed object property")
_CfprApObserveObservedFsmTaskSeqId_Type = Gauge32
_CfprApObserveObservedFsmTaskSeqId_Object = MibTableColumn
cfprApObserveObservedFsmTaskSeqId = _CfprApObserveObservedFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 57, 6, 1, 7),
    _CfprApObserveObservedFsmTaskSeqId_Type()
)
cfprApObserveObservedFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApObserveObservedFsmTaskSeqId.setDescription("Cisco Firepower observe:ObservedFsmTask:seqId managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-OBSERVE-MIB",
    **{"cfprApObserveObjects": cfprApObserveObjects,
       "cfprApObserveFilterTable": cfprApObserveFilterTable,
       "cfprApObserveFilterEntry": cfprApObserveFilterEntry,
       "cfprApObserveFilterInstanceId": cfprApObserveFilterInstanceId,
       "cfprApObserveFilterDn": cfprApObserveFilterDn,
       "cfprApObserveFilterRn": cfprApObserveFilterRn,
       "cfprApObserveFilterAndOperation": cfprApObserveFilterAndOperation,
       "cfprApObserveFilterChildClassId": cfprApObserveFilterChildClassId,
       "cfprApObserveFilterFilterClassId": cfprApObserveFilterFilterClassId,
       "cfprApObserveFilterFilterPropId1": cfprApObserveFilterFilterPropId1,
       "cfprApObserveFilterFilterPropId2": cfprApObserveFilterFilterPropId2,
       "cfprApObserveFilterFilterPropId3": cfprApObserveFilterFilterPropId3,
       "cfprApObserveFilterFilterPropValue1": cfprApObserveFilterFilterPropValue1,
       "cfprApObserveFilterFilterPropValue2": cfprApObserveFilterFilterPropValue2,
       "cfprApObserveFilterFilterPropValue3": cfprApObserveFilterFilterPropValue3,
       "cfprApObserveFilterHierarchical": cfprApObserveFilterHierarchical,
       "cfprApObserveFilterReplicateIfNoChild": cfprApObserveFilterReplicateIfNoChild,
       "cfprApObserveObservedTable": cfprApObserveObservedTable,
       "cfprApObserveObservedEntry": cfprApObserveObservedEntry,
       "cfprApObserveObservedInstanceId": cfprApObserveObservedInstanceId,
       "cfprApObserveObservedDn": cfprApObserveObservedDn,
       "cfprApObserveObservedRn": cfprApObserveObservedRn,
       "cfprApObserveObservedDataSrcAppType": cfprApObserveObservedDataSrcAppType,
       "cfprApObserveObservedDataSrcSysId": cfprApObserveObservedDataSrcSysId,
       "cfprApObserveObservedFsmDescr": cfprApObserveObservedFsmDescr,
       "cfprApObserveObservedFsmPrev": cfprApObserveObservedFsmPrev,
       "cfprApObserveObservedFsmProgr": cfprApObserveObservedFsmProgr,
       "cfprApObserveObservedFsmRmtInvErrCode": cfprApObserveObservedFsmRmtInvErrCode,
       "cfprApObserveObservedFsmRmtInvErrDescr": cfprApObserveObservedFsmRmtInvErrDescr,
       "cfprApObserveObservedFsmRmtInvRslt": cfprApObserveObservedFsmRmtInvRslt,
       "cfprApObserveObservedFsmStageDescr": cfprApObserveObservedFsmStageDescr,
       "cfprApObserveObservedFsmStamp": cfprApObserveObservedFsmStamp,
       "cfprApObserveObservedFsmStatus": cfprApObserveObservedFsmStatus,
       "cfprApObserveObservedFsmTry": cfprApObserveObservedFsmTry,
       "cfprApObserveObservedGenNum": cfprApObserveObservedGenNum,
       "cfprApObserveObservedHierarchical": cfprApObserveObservedHierarchical,
       "cfprApObserveObservedId": cfprApObserveObservedId,
       "cfprApObserveObservedIsDeleted": cfprApObserveObservedIsDeleted,
       "cfprApObserveObservedObservedDn": cfprApObserveObservedObservedDn,
       "cfprApObserveObservedContTable": cfprApObserveObservedContTable,
       "cfprApObserveObservedContEntry": cfprApObserveObservedContEntry,
       "cfprApObserveObservedContInstanceId": cfprApObserveObservedContInstanceId,
       "cfprApObserveObservedContDn": cfprApObserveObservedContDn,
       "cfprApObserveObservedContRn": cfprApObserveObservedContRn,
       "cfprApObserveObservedContIdCount": cfprApObserveObservedContIdCount,
       "cfprApObserveObservedFsmTable": cfprApObserveObservedFsmTable,
       "cfprApObserveObservedFsmEntry": cfprApObserveObservedFsmEntry,
       "cfprApObserveObservedFsmInstanceId": cfprApObserveObservedFsmInstanceId,
       "cfprApObserveObservedFsmDn": cfprApObserveObservedFsmDn,
       "cfprApObserveObservedFsmRn": cfprApObserveObservedFsmRn,
       "cfprApObserveObservedFsmCompletionTime": cfprApObserveObservedFsmCompletionTime,
       "cfprApObserveObservedFsmCurrentFsm": cfprApObserveObservedFsmCurrentFsm,
       "cfprApObserveObservedFsmDescrData": cfprApObserveObservedFsmDescrData,
       "cfprApObserveObservedFsmFsmStatus": cfprApObserveObservedFsmFsmStatus,
       "cfprApObserveObservedFsmProgress": cfprApObserveObservedFsmProgress,
       "cfprApObserveObservedFsmRmtErrCode": cfprApObserveObservedFsmRmtErrCode,
       "cfprApObserveObservedFsmRmtErrDescr": cfprApObserveObservedFsmRmtErrDescr,
       "cfprApObserveObservedFsmRmtRslt": cfprApObserveObservedFsmRmtRslt,
       "cfprApObserveObservedFsmStageTable": cfprApObserveObservedFsmStageTable,
       "cfprApObserveObservedFsmStageEntry": cfprApObserveObservedFsmStageEntry,
       "cfprApObserveObservedFsmStageInstanceId": cfprApObserveObservedFsmStageInstanceId,
       "cfprApObserveObservedFsmStageDn": cfprApObserveObservedFsmStageDn,
       "cfprApObserveObservedFsmStageRn": cfprApObserveObservedFsmStageRn,
       "cfprApObserveObservedFsmStageDescrData": cfprApObserveObservedFsmStageDescrData,
       "cfprApObserveObservedFsmStageLastUpdateTime": cfprApObserveObservedFsmStageLastUpdateTime,
       "cfprApObserveObservedFsmStageName": cfprApObserveObservedFsmStageName,
       "cfprApObserveObservedFsmStageOrder": cfprApObserveObservedFsmStageOrder,
       "cfprApObserveObservedFsmStageRetry": cfprApObserveObservedFsmStageRetry,
       "cfprApObserveObservedFsmStageStageStatus": cfprApObserveObservedFsmStageStageStatus,
       "cfprApObserveObservedFsmTaskTable": cfprApObserveObservedFsmTaskTable,
       "cfprApObserveObservedFsmTaskEntry": cfprApObserveObservedFsmTaskEntry,
       "cfprApObserveObservedFsmTaskInstanceId": cfprApObserveObservedFsmTaskInstanceId,
       "cfprApObserveObservedFsmTaskDn": cfprApObserveObservedFsmTaskDn,
       "cfprApObserveObservedFsmTaskRn": cfprApObserveObservedFsmTaskRn,
       "cfprApObserveObservedFsmTaskCompletion": cfprApObserveObservedFsmTaskCompletion,
       "cfprApObserveObservedFsmTaskFlags": cfprApObserveObservedFsmTaskFlags,
       "cfprApObserveObservedFsmTaskItem": cfprApObserveObservedFsmTaskItem,
       "cfprApObserveObservedFsmTaskSeqId": cfprApObserveObservedFsmTaskSeqId}
)
