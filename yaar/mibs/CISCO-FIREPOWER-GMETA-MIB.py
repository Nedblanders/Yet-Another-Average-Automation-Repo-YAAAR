# SNMP MIB module (CISCO-FIREPOWER-GMETA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-GMETA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:25:18 2026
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

(CfprConditionRemoteInvRslt,
 CfprExtpolConnType,
 CfprFsmCompletion,
 CfprFsmFsmStageStatus,
 CfprGmetaCategory,
 CfprGmetaHolderFsmCurrentFsm,
 CfprGmetaHolderFsmStageName,
 CfprGmetaHolderFsmTaskFlags,
 CfprGmetaHolderFsmTaskItem,
 CfprGmetaInventoryStatus,
 CfprGmetaPollInterval,
 CfprMoMoClassId) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprConditionRemoteInvRslt",
    "CfprExtpolConnType",
    "CfprFsmCompletion",
    "CfprFsmFsmStageStatus",
    "CfprGmetaCategory",
    "CfprGmetaHolderFsmCurrentFsm",
    "CfprGmetaHolderFsmStageName",
    "CfprGmetaHolderFsmTaskFlags",
    "CfprGmetaHolderFsmTaskItem",
    "CfprGmetaInventoryStatus",
    "CfprGmetaPollInterval",
    "CfprMoMoClassId")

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

cfprGmetaObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33)
)
if mibBuilder.loadTexts:
    cfprGmetaObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprGmetaObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprGmetaObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprGmetaObjects.setDescription("MIB representation of the Cisco Firepower GMETA management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprGmetaClassTable_Object = MibTable
cfprGmetaClassTable = _CfprGmetaClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1)
)
if mibBuilder.loadTexts:
    cfprGmetaClassTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassTable.setDescription("Cisco Firepower gmeta:Class managed object table")
_CfprGmetaClassEntry_Object = MibTableRow
cfprGmetaClassEntry = _CfprGmetaClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1, 1)
)
cfprGmetaClassEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-GMETA-MIB", "cfprGmetaClassInstanceId"),
)
if mibBuilder.loadTexts:
    cfprGmetaClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassEntry.setDescription("Entry for the cfprGmetaClassTable table.")
_CfprGmetaClassInstanceId_Type = CfprManagedObjectId
_CfprGmetaClassInstanceId_Object = MibTableColumn
cfprGmetaClassInstanceId = _CfprGmetaClassInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1, 1, 1),
    _CfprGmetaClassInstanceId_Type()
)
cfprGmetaClassInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprGmetaClassInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassInstanceId.setDescription("Instance identifier of the managed object.")
_CfprGmetaClassDn_Type = CfprManagedObjectDn
_CfprGmetaClassDn_Object = MibTableColumn
cfprGmetaClassDn = _CfprGmetaClassDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1, 1, 2),
    _CfprGmetaClassDn_Type()
)
cfprGmetaClassDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaClassDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassDn.setDescription("Cisco Firepower gmeta:Class:dn managed object property")
_CfprGmetaClassRn_Type = SnmpAdminString
_CfprGmetaClassRn_Object = MibTableColumn
cfprGmetaClassRn = _CfprGmetaClassRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1, 1, 3),
    _CfprGmetaClassRn_Type()
)
cfprGmetaClassRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaClassRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassRn.setDescription("Cisco Firepower gmeta:Class:rn managed object property")
_CfprGmetaClassAdminPropMask_Type = Unsigned64
_CfprGmetaClassAdminPropMask_Object = MibTableColumn
cfprGmetaClassAdminPropMask = _CfprGmetaClassAdminPropMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1, 1, 4),
    _CfprGmetaClassAdminPropMask_Type()
)
cfprGmetaClassAdminPropMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaClassAdminPropMask.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassAdminPropMask.setDescription("Cisco Firepower gmeta:Class:adminPropMask managed object property")
_CfprGmetaClassEpClassId_Type = CfprMoMoClassId
_CfprGmetaClassEpClassId_Object = MibTableColumn
cfprGmetaClassEpClassId = _CfprGmetaClassEpClassId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1, 1, 5),
    _CfprGmetaClassEpClassId_Type()
)
cfprGmetaClassEpClassId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaClassEpClassId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassEpClassId.setDescription("Cisco Firepower gmeta:Class:epClassId managed object property")
_CfprGmetaClassId_Type = Gauge32
_CfprGmetaClassId_Object = MibTableColumn
cfprGmetaClassId = _CfprGmetaClassId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1, 1, 6),
    _CfprGmetaClassId_Type()
)
cfprGmetaClassId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaClassId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassId.setDescription("Cisco Firepower gmeta:Class:id managed object property")
_CfprGmetaClassName_Type = SnmpAdminString
_CfprGmetaClassName_Object = MibTableColumn
cfprGmetaClassName = _CfprGmetaClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1, 1, 7),
    _CfprGmetaClassName_Type()
)
cfprGmetaClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaClassName.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassName.setDescription("Cisco Firepower gmeta:Class:name managed object property")
_CfprGmetaClassOperPropMask_Type = Unsigned64
_CfprGmetaClassOperPropMask_Object = MibTableColumn
cfprGmetaClassOperPropMask = _CfprGmetaClassOperPropMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 1, 1, 8),
    _CfprGmetaClassOperPropMask_Type()
)
cfprGmetaClassOperPropMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaClassOperPropMask.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaClassOperPropMask.setDescription("Cisco Firepower gmeta:Class:operPropMask managed object property")
_CfprGmetaEpTable_Object = MibTable
cfprGmetaEpTable = _CfprGmetaEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 2)
)
if mibBuilder.loadTexts:
    cfprGmetaEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaEpTable.setDescription("Cisco Firepower gmeta:Ep managed object table")
_CfprGmetaEpEntry_Object = MibTableRow
cfprGmetaEpEntry = _CfprGmetaEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 2, 1)
)
cfprGmetaEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-GMETA-MIB", "cfprGmetaEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprGmetaEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaEpEntry.setDescription("Entry for the cfprGmetaEpTable table.")
_CfprGmetaEpInstanceId_Type = CfprManagedObjectId
_CfprGmetaEpInstanceId_Object = MibTableColumn
cfprGmetaEpInstanceId = _CfprGmetaEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 2, 1, 1),
    _CfprGmetaEpInstanceId_Type()
)
cfprGmetaEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprGmetaEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprGmetaEpDn_Type = CfprManagedObjectDn
_CfprGmetaEpDn_Object = MibTableColumn
cfprGmetaEpDn = _CfprGmetaEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 2, 1, 2),
    _CfprGmetaEpDn_Type()
)
cfprGmetaEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaEpDn.setDescription("Cisco Firepower gmeta:Ep:dn managed object property")
_CfprGmetaEpRn_Type = SnmpAdminString
_CfprGmetaEpRn_Object = MibTableColumn
cfprGmetaEpRn = _CfprGmetaEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 2, 1, 3),
    _CfprGmetaEpRn_Type()
)
cfprGmetaEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaEpRn.setDescription("Cisco Firepower gmeta:Ep:rn managed object property")
_CfprGmetaHolderTable_Object = MibTable
cfprGmetaHolderTable = _CfprGmetaHolderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3)
)
if mibBuilder.loadTexts:
    cfprGmetaHolderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderTable.setDescription("Cisco Firepower gmeta:Holder managed object table")
_CfprGmetaHolderEntry_Object = MibTableRow
cfprGmetaHolderEntry = _CfprGmetaHolderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1)
)
cfprGmetaHolderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-GMETA-MIB", "cfprGmetaHolderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprGmetaHolderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderEntry.setDescription("Entry for the cfprGmetaHolderTable table.")
_CfprGmetaHolderInstanceId_Type = CfprManagedObjectId
_CfprGmetaHolderInstanceId_Object = MibTableColumn
cfprGmetaHolderInstanceId = _CfprGmetaHolderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 1),
    _CfprGmetaHolderInstanceId_Type()
)
cfprGmetaHolderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprGmetaHolderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprGmetaHolderDn_Type = CfprManagedObjectDn
_CfprGmetaHolderDn_Object = MibTableColumn
cfprGmetaHolderDn = _CfprGmetaHolderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 2),
    _CfprGmetaHolderDn_Type()
)
cfprGmetaHolderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderDn.setDescription("Cisco Firepower gmeta:Holder:dn managed object property")
_CfprGmetaHolderRn_Type = SnmpAdminString
_CfprGmetaHolderRn_Object = MibTableColumn
cfprGmetaHolderRn = _CfprGmetaHolderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 3),
    _CfprGmetaHolderRn_Type()
)
cfprGmetaHolderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderRn.setDescription("Cisco Firepower gmeta:Holder:rn managed object property")
_CfprGmetaHolderCategory_Type = CfprGmetaCategory
_CfprGmetaHolderCategory_Object = MibTableColumn
cfprGmetaHolderCategory = _CfprGmetaHolderCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 4),
    _CfprGmetaHolderCategory_Type()
)
cfprGmetaHolderCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderCategory.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderCategory.setDescription("Cisco Firepower gmeta:Holder:category managed object property")
_CfprGmetaHolderFsmDescr_Type = SnmpAdminString
_CfprGmetaHolderFsmDescr_Object = MibTableColumn
cfprGmetaHolderFsmDescr = _CfprGmetaHolderFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 5),
    _CfprGmetaHolderFsmDescr_Type()
)
cfprGmetaHolderFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmDescr.setDescription("Cisco Firepower gmeta:Holder:fsmDescr managed object property")
_CfprGmetaHolderFsmFlags_Type = SnmpAdminString
_CfprGmetaHolderFsmFlags_Object = MibTableColumn
cfprGmetaHolderFsmFlags = _CfprGmetaHolderFsmFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 6),
    _CfprGmetaHolderFsmFlags_Type()
)
cfprGmetaHolderFsmFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmFlags.setDescription("Cisco Firepower gmeta:Holder:fsmFlags managed object property")
_CfprGmetaHolderFsmPrev_Type = SnmpAdminString
_CfprGmetaHolderFsmPrev_Object = MibTableColumn
cfprGmetaHolderFsmPrev = _CfprGmetaHolderFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 7),
    _CfprGmetaHolderFsmPrev_Type()
)
cfprGmetaHolderFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmPrev.setDescription("Cisco Firepower gmeta:Holder:fsmPrev managed object property")
_CfprGmetaHolderFsmProgr_Type = Gauge32
_CfprGmetaHolderFsmProgr_Object = MibTableColumn
cfprGmetaHolderFsmProgr = _CfprGmetaHolderFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 8),
    _CfprGmetaHolderFsmProgr_Type()
)
cfprGmetaHolderFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmProgr.setDescription("Cisco Firepower gmeta:Holder:fsmProgr managed object property")
_CfprGmetaHolderFsmRmtInvErrCode_Type = Gauge32
_CfprGmetaHolderFsmRmtInvErrCode_Object = MibTableColumn
cfprGmetaHolderFsmRmtInvErrCode = _CfprGmetaHolderFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 9),
    _CfprGmetaHolderFsmRmtInvErrCode_Type()
)
cfprGmetaHolderFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtInvErrCode.setDescription("Cisco Firepower gmeta:Holder:fsmRmtInvErrCode managed object property")
_CfprGmetaHolderFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprGmetaHolderFsmRmtInvErrDescr_Object = MibTableColumn
cfprGmetaHolderFsmRmtInvErrDescr = _CfprGmetaHolderFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 10),
    _CfprGmetaHolderFsmRmtInvErrDescr_Type()
)
cfprGmetaHolderFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtInvErrDescr.setDescription("Cisco Firepower gmeta:Holder:fsmRmtInvErrDescr managed object property")
_CfprGmetaHolderFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprGmetaHolderFsmRmtInvRslt_Object = MibTableColumn
cfprGmetaHolderFsmRmtInvRslt = _CfprGmetaHolderFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 11),
    _CfprGmetaHolderFsmRmtInvRslt_Type()
)
cfprGmetaHolderFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtInvRslt.setDescription("Cisco Firepower gmeta:Holder:fsmRmtInvRslt managed object property")
_CfprGmetaHolderFsmStageDescr_Type = SnmpAdminString
_CfprGmetaHolderFsmStageDescr_Object = MibTableColumn
cfprGmetaHolderFsmStageDescr = _CfprGmetaHolderFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 12),
    _CfprGmetaHolderFsmStageDescr_Type()
)
cfprGmetaHolderFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageDescr.setDescription("Cisco Firepower gmeta:Holder:fsmStageDescr managed object property")
_CfprGmetaHolderFsmStamp_Type = DateAndTime
_CfprGmetaHolderFsmStamp_Object = MibTableColumn
cfprGmetaHolderFsmStamp = _CfprGmetaHolderFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 13),
    _CfprGmetaHolderFsmStamp_Type()
)
cfprGmetaHolderFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStamp.setDescription("Cisco Firepower gmeta:Holder:fsmStamp managed object property")
_CfprGmetaHolderFsmStatus_Type = SnmpAdminString
_CfprGmetaHolderFsmStatus_Object = MibTableColumn
cfprGmetaHolderFsmStatus = _CfprGmetaHolderFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 14),
    _CfprGmetaHolderFsmStatus_Type()
)
cfprGmetaHolderFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStatus.setDescription("Cisco Firepower gmeta:Holder:fsmStatus managed object property")
_CfprGmetaHolderFsmTry_Type = Gauge32
_CfprGmetaHolderFsmTry_Object = MibTableColumn
cfprGmetaHolderFsmTry = _CfprGmetaHolderFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 15),
    _CfprGmetaHolderFsmTry_Type()
)
cfprGmetaHolderFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTry.setDescription("Cisco Firepower gmeta:Holder:fsmTry managed object property")
_CfprGmetaHolderInventoryStatus_Type = CfprGmetaInventoryStatus
_CfprGmetaHolderInventoryStatus_Object = MibTableColumn
cfprGmetaHolderInventoryStatus = _CfprGmetaHolderInventoryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 16),
    _CfprGmetaHolderInventoryStatus_Type()
)
cfprGmetaHolderInventoryStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderInventoryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderInventoryStatus.setDescription("Cisco Firepower gmeta:Holder:inventoryStatus managed object property")
_CfprGmetaHolderPollInterval_Type = CfprGmetaPollInterval
_CfprGmetaHolderPollInterval_Object = MibTableColumn
cfprGmetaHolderPollInterval = _CfprGmetaHolderPollInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 17),
    _CfprGmetaHolderPollInterval_Type()
)
cfprGmetaHolderPollInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderPollInterval.setDescription("Cisco Firepower gmeta:Holder:pollInterval managed object property")
_CfprGmetaHolderProvider_Type = CfprExtpolConnType
_CfprGmetaHolderProvider_Object = MibTableColumn
cfprGmetaHolderProvider = _CfprGmetaHolderProvider_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 3, 1, 18),
    _CfprGmetaHolderProvider_Type()
)
cfprGmetaHolderProvider.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderProvider.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderProvider.setDescription("Cisco Firepower gmeta:Holder:provider managed object property")
_CfprGmetaHolderFsmTable_Object = MibTable
cfprGmetaHolderFsmTable = _CfprGmetaHolderFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4)
)
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTable.setDescription("Cisco Firepower gmeta:HolderFsm managed object table")
_CfprGmetaHolderFsmEntry_Object = MibTableRow
cfprGmetaHolderFsmEntry = _CfprGmetaHolderFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1)
)
cfprGmetaHolderFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-GMETA-MIB", "cfprGmetaHolderFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmEntry.setDescription("Entry for the cfprGmetaHolderFsmTable table.")
_CfprGmetaHolderFsmInstanceId_Type = CfprManagedObjectId
_CfprGmetaHolderFsmInstanceId_Object = MibTableColumn
cfprGmetaHolderFsmInstanceId = _CfprGmetaHolderFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 1),
    _CfprGmetaHolderFsmInstanceId_Type()
)
cfprGmetaHolderFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprGmetaHolderFsmDn_Type = CfprManagedObjectDn
_CfprGmetaHolderFsmDn_Object = MibTableColumn
cfprGmetaHolderFsmDn = _CfprGmetaHolderFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 2),
    _CfprGmetaHolderFsmDn_Type()
)
cfprGmetaHolderFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmDn.setDescription("Cisco Firepower gmeta:HolderFsm:dn managed object property")
_CfprGmetaHolderFsmRn_Type = SnmpAdminString
_CfprGmetaHolderFsmRn_Object = MibTableColumn
cfprGmetaHolderFsmRn = _CfprGmetaHolderFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 3),
    _CfprGmetaHolderFsmRn_Type()
)
cfprGmetaHolderFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRn.setDescription("Cisco Firepower gmeta:HolderFsm:rn managed object property")
_CfprGmetaHolderFsmCompletionTime_Type = DateAndTime
_CfprGmetaHolderFsmCompletionTime_Object = MibTableColumn
cfprGmetaHolderFsmCompletionTime = _CfprGmetaHolderFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 4),
    _CfprGmetaHolderFsmCompletionTime_Type()
)
cfprGmetaHolderFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmCompletionTime.setDescription("Cisco Firepower gmeta:HolderFsm:completionTime managed object property")
_CfprGmetaHolderFsmCurrentFsm_Type = CfprGmetaHolderFsmCurrentFsm
_CfprGmetaHolderFsmCurrentFsm_Object = MibTableColumn
cfprGmetaHolderFsmCurrentFsm = _CfprGmetaHolderFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 5),
    _CfprGmetaHolderFsmCurrentFsm_Type()
)
cfprGmetaHolderFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmCurrentFsm.setDescription("Cisco Firepower gmeta:HolderFsm:currentFsm managed object property")
_CfprGmetaHolderFsmDescrData_Type = SnmpAdminString
_CfprGmetaHolderFsmDescrData_Object = MibTableColumn
cfprGmetaHolderFsmDescrData = _CfprGmetaHolderFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 6),
    _CfprGmetaHolderFsmDescrData_Type()
)
cfprGmetaHolderFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmDescrData.setDescription("Cisco Firepower gmeta:HolderFsm:descr managed object property")
_CfprGmetaHolderFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprGmetaHolderFsmFsmStatus_Object = MibTableColumn
cfprGmetaHolderFsmFsmStatus = _CfprGmetaHolderFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 7),
    _CfprGmetaHolderFsmFsmStatus_Type()
)
cfprGmetaHolderFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmFsmStatus.setDescription("Cisco Firepower gmeta:HolderFsm:fsmStatus managed object property")
_CfprGmetaHolderFsmProgress_Type = Gauge32
_CfprGmetaHolderFsmProgress_Object = MibTableColumn
cfprGmetaHolderFsmProgress = _CfprGmetaHolderFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 8),
    _CfprGmetaHolderFsmProgress_Type()
)
cfprGmetaHolderFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmProgress.setDescription("Cisco Firepower gmeta:HolderFsm:progress managed object property")
_CfprGmetaHolderFsmRmtErrCode_Type = Gauge32
_CfprGmetaHolderFsmRmtErrCode_Object = MibTableColumn
cfprGmetaHolderFsmRmtErrCode = _CfprGmetaHolderFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 9),
    _CfprGmetaHolderFsmRmtErrCode_Type()
)
cfprGmetaHolderFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtErrCode.setDescription("Cisco Firepower gmeta:HolderFsm:rmtErrCode managed object property")
_CfprGmetaHolderFsmRmtErrDescr_Type = SnmpAdminString
_CfprGmetaHolderFsmRmtErrDescr_Object = MibTableColumn
cfprGmetaHolderFsmRmtErrDescr = _CfprGmetaHolderFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 10),
    _CfprGmetaHolderFsmRmtErrDescr_Type()
)
cfprGmetaHolderFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtErrDescr.setDescription("Cisco Firepower gmeta:HolderFsm:rmtErrDescr managed object property")
_CfprGmetaHolderFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprGmetaHolderFsmRmtRslt_Object = MibTableColumn
cfprGmetaHolderFsmRmtRslt = _CfprGmetaHolderFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 4, 1, 11),
    _CfprGmetaHolderFsmRmtRslt_Type()
)
cfprGmetaHolderFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmRmtRslt.setDescription("Cisco Firepower gmeta:HolderFsm:rmtRslt managed object property")
_CfprGmetaHolderFsmStageTable_Object = MibTable
cfprGmetaHolderFsmStageTable = _CfprGmetaHolderFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5)
)
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageTable.setDescription("Cisco Firepower gmeta:HolderFsmStage managed object table")
_CfprGmetaHolderFsmStageEntry_Object = MibTableRow
cfprGmetaHolderFsmStageEntry = _CfprGmetaHolderFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1)
)
cfprGmetaHolderFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-GMETA-MIB", "cfprGmetaHolderFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageEntry.setDescription("Entry for the cfprGmetaHolderFsmStageTable table.")
_CfprGmetaHolderFsmStageInstanceId_Type = CfprManagedObjectId
_CfprGmetaHolderFsmStageInstanceId_Object = MibTableColumn
cfprGmetaHolderFsmStageInstanceId = _CfprGmetaHolderFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1, 1),
    _CfprGmetaHolderFsmStageInstanceId_Type()
)
cfprGmetaHolderFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprGmetaHolderFsmStageDn_Type = CfprManagedObjectDn
_CfprGmetaHolderFsmStageDn_Object = MibTableColumn
cfprGmetaHolderFsmStageDn = _CfprGmetaHolderFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1, 2),
    _CfprGmetaHolderFsmStageDn_Type()
)
cfprGmetaHolderFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageDn.setDescription("Cisco Firepower gmeta:HolderFsmStage:dn managed object property")
_CfprGmetaHolderFsmStageRn_Type = SnmpAdminString
_CfprGmetaHolderFsmStageRn_Object = MibTableColumn
cfprGmetaHolderFsmStageRn = _CfprGmetaHolderFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1, 3),
    _CfprGmetaHolderFsmStageRn_Type()
)
cfprGmetaHolderFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageRn.setDescription("Cisco Firepower gmeta:HolderFsmStage:rn managed object property")
_CfprGmetaHolderFsmStageDescrData_Type = SnmpAdminString
_CfprGmetaHolderFsmStageDescrData_Object = MibTableColumn
cfprGmetaHolderFsmStageDescrData = _CfprGmetaHolderFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1, 4),
    _CfprGmetaHolderFsmStageDescrData_Type()
)
cfprGmetaHolderFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageDescrData.setDescription("Cisco Firepower gmeta:HolderFsmStage:descr managed object property")
_CfprGmetaHolderFsmStageLastUpdateTime_Type = DateAndTime
_CfprGmetaHolderFsmStageLastUpdateTime_Object = MibTableColumn
cfprGmetaHolderFsmStageLastUpdateTime = _CfprGmetaHolderFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1, 5),
    _CfprGmetaHolderFsmStageLastUpdateTime_Type()
)
cfprGmetaHolderFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageLastUpdateTime.setDescription("Cisco Firepower gmeta:HolderFsmStage:lastUpdateTime managed object property")
_CfprGmetaHolderFsmStageName_Type = CfprGmetaHolderFsmStageName
_CfprGmetaHolderFsmStageName_Object = MibTableColumn
cfprGmetaHolderFsmStageName = _CfprGmetaHolderFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1, 6),
    _CfprGmetaHolderFsmStageName_Type()
)
cfprGmetaHolderFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageName.setDescription("Cisco Firepower gmeta:HolderFsmStage:name managed object property")
_CfprGmetaHolderFsmStageOrder_Type = Gauge32
_CfprGmetaHolderFsmStageOrder_Object = MibTableColumn
cfprGmetaHolderFsmStageOrder = _CfprGmetaHolderFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1, 7),
    _CfprGmetaHolderFsmStageOrder_Type()
)
cfprGmetaHolderFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageOrder.setDescription("Cisco Firepower gmeta:HolderFsmStage:order managed object property")
_CfprGmetaHolderFsmStageRetry_Type = Gauge32
_CfprGmetaHolderFsmStageRetry_Object = MibTableColumn
cfprGmetaHolderFsmStageRetry = _CfprGmetaHolderFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1, 8),
    _CfprGmetaHolderFsmStageRetry_Type()
)
cfprGmetaHolderFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageRetry.setDescription("Cisco Firepower gmeta:HolderFsmStage:retry managed object property")
_CfprGmetaHolderFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprGmetaHolderFsmStageStageStatus_Object = MibTableColumn
cfprGmetaHolderFsmStageStageStatus = _CfprGmetaHolderFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 5, 1, 9),
    _CfprGmetaHolderFsmStageStageStatus_Type()
)
cfprGmetaHolderFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmStageStageStatus.setDescription("Cisco Firepower gmeta:HolderFsmStage:stageStatus managed object property")
_CfprGmetaHolderFsmTaskTable_Object = MibTable
cfprGmetaHolderFsmTaskTable = _CfprGmetaHolderFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 6)
)
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskTable.setDescription("Cisco Firepower gmeta:HolderFsmTask managed object table")
_CfprGmetaHolderFsmTaskEntry_Object = MibTableRow
cfprGmetaHolderFsmTaskEntry = _CfprGmetaHolderFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 6, 1)
)
cfprGmetaHolderFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-GMETA-MIB", "cfprGmetaHolderFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskEntry.setDescription("Entry for the cfprGmetaHolderFsmTaskTable table.")
_CfprGmetaHolderFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprGmetaHolderFsmTaskInstanceId_Object = MibTableColumn
cfprGmetaHolderFsmTaskInstanceId = _CfprGmetaHolderFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 6, 1, 1),
    _CfprGmetaHolderFsmTaskInstanceId_Type()
)
cfprGmetaHolderFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprGmetaHolderFsmTaskDn_Type = CfprManagedObjectDn
_CfprGmetaHolderFsmTaskDn_Object = MibTableColumn
cfprGmetaHolderFsmTaskDn = _CfprGmetaHolderFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 6, 1, 2),
    _CfprGmetaHolderFsmTaskDn_Type()
)
cfprGmetaHolderFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskDn.setDescription("Cisco Firepower gmeta:HolderFsmTask:dn managed object property")
_CfprGmetaHolderFsmTaskRn_Type = SnmpAdminString
_CfprGmetaHolderFsmTaskRn_Object = MibTableColumn
cfprGmetaHolderFsmTaskRn = _CfprGmetaHolderFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 6, 1, 3),
    _CfprGmetaHolderFsmTaskRn_Type()
)
cfprGmetaHolderFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskRn.setDescription("Cisco Firepower gmeta:HolderFsmTask:rn managed object property")
_CfprGmetaHolderFsmTaskCompletion_Type = CfprFsmCompletion
_CfprGmetaHolderFsmTaskCompletion_Object = MibTableColumn
cfprGmetaHolderFsmTaskCompletion = _CfprGmetaHolderFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 6, 1, 4),
    _CfprGmetaHolderFsmTaskCompletion_Type()
)
cfprGmetaHolderFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskCompletion.setDescription("Cisco Firepower gmeta:HolderFsmTask:completion managed object property")
_CfprGmetaHolderFsmTaskFlags_Type = CfprGmetaHolderFsmTaskFlags
_CfprGmetaHolderFsmTaskFlags_Object = MibTableColumn
cfprGmetaHolderFsmTaskFlags = _CfprGmetaHolderFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 6, 1, 5),
    _CfprGmetaHolderFsmTaskFlags_Type()
)
cfprGmetaHolderFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskFlags.setDescription("Cisco Firepower gmeta:HolderFsmTask:flags managed object property")
_CfprGmetaHolderFsmTaskItem_Type = CfprGmetaHolderFsmTaskItem
_CfprGmetaHolderFsmTaskItem_Object = MibTableColumn
cfprGmetaHolderFsmTaskItem = _CfprGmetaHolderFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 6, 1, 6),
    _CfprGmetaHolderFsmTaskItem_Type()
)
cfprGmetaHolderFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskItem.setDescription("Cisco Firepower gmeta:HolderFsmTask:item managed object property")
_CfprGmetaHolderFsmTaskSeqId_Type = Gauge32
_CfprGmetaHolderFsmTaskSeqId_Object = MibTableColumn
cfprGmetaHolderFsmTaskSeqId = _CfprGmetaHolderFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 6, 1, 7),
    _CfprGmetaHolderFsmTaskSeqId_Type()
)
cfprGmetaHolderFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaHolderFsmTaskSeqId.setDescription("Cisco Firepower gmeta:HolderFsmTask:seqId managed object property")
_CfprGmetaPolicyMapElementTable_Object = MibTable
cfprGmetaPolicyMapElementTable = _CfprGmetaPolicyMapElementTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 7)
)
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementTable.setDescription("Cisco Firepower gmeta:PolicyMapElement managed object table")
_CfprGmetaPolicyMapElementEntry_Object = MibTableRow
cfprGmetaPolicyMapElementEntry = _CfprGmetaPolicyMapElementEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 7, 1)
)
cfprGmetaPolicyMapElementEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-GMETA-MIB", "cfprGmetaPolicyMapElementInstanceId"),
)
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementEntry.setDescription("Entry for the cfprGmetaPolicyMapElementTable table.")
_CfprGmetaPolicyMapElementInstanceId_Type = CfprManagedObjectId
_CfprGmetaPolicyMapElementInstanceId_Object = MibTableColumn
cfprGmetaPolicyMapElementInstanceId = _CfprGmetaPolicyMapElementInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 7, 1, 1),
    _CfprGmetaPolicyMapElementInstanceId_Type()
)
cfprGmetaPolicyMapElementInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementInstanceId.setDescription("Instance identifier of the managed object.")
_CfprGmetaPolicyMapElementDn_Type = CfprManagedObjectDn
_CfprGmetaPolicyMapElementDn_Object = MibTableColumn
cfprGmetaPolicyMapElementDn = _CfprGmetaPolicyMapElementDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 7, 1, 2),
    _CfprGmetaPolicyMapElementDn_Type()
)
cfprGmetaPolicyMapElementDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementDn.setDescription("Cisco Firepower gmeta:PolicyMapElement:dn managed object property")
_CfprGmetaPolicyMapElementRn_Type = SnmpAdminString
_CfprGmetaPolicyMapElementRn_Object = MibTableColumn
cfprGmetaPolicyMapElementRn = _CfprGmetaPolicyMapElementRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 7, 1, 3),
    _CfprGmetaPolicyMapElementRn_Type()
)
cfprGmetaPolicyMapElementRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementRn.setDescription("Cisco Firepower gmeta:PolicyMapElement:rn managed object property")
_CfprGmetaPolicyMapElementName_Type = SnmpAdminString
_CfprGmetaPolicyMapElementName_Object = MibTableColumn
cfprGmetaPolicyMapElementName = _CfprGmetaPolicyMapElementName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 7, 1, 4),
    _CfprGmetaPolicyMapElementName_Type()
)
cfprGmetaPolicyMapElementName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementName.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapElementName.setDescription("Cisco Firepower gmeta:PolicyMapElement:name managed object property")
_CfprGmetaPolicyMapHolderTable_Object = MibTable
cfprGmetaPolicyMapHolderTable = _CfprGmetaPolicyMapHolderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 8)
)
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderTable.setDescription("Cisco Firepower gmeta:PolicyMapHolder managed object table")
_CfprGmetaPolicyMapHolderEntry_Object = MibTableRow
cfprGmetaPolicyMapHolderEntry = _CfprGmetaPolicyMapHolderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 8, 1)
)
cfprGmetaPolicyMapHolderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-GMETA-MIB", "cfprGmetaPolicyMapHolderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderEntry.setDescription("Entry for the cfprGmetaPolicyMapHolderTable table.")
_CfprGmetaPolicyMapHolderInstanceId_Type = CfprManagedObjectId
_CfprGmetaPolicyMapHolderInstanceId_Object = MibTableColumn
cfprGmetaPolicyMapHolderInstanceId = _CfprGmetaPolicyMapHolderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 8, 1, 1),
    _CfprGmetaPolicyMapHolderInstanceId_Type()
)
cfprGmetaPolicyMapHolderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprGmetaPolicyMapHolderDn_Type = CfprManagedObjectDn
_CfprGmetaPolicyMapHolderDn_Object = MibTableColumn
cfprGmetaPolicyMapHolderDn = _CfprGmetaPolicyMapHolderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 8, 1, 2),
    _CfprGmetaPolicyMapHolderDn_Type()
)
cfprGmetaPolicyMapHolderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderDn.setDescription("Cisco Firepower gmeta:PolicyMapHolder:dn managed object property")
_CfprGmetaPolicyMapHolderRn_Type = SnmpAdminString
_CfprGmetaPolicyMapHolderRn_Object = MibTableColumn
cfprGmetaPolicyMapHolderRn = _CfprGmetaPolicyMapHolderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 8, 1, 3),
    _CfprGmetaPolicyMapHolderRn_Type()
)
cfprGmetaPolicyMapHolderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPolicyMapHolderRn.setDescription("Cisco Firepower gmeta:PolicyMapHolder:rn managed object property")
_CfprGmetaPropTable_Object = MibTable
cfprGmetaPropTable = _CfprGmetaPropTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 9)
)
if mibBuilder.loadTexts:
    cfprGmetaPropTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPropTable.setDescription("Cisco Firepower gmeta:Prop managed object table")
_CfprGmetaPropEntry_Object = MibTableRow
cfprGmetaPropEntry = _CfprGmetaPropEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 9, 1)
)
cfprGmetaPropEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-GMETA-MIB", "cfprGmetaPropInstanceId"),
)
if mibBuilder.loadTexts:
    cfprGmetaPropEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPropEntry.setDescription("Entry for the cfprGmetaPropTable table.")
_CfprGmetaPropInstanceId_Type = CfprManagedObjectId
_CfprGmetaPropInstanceId_Object = MibTableColumn
cfprGmetaPropInstanceId = _CfprGmetaPropInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 9, 1, 1),
    _CfprGmetaPropInstanceId_Type()
)
cfprGmetaPropInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprGmetaPropInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPropInstanceId.setDescription("Instance identifier of the managed object.")
_CfprGmetaPropDn_Type = CfprManagedObjectDn
_CfprGmetaPropDn_Object = MibTableColumn
cfprGmetaPropDn = _CfprGmetaPropDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 9, 1, 2),
    _CfprGmetaPropDn_Type()
)
cfprGmetaPropDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPropDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPropDn.setDescription("Cisco Firepower gmeta:Prop:dn managed object property")
_CfprGmetaPropRn_Type = SnmpAdminString
_CfprGmetaPropRn_Object = MibTableColumn
cfprGmetaPropRn = _CfprGmetaPropRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 9, 1, 3),
    _CfprGmetaPropRn_Type()
)
cfprGmetaPropRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPropRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPropRn.setDescription("Cisco Firepower gmeta:Prop:rn managed object property")
_CfprGmetaPropName_Type = SnmpAdminString
_CfprGmetaPropName_Object = MibTableColumn
cfprGmetaPropName = _CfprGmetaPropName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 9, 1, 4),
    _CfprGmetaPropName_Type()
)
cfprGmetaPropName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPropName.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPropName.setDescription("Cisco Firepower gmeta:Prop:name managed object property")
_CfprGmetaPropOrder_Type = Gauge32
_CfprGmetaPropOrder_Object = MibTableColumn
cfprGmetaPropOrder = _CfprGmetaPropOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 9, 1, 5),
    _CfprGmetaPropOrder_Type()
)
cfprGmetaPropOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPropOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPropOrder.setDescription("Cisco Firepower gmeta:Prop:order managed object property")
_CfprGmetaPropPropId_Type = SnmpAdminString
_CfprGmetaPropPropId_Object = MibTableColumn
cfprGmetaPropPropId = _CfprGmetaPropPropId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 33, 9, 1, 6),
    _CfprGmetaPropPropId_Type()
)
cfprGmetaPropPropId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprGmetaPropPropId.setStatus("current")
if mibBuilder.loadTexts:
    cfprGmetaPropPropId.setDescription("Cisco Firepower gmeta:Prop:propId managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-GMETA-MIB",
    **{"cfprGmetaObjects": cfprGmetaObjects,
       "cfprGmetaClassTable": cfprGmetaClassTable,
       "cfprGmetaClassEntry": cfprGmetaClassEntry,
       "cfprGmetaClassInstanceId": cfprGmetaClassInstanceId,
       "cfprGmetaClassDn": cfprGmetaClassDn,
       "cfprGmetaClassRn": cfprGmetaClassRn,
       "cfprGmetaClassAdminPropMask": cfprGmetaClassAdminPropMask,
       "cfprGmetaClassEpClassId": cfprGmetaClassEpClassId,
       "cfprGmetaClassId": cfprGmetaClassId,
       "cfprGmetaClassName": cfprGmetaClassName,
       "cfprGmetaClassOperPropMask": cfprGmetaClassOperPropMask,
       "cfprGmetaEpTable": cfprGmetaEpTable,
       "cfprGmetaEpEntry": cfprGmetaEpEntry,
       "cfprGmetaEpInstanceId": cfprGmetaEpInstanceId,
       "cfprGmetaEpDn": cfprGmetaEpDn,
       "cfprGmetaEpRn": cfprGmetaEpRn,
       "cfprGmetaHolderTable": cfprGmetaHolderTable,
       "cfprGmetaHolderEntry": cfprGmetaHolderEntry,
       "cfprGmetaHolderInstanceId": cfprGmetaHolderInstanceId,
       "cfprGmetaHolderDn": cfprGmetaHolderDn,
       "cfprGmetaHolderRn": cfprGmetaHolderRn,
       "cfprGmetaHolderCategory": cfprGmetaHolderCategory,
       "cfprGmetaHolderFsmDescr": cfprGmetaHolderFsmDescr,
       "cfprGmetaHolderFsmFlags": cfprGmetaHolderFsmFlags,
       "cfprGmetaHolderFsmPrev": cfprGmetaHolderFsmPrev,
       "cfprGmetaHolderFsmProgr": cfprGmetaHolderFsmProgr,
       "cfprGmetaHolderFsmRmtInvErrCode": cfprGmetaHolderFsmRmtInvErrCode,
       "cfprGmetaHolderFsmRmtInvErrDescr": cfprGmetaHolderFsmRmtInvErrDescr,
       "cfprGmetaHolderFsmRmtInvRslt": cfprGmetaHolderFsmRmtInvRslt,
       "cfprGmetaHolderFsmStageDescr": cfprGmetaHolderFsmStageDescr,
       "cfprGmetaHolderFsmStamp": cfprGmetaHolderFsmStamp,
       "cfprGmetaHolderFsmStatus": cfprGmetaHolderFsmStatus,
       "cfprGmetaHolderFsmTry": cfprGmetaHolderFsmTry,
       "cfprGmetaHolderInventoryStatus": cfprGmetaHolderInventoryStatus,
       "cfprGmetaHolderPollInterval": cfprGmetaHolderPollInterval,
       "cfprGmetaHolderProvider": cfprGmetaHolderProvider,
       "cfprGmetaHolderFsmTable": cfprGmetaHolderFsmTable,
       "cfprGmetaHolderFsmEntry": cfprGmetaHolderFsmEntry,
       "cfprGmetaHolderFsmInstanceId": cfprGmetaHolderFsmInstanceId,
       "cfprGmetaHolderFsmDn": cfprGmetaHolderFsmDn,
       "cfprGmetaHolderFsmRn": cfprGmetaHolderFsmRn,
       "cfprGmetaHolderFsmCompletionTime": cfprGmetaHolderFsmCompletionTime,
       "cfprGmetaHolderFsmCurrentFsm": cfprGmetaHolderFsmCurrentFsm,
       "cfprGmetaHolderFsmDescrData": cfprGmetaHolderFsmDescrData,
       "cfprGmetaHolderFsmFsmStatus": cfprGmetaHolderFsmFsmStatus,
       "cfprGmetaHolderFsmProgress": cfprGmetaHolderFsmProgress,
       "cfprGmetaHolderFsmRmtErrCode": cfprGmetaHolderFsmRmtErrCode,
       "cfprGmetaHolderFsmRmtErrDescr": cfprGmetaHolderFsmRmtErrDescr,
       "cfprGmetaHolderFsmRmtRslt": cfprGmetaHolderFsmRmtRslt,
       "cfprGmetaHolderFsmStageTable": cfprGmetaHolderFsmStageTable,
       "cfprGmetaHolderFsmStageEntry": cfprGmetaHolderFsmStageEntry,
       "cfprGmetaHolderFsmStageInstanceId": cfprGmetaHolderFsmStageInstanceId,
       "cfprGmetaHolderFsmStageDn": cfprGmetaHolderFsmStageDn,
       "cfprGmetaHolderFsmStageRn": cfprGmetaHolderFsmStageRn,
       "cfprGmetaHolderFsmStageDescrData": cfprGmetaHolderFsmStageDescrData,
       "cfprGmetaHolderFsmStageLastUpdateTime": cfprGmetaHolderFsmStageLastUpdateTime,
       "cfprGmetaHolderFsmStageName": cfprGmetaHolderFsmStageName,
       "cfprGmetaHolderFsmStageOrder": cfprGmetaHolderFsmStageOrder,
       "cfprGmetaHolderFsmStageRetry": cfprGmetaHolderFsmStageRetry,
       "cfprGmetaHolderFsmStageStageStatus": cfprGmetaHolderFsmStageStageStatus,
       "cfprGmetaHolderFsmTaskTable": cfprGmetaHolderFsmTaskTable,
       "cfprGmetaHolderFsmTaskEntry": cfprGmetaHolderFsmTaskEntry,
       "cfprGmetaHolderFsmTaskInstanceId": cfprGmetaHolderFsmTaskInstanceId,
       "cfprGmetaHolderFsmTaskDn": cfprGmetaHolderFsmTaskDn,
       "cfprGmetaHolderFsmTaskRn": cfprGmetaHolderFsmTaskRn,
       "cfprGmetaHolderFsmTaskCompletion": cfprGmetaHolderFsmTaskCompletion,
       "cfprGmetaHolderFsmTaskFlags": cfprGmetaHolderFsmTaskFlags,
       "cfprGmetaHolderFsmTaskItem": cfprGmetaHolderFsmTaskItem,
       "cfprGmetaHolderFsmTaskSeqId": cfprGmetaHolderFsmTaskSeqId,
       "cfprGmetaPolicyMapElementTable": cfprGmetaPolicyMapElementTable,
       "cfprGmetaPolicyMapElementEntry": cfprGmetaPolicyMapElementEntry,
       "cfprGmetaPolicyMapElementInstanceId": cfprGmetaPolicyMapElementInstanceId,
       "cfprGmetaPolicyMapElementDn": cfprGmetaPolicyMapElementDn,
       "cfprGmetaPolicyMapElementRn": cfprGmetaPolicyMapElementRn,
       "cfprGmetaPolicyMapElementName": cfprGmetaPolicyMapElementName,
       "cfprGmetaPolicyMapHolderTable": cfprGmetaPolicyMapHolderTable,
       "cfprGmetaPolicyMapHolderEntry": cfprGmetaPolicyMapHolderEntry,
       "cfprGmetaPolicyMapHolderInstanceId": cfprGmetaPolicyMapHolderInstanceId,
       "cfprGmetaPolicyMapHolderDn": cfprGmetaPolicyMapHolderDn,
       "cfprGmetaPolicyMapHolderRn": cfprGmetaPolicyMapHolderRn,
       "cfprGmetaPropTable": cfprGmetaPropTable,
       "cfprGmetaPropEntry": cfprGmetaPropEntry,
       "cfprGmetaPropInstanceId": cfprGmetaPropInstanceId,
       "cfprGmetaPropDn": cfprGmetaPropDn,
       "cfprGmetaPropRn": cfprGmetaPropRn,
       "cfprGmetaPropName": cfprGmetaPropName,
       "cfprGmetaPropOrder": cfprGmetaPropOrder,
       "cfprGmetaPropPropId": cfprGmetaPropPropId}
)
