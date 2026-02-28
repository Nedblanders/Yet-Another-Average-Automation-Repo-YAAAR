# SNMP MIB module (CISCO-FIREPOWER-AP-GMETA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-GMETA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:20:51 2026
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
 CfprApExtpolConnType,
 CfprApFsmCompletion,
 CfprApFsmFsmStageStatus,
 CfprApGmetaCategory,
 CfprApGmetaHolderFsmCurrentFsm,
 CfprApGmetaHolderFsmStageName,
 CfprApGmetaHolderFsmTaskFlags,
 CfprApGmetaHolderFsmTaskItem,
 CfprApGmetaInventoryStatus,
 CfprApGmetaPollInterval,
 CfprApMoMoClassId) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApConditionRemoteInvRslt",
    "CfprApExtpolConnType",
    "CfprApFsmCompletion",
    "CfprApFsmFsmStageStatus",
    "CfprApGmetaCategory",
    "CfprApGmetaHolderFsmCurrentFsm",
    "CfprApGmetaHolderFsmStageName",
    "CfprApGmetaHolderFsmTaskFlags",
    "CfprApGmetaHolderFsmTaskItem",
    "CfprApGmetaInventoryStatus",
    "CfprApGmetaPollInterval",
    "CfprApMoMoClassId")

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

cfprApGmetaObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33)
)
if mibBuilder.loadTexts:
    cfprApGmetaObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApGmetaObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApGmetaObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApGmetaObjects.setDescription("MIB representation of the Cisco Firepower GMETA management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApGmetaClassTable_Object = MibTable
cfprApGmetaClassTable = _CfprApGmetaClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1)
)
if mibBuilder.loadTexts:
    cfprApGmetaClassTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassTable.setDescription("Cisco Firepower gmeta:Class managed object table")
_CfprApGmetaClassEntry_Object = MibTableRow
cfprApGmetaClassEntry = _CfprApGmetaClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1, 1)
)
cfprApGmetaClassEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-GMETA-MIB", "cfprApGmetaClassInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApGmetaClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassEntry.setDescription("Entry for the cfprApGmetaClassTable table.")
_CfprApGmetaClassInstanceId_Type = CfprApManagedObjectId
_CfprApGmetaClassInstanceId_Object = MibTableColumn
cfprApGmetaClassInstanceId = _CfprApGmetaClassInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1, 1, 1),
    _CfprApGmetaClassInstanceId_Type()
)
cfprApGmetaClassInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApGmetaClassInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApGmetaClassDn_Type = CfprApManagedObjectDn
_CfprApGmetaClassDn_Object = MibTableColumn
cfprApGmetaClassDn = _CfprApGmetaClassDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1, 1, 2),
    _CfprApGmetaClassDn_Type()
)
cfprApGmetaClassDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaClassDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassDn.setDescription("Cisco Firepower gmeta:Class:dn managed object property")
_CfprApGmetaClassRn_Type = SnmpAdminString
_CfprApGmetaClassRn_Object = MibTableColumn
cfprApGmetaClassRn = _CfprApGmetaClassRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1, 1, 3),
    _CfprApGmetaClassRn_Type()
)
cfprApGmetaClassRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaClassRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassRn.setDescription("Cisco Firepower gmeta:Class:rn managed object property")
_CfprApGmetaClassAdminPropMask_Type = Unsigned64
_CfprApGmetaClassAdminPropMask_Object = MibTableColumn
cfprApGmetaClassAdminPropMask = _CfprApGmetaClassAdminPropMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1, 1, 4),
    _CfprApGmetaClassAdminPropMask_Type()
)
cfprApGmetaClassAdminPropMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaClassAdminPropMask.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassAdminPropMask.setDescription("Cisco Firepower gmeta:Class:adminPropMask managed object property")
_CfprApGmetaClassEpClassId_Type = CfprApMoMoClassId
_CfprApGmetaClassEpClassId_Object = MibTableColumn
cfprApGmetaClassEpClassId = _CfprApGmetaClassEpClassId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1, 1, 5),
    _CfprApGmetaClassEpClassId_Type()
)
cfprApGmetaClassEpClassId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaClassEpClassId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassEpClassId.setDescription("Cisco Firepower gmeta:Class:epClassId managed object property")
_CfprApGmetaClassId_Type = Gauge32
_CfprApGmetaClassId_Object = MibTableColumn
cfprApGmetaClassId = _CfprApGmetaClassId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1, 1, 6),
    _CfprApGmetaClassId_Type()
)
cfprApGmetaClassId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaClassId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassId.setDescription("Cisco Firepower gmeta:Class:id managed object property")
_CfprApGmetaClassName_Type = SnmpAdminString
_CfprApGmetaClassName_Object = MibTableColumn
cfprApGmetaClassName = _CfprApGmetaClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1, 1, 7),
    _CfprApGmetaClassName_Type()
)
cfprApGmetaClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaClassName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassName.setDescription("Cisco Firepower gmeta:Class:name managed object property")
_CfprApGmetaClassOperPropMask_Type = Unsigned64
_CfprApGmetaClassOperPropMask_Object = MibTableColumn
cfprApGmetaClassOperPropMask = _CfprApGmetaClassOperPropMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 1, 1, 8),
    _CfprApGmetaClassOperPropMask_Type()
)
cfprApGmetaClassOperPropMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaClassOperPropMask.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaClassOperPropMask.setDescription("Cisco Firepower gmeta:Class:operPropMask managed object property")
_CfprApGmetaEpTable_Object = MibTable
cfprApGmetaEpTable = _CfprApGmetaEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 2)
)
if mibBuilder.loadTexts:
    cfprApGmetaEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaEpTable.setDescription("Cisco Firepower gmeta:Ep managed object table")
_CfprApGmetaEpEntry_Object = MibTableRow
cfprApGmetaEpEntry = _CfprApGmetaEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 2, 1)
)
cfprApGmetaEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-GMETA-MIB", "cfprApGmetaEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApGmetaEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaEpEntry.setDescription("Entry for the cfprApGmetaEpTable table.")
_CfprApGmetaEpInstanceId_Type = CfprApManagedObjectId
_CfprApGmetaEpInstanceId_Object = MibTableColumn
cfprApGmetaEpInstanceId = _CfprApGmetaEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 2, 1, 1),
    _CfprApGmetaEpInstanceId_Type()
)
cfprApGmetaEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApGmetaEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApGmetaEpDn_Type = CfprApManagedObjectDn
_CfprApGmetaEpDn_Object = MibTableColumn
cfprApGmetaEpDn = _CfprApGmetaEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 2, 1, 2),
    _CfprApGmetaEpDn_Type()
)
cfprApGmetaEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaEpDn.setDescription("Cisco Firepower gmeta:Ep:dn managed object property")
_CfprApGmetaEpRn_Type = SnmpAdminString
_CfprApGmetaEpRn_Object = MibTableColumn
cfprApGmetaEpRn = _CfprApGmetaEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 2, 1, 3),
    _CfprApGmetaEpRn_Type()
)
cfprApGmetaEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaEpRn.setDescription("Cisco Firepower gmeta:Ep:rn managed object property")
_CfprApGmetaHolderTable_Object = MibTable
cfprApGmetaHolderTable = _CfprApGmetaHolderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3)
)
if mibBuilder.loadTexts:
    cfprApGmetaHolderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderTable.setDescription("Cisco Firepower gmeta:Holder managed object table")
_CfprApGmetaHolderEntry_Object = MibTableRow
cfprApGmetaHolderEntry = _CfprApGmetaHolderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1)
)
cfprApGmetaHolderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-GMETA-MIB", "cfprApGmetaHolderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApGmetaHolderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderEntry.setDescription("Entry for the cfprApGmetaHolderTable table.")
_CfprApGmetaHolderInstanceId_Type = CfprApManagedObjectId
_CfprApGmetaHolderInstanceId_Object = MibTableColumn
cfprApGmetaHolderInstanceId = _CfprApGmetaHolderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 1),
    _CfprApGmetaHolderInstanceId_Type()
)
cfprApGmetaHolderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApGmetaHolderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApGmetaHolderDn_Type = CfprApManagedObjectDn
_CfprApGmetaHolderDn_Object = MibTableColumn
cfprApGmetaHolderDn = _CfprApGmetaHolderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 2),
    _CfprApGmetaHolderDn_Type()
)
cfprApGmetaHolderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderDn.setDescription("Cisco Firepower gmeta:Holder:dn managed object property")
_CfprApGmetaHolderRn_Type = SnmpAdminString
_CfprApGmetaHolderRn_Object = MibTableColumn
cfprApGmetaHolderRn = _CfprApGmetaHolderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 3),
    _CfprApGmetaHolderRn_Type()
)
cfprApGmetaHolderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderRn.setDescription("Cisco Firepower gmeta:Holder:rn managed object property")
_CfprApGmetaHolderCategory_Type = CfprApGmetaCategory
_CfprApGmetaHolderCategory_Object = MibTableColumn
cfprApGmetaHolderCategory = _CfprApGmetaHolderCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 4),
    _CfprApGmetaHolderCategory_Type()
)
cfprApGmetaHolderCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderCategory.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderCategory.setDescription("Cisco Firepower gmeta:Holder:category managed object property")
_CfprApGmetaHolderFsmDescr_Type = SnmpAdminString
_CfprApGmetaHolderFsmDescr_Object = MibTableColumn
cfprApGmetaHolderFsmDescr = _CfprApGmetaHolderFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 5),
    _CfprApGmetaHolderFsmDescr_Type()
)
cfprApGmetaHolderFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmDescr.setDescription("Cisco Firepower gmeta:Holder:fsmDescr managed object property")
_CfprApGmetaHolderFsmFlags_Type = SnmpAdminString
_CfprApGmetaHolderFsmFlags_Object = MibTableColumn
cfprApGmetaHolderFsmFlags = _CfprApGmetaHolderFsmFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 6),
    _CfprApGmetaHolderFsmFlags_Type()
)
cfprApGmetaHolderFsmFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmFlags.setDescription("Cisco Firepower gmeta:Holder:fsmFlags managed object property")
_CfprApGmetaHolderFsmPrev_Type = SnmpAdminString
_CfprApGmetaHolderFsmPrev_Object = MibTableColumn
cfprApGmetaHolderFsmPrev = _CfprApGmetaHolderFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 7),
    _CfprApGmetaHolderFsmPrev_Type()
)
cfprApGmetaHolderFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmPrev.setDescription("Cisco Firepower gmeta:Holder:fsmPrev managed object property")
_CfprApGmetaHolderFsmProgr_Type = Gauge32
_CfprApGmetaHolderFsmProgr_Object = MibTableColumn
cfprApGmetaHolderFsmProgr = _CfprApGmetaHolderFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 8),
    _CfprApGmetaHolderFsmProgr_Type()
)
cfprApGmetaHolderFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmProgr.setDescription("Cisco Firepower gmeta:Holder:fsmProgr managed object property")
_CfprApGmetaHolderFsmRmtInvErrCode_Type = Gauge32
_CfprApGmetaHolderFsmRmtInvErrCode_Object = MibTableColumn
cfprApGmetaHolderFsmRmtInvErrCode = _CfprApGmetaHolderFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 9),
    _CfprApGmetaHolderFsmRmtInvErrCode_Type()
)
cfprApGmetaHolderFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtInvErrCode.setDescription("Cisco Firepower gmeta:Holder:fsmRmtInvErrCode managed object property")
_CfprApGmetaHolderFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApGmetaHolderFsmRmtInvErrDescr_Object = MibTableColumn
cfprApGmetaHolderFsmRmtInvErrDescr = _CfprApGmetaHolderFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 10),
    _CfprApGmetaHolderFsmRmtInvErrDescr_Type()
)
cfprApGmetaHolderFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtInvErrDescr.setDescription("Cisco Firepower gmeta:Holder:fsmRmtInvErrDescr managed object property")
_CfprApGmetaHolderFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApGmetaHolderFsmRmtInvRslt_Object = MibTableColumn
cfprApGmetaHolderFsmRmtInvRslt = _CfprApGmetaHolderFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 11),
    _CfprApGmetaHolderFsmRmtInvRslt_Type()
)
cfprApGmetaHolderFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtInvRslt.setDescription("Cisco Firepower gmeta:Holder:fsmRmtInvRslt managed object property")
_CfprApGmetaHolderFsmStageDescr_Type = SnmpAdminString
_CfprApGmetaHolderFsmStageDescr_Object = MibTableColumn
cfprApGmetaHolderFsmStageDescr = _CfprApGmetaHolderFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 12),
    _CfprApGmetaHolderFsmStageDescr_Type()
)
cfprApGmetaHolderFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageDescr.setDescription("Cisco Firepower gmeta:Holder:fsmStageDescr managed object property")
_CfprApGmetaHolderFsmStamp_Type = DateAndTime
_CfprApGmetaHolderFsmStamp_Object = MibTableColumn
cfprApGmetaHolderFsmStamp = _CfprApGmetaHolderFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 13),
    _CfprApGmetaHolderFsmStamp_Type()
)
cfprApGmetaHolderFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStamp.setDescription("Cisco Firepower gmeta:Holder:fsmStamp managed object property")
_CfprApGmetaHolderFsmStatus_Type = SnmpAdminString
_CfprApGmetaHolderFsmStatus_Object = MibTableColumn
cfprApGmetaHolderFsmStatus = _CfprApGmetaHolderFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 14),
    _CfprApGmetaHolderFsmStatus_Type()
)
cfprApGmetaHolderFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStatus.setDescription("Cisco Firepower gmeta:Holder:fsmStatus managed object property")
_CfprApGmetaHolderFsmTry_Type = Gauge32
_CfprApGmetaHolderFsmTry_Object = MibTableColumn
cfprApGmetaHolderFsmTry = _CfprApGmetaHolderFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 15),
    _CfprApGmetaHolderFsmTry_Type()
)
cfprApGmetaHolderFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTry.setDescription("Cisco Firepower gmeta:Holder:fsmTry managed object property")
_CfprApGmetaHolderInventoryStatus_Type = CfprApGmetaInventoryStatus
_CfprApGmetaHolderInventoryStatus_Object = MibTableColumn
cfprApGmetaHolderInventoryStatus = _CfprApGmetaHolderInventoryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 16),
    _CfprApGmetaHolderInventoryStatus_Type()
)
cfprApGmetaHolderInventoryStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderInventoryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderInventoryStatus.setDescription("Cisco Firepower gmeta:Holder:inventoryStatus managed object property")
_CfprApGmetaHolderPollInterval_Type = CfprApGmetaPollInterval
_CfprApGmetaHolderPollInterval_Object = MibTableColumn
cfprApGmetaHolderPollInterval = _CfprApGmetaHolderPollInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 17),
    _CfprApGmetaHolderPollInterval_Type()
)
cfprApGmetaHolderPollInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderPollInterval.setDescription("Cisco Firepower gmeta:Holder:pollInterval managed object property")
_CfprApGmetaHolderProvider_Type = CfprApExtpolConnType
_CfprApGmetaHolderProvider_Object = MibTableColumn
cfprApGmetaHolderProvider = _CfprApGmetaHolderProvider_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 3, 1, 18),
    _CfprApGmetaHolderProvider_Type()
)
cfprApGmetaHolderProvider.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderProvider.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderProvider.setDescription("Cisco Firepower gmeta:Holder:provider managed object property")
_CfprApGmetaHolderFsmTable_Object = MibTable
cfprApGmetaHolderFsmTable = _CfprApGmetaHolderFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4)
)
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTable.setDescription("Cisco Firepower gmeta:HolderFsm managed object table")
_CfprApGmetaHolderFsmEntry_Object = MibTableRow
cfprApGmetaHolderFsmEntry = _CfprApGmetaHolderFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1)
)
cfprApGmetaHolderFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-GMETA-MIB", "cfprApGmetaHolderFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmEntry.setDescription("Entry for the cfprApGmetaHolderFsmTable table.")
_CfprApGmetaHolderFsmInstanceId_Type = CfprApManagedObjectId
_CfprApGmetaHolderFsmInstanceId_Object = MibTableColumn
cfprApGmetaHolderFsmInstanceId = _CfprApGmetaHolderFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 1),
    _CfprApGmetaHolderFsmInstanceId_Type()
)
cfprApGmetaHolderFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApGmetaHolderFsmDn_Type = CfprApManagedObjectDn
_CfprApGmetaHolderFsmDn_Object = MibTableColumn
cfprApGmetaHolderFsmDn = _CfprApGmetaHolderFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 2),
    _CfprApGmetaHolderFsmDn_Type()
)
cfprApGmetaHolderFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmDn.setDescription("Cisco Firepower gmeta:HolderFsm:dn managed object property")
_CfprApGmetaHolderFsmRn_Type = SnmpAdminString
_CfprApGmetaHolderFsmRn_Object = MibTableColumn
cfprApGmetaHolderFsmRn = _CfprApGmetaHolderFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 3),
    _CfprApGmetaHolderFsmRn_Type()
)
cfprApGmetaHolderFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRn.setDescription("Cisco Firepower gmeta:HolderFsm:rn managed object property")
_CfprApGmetaHolderFsmCompletionTime_Type = DateAndTime
_CfprApGmetaHolderFsmCompletionTime_Object = MibTableColumn
cfprApGmetaHolderFsmCompletionTime = _CfprApGmetaHolderFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 4),
    _CfprApGmetaHolderFsmCompletionTime_Type()
)
cfprApGmetaHolderFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmCompletionTime.setDescription("Cisco Firepower gmeta:HolderFsm:completionTime managed object property")
_CfprApGmetaHolderFsmCurrentFsm_Type = CfprApGmetaHolderFsmCurrentFsm
_CfprApGmetaHolderFsmCurrentFsm_Object = MibTableColumn
cfprApGmetaHolderFsmCurrentFsm = _CfprApGmetaHolderFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 5),
    _CfprApGmetaHolderFsmCurrentFsm_Type()
)
cfprApGmetaHolderFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmCurrentFsm.setDescription("Cisco Firepower gmeta:HolderFsm:currentFsm managed object property")
_CfprApGmetaHolderFsmDescrData_Type = SnmpAdminString
_CfprApGmetaHolderFsmDescrData_Object = MibTableColumn
cfprApGmetaHolderFsmDescrData = _CfprApGmetaHolderFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 6),
    _CfprApGmetaHolderFsmDescrData_Type()
)
cfprApGmetaHolderFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmDescrData.setDescription("Cisco Firepower gmeta:HolderFsm:descr managed object property")
_CfprApGmetaHolderFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApGmetaHolderFsmFsmStatus_Object = MibTableColumn
cfprApGmetaHolderFsmFsmStatus = _CfprApGmetaHolderFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 7),
    _CfprApGmetaHolderFsmFsmStatus_Type()
)
cfprApGmetaHolderFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmFsmStatus.setDescription("Cisco Firepower gmeta:HolderFsm:fsmStatus managed object property")
_CfprApGmetaHolderFsmProgress_Type = Gauge32
_CfprApGmetaHolderFsmProgress_Object = MibTableColumn
cfprApGmetaHolderFsmProgress = _CfprApGmetaHolderFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 8),
    _CfprApGmetaHolderFsmProgress_Type()
)
cfprApGmetaHolderFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmProgress.setDescription("Cisco Firepower gmeta:HolderFsm:progress managed object property")
_CfprApGmetaHolderFsmRmtErrCode_Type = Gauge32
_CfprApGmetaHolderFsmRmtErrCode_Object = MibTableColumn
cfprApGmetaHolderFsmRmtErrCode = _CfprApGmetaHolderFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 9),
    _CfprApGmetaHolderFsmRmtErrCode_Type()
)
cfprApGmetaHolderFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtErrCode.setDescription("Cisco Firepower gmeta:HolderFsm:rmtErrCode managed object property")
_CfprApGmetaHolderFsmRmtErrDescr_Type = SnmpAdminString
_CfprApGmetaHolderFsmRmtErrDescr_Object = MibTableColumn
cfprApGmetaHolderFsmRmtErrDescr = _CfprApGmetaHolderFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 10),
    _CfprApGmetaHolderFsmRmtErrDescr_Type()
)
cfprApGmetaHolderFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtErrDescr.setDescription("Cisco Firepower gmeta:HolderFsm:rmtErrDescr managed object property")
_CfprApGmetaHolderFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApGmetaHolderFsmRmtRslt_Object = MibTableColumn
cfprApGmetaHolderFsmRmtRslt = _CfprApGmetaHolderFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 4, 1, 11),
    _CfprApGmetaHolderFsmRmtRslt_Type()
)
cfprApGmetaHolderFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmRmtRslt.setDescription("Cisco Firepower gmeta:HolderFsm:rmtRslt managed object property")
_CfprApGmetaHolderFsmStageTable_Object = MibTable
cfprApGmetaHolderFsmStageTable = _CfprApGmetaHolderFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5)
)
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageTable.setDescription("Cisco Firepower gmeta:HolderFsmStage managed object table")
_CfprApGmetaHolderFsmStageEntry_Object = MibTableRow
cfprApGmetaHolderFsmStageEntry = _CfprApGmetaHolderFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1)
)
cfprApGmetaHolderFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-GMETA-MIB", "cfprApGmetaHolderFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageEntry.setDescription("Entry for the cfprApGmetaHolderFsmStageTable table.")
_CfprApGmetaHolderFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApGmetaHolderFsmStageInstanceId_Object = MibTableColumn
cfprApGmetaHolderFsmStageInstanceId = _CfprApGmetaHolderFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1, 1),
    _CfprApGmetaHolderFsmStageInstanceId_Type()
)
cfprApGmetaHolderFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApGmetaHolderFsmStageDn_Type = CfprApManagedObjectDn
_CfprApGmetaHolderFsmStageDn_Object = MibTableColumn
cfprApGmetaHolderFsmStageDn = _CfprApGmetaHolderFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1, 2),
    _CfprApGmetaHolderFsmStageDn_Type()
)
cfprApGmetaHolderFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageDn.setDescription("Cisco Firepower gmeta:HolderFsmStage:dn managed object property")
_CfprApGmetaHolderFsmStageRn_Type = SnmpAdminString
_CfprApGmetaHolderFsmStageRn_Object = MibTableColumn
cfprApGmetaHolderFsmStageRn = _CfprApGmetaHolderFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1, 3),
    _CfprApGmetaHolderFsmStageRn_Type()
)
cfprApGmetaHolderFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageRn.setDescription("Cisco Firepower gmeta:HolderFsmStage:rn managed object property")
_CfprApGmetaHolderFsmStageDescrData_Type = SnmpAdminString
_CfprApGmetaHolderFsmStageDescrData_Object = MibTableColumn
cfprApGmetaHolderFsmStageDescrData = _CfprApGmetaHolderFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1, 4),
    _CfprApGmetaHolderFsmStageDescrData_Type()
)
cfprApGmetaHolderFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageDescrData.setDescription("Cisco Firepower gmeta:HolderFsmStage:descr managed object property")
_CfprApGmetaHolderFsmStageLastUpdateTime_Type = DateAndTime
_CfprApGmetaHolderFsmStageLastUpdateTime_Object = MibTableColumn
cfprApGmetaHolderFsmStageLastUpdateTime = _CfprApGmetaHolderFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1, 5),
    _CfprApGmetaHolderFsmStageLastUpdateTime_Type()
)
cfprApGmetaHolderFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageLastUpdateTime.setDescription("Cisco Firepower gmeta:HolderFsmStage:lastUpdateTime managed object property")
_CfprApGmetaHolderFsmStageName_Type = CfprApGmetaHolderFsmStageName
_CfprApGmetaHolderFsmStageName_Object = MibTableColumn
cfprApGmetaHolderFsmStageName = _CfprApGmetaHolderFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1, 6),
    _CfprApGmetaHolderFsmStageName_Type()
)
cfprApGmetaHolderFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageName.setDescription("Cisco Firepower gmeta:HolderFsmStage:name managed object property")
_CfprApGmetaHolderFsmStageOrder_Type = Gauge32
_CfprApGmetaHolderFsmStageOrder_Object = MibTableColumn
cfprApGmetaHolderFsmStageOrder = _CfprApGmetaHolderFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1, 7),
    _CfprApGmetaHolderFsmStageOrder_Type()
)
cfprApGmetaHolderFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageOrder.setDescription("Cisco Firepower gmeta:HolderFsmStage:order managed object property")
_CfprApGmetaHolderFsmStageRetry_Type = Gauge32
_CfprApGmetaHolderFsmStageRetry_Object = MibTableColumn
cfprApGmetaHolderFsmStageRetry = _CfprApGmetaHolderFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1, 8),
    _CfprApGmetaHolderFsmStageRetry_Type()
)
cfprApGmetaHolderFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageRetry.setDescription("Cisco Firepower gmeta:HolderFsmStage:retry managed object property")
_CfprApGmetaHolderFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApGmetaHolderFsmStageStageStatus_Object = MibTableColumn
cfprApGmetaHolderFsmStageStageStatus = _CfprApGmetaHolderFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 5, 1, 9),
    _CfprApGmetaHolderFsmStageStageStatus_Type()
)
cfprApGmetaHolderFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmStageStageStatus.setDescription("Cisco Firepower gmeta:HolderFsmStage:stageStatus managed object property")
_CfprApGmetaHolderFsmTaskTable_Object = MibTable
cfprApGmetaHolderFsmTaskTable = _CfprApGmetaHolderFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 6)
)
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskTable.setDescription("Cisco Firepower gmeta:HolderFsmTask managed object table")
_CfprApGmetaHolderFsmTaskEntry_Object = MibTableRow
cfprApGmetaHolderFsmTaskEntry = _CfprApGmetaHolderFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 6, 1)
)
cfprApGmetaHolderFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-GMETA-MIB", "cfprApGmetaHolderFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskEntry.setDescription("Entry for the cfprApGmetaHolderFsmTaskTable table.")
_CfprApGmetaHolderFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApGmetaHolderFsmTaskInstanceId_Object = MibTableColumn
cfprApGmetaHolderFsmTaskInstanceId = _CfprApGmetaHolderFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 6, 1, 1),
    _CfprApGmetaHolderFsmTaskInstanceId_Type()
)
cfprApGmetaHolderFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApGmetaHolderFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApGmetaHolderFsmTaskDn_Object = MibTableColumn
cfprApGmetaHolderFsmTaskDn = _CfprApGmetaHolderFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 6, 1, 2),
    _CfprApGmetaHolderFsmTaskDn_Type()
)
cfprApGmetaHolderFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskDn.setDescription("Cisco Firepower gmeta:HolderFsmTask:dn managed object property")
_CfprApGmetaHolderFsmTaskRn_Type = SnmpAdminString
_CfprApGmetaHolderFsmTaskRn_Object = MibTableColumn
cfprApGmetaHolderFsmTaskRn = _CfprApGmetaHolderFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 6, 1, 3),
    _CfprApGmetaHolderFsmTaskRn_Type()
)
cfprApGmetaHolderFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskRn.setDescription("Cisco Firepower gmeta:HolderFsmTask:rn managed object property")
_CfprApGmetaHolderFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApGmetaHolderFsmTaskCompletion_Object = MibTableColumn
cfprApGmetaHolderFsmTaskCompletion = _CfprApGmetaHolderFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 6, 1, 4),
    _CfprApGmetaHolderFsmTaskCompletion_Type()
)
cfprApGmetaHolderFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskCompletion.setDescription("Cisco Firepower gmeta:HolderFsmTask:completion managed object property")
_CfprApGmetaHolderFsmTaskFlags_Type = CfprApGmetaHolderFsmTaskFlags
_CfprApGmetaHolderFsmTaskFlags_Object = MibTableColumn
cfprApGmetaHolderFsmTaskFlags = _CfprApGmetaHolderFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 6, 1, 5),
    _CfprApGmetaHolderFsmTaskFlags_Type()
)
cfprApGmetaHolderFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskFlags.setDescription("Cisco Firepower gmeta:HolderFsmTask:flags managed object property")
_CfprApGmetaHolderFsmTaskItem_Type = CfprApGmetaHolderFsmTaskItem
_CfprApGmetaHolderFsmTaskItem_Object = MibTableColumn
cfprApGmetaHolderFsmTaskItem = _CfprApGmetaHolderFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 6, 1, 6),
    _CfprApGmetaHolderFsmTaskItem_Type()
)
cfprApGmetaHolderFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskItem.setDescription("Cisco Firepower gmeta:HolderFsmTask:item managed object property")
_CfprApGmetaHolderFsmTaskSeqId_Type = Gauge32
_CfprApGmetaHolderFsmTaskSeqId_Object = MibTableColumn
cfprApGmetaHolderFsmTaskSeqId = _CfprApGmetaHolderFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 6, 1, 7),
    _CfprApGmetaHolderFsmTaskSeqId_Type()
)
cfprApGmetaHolderFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaHolderFsmTaskSeqId.setDescription("Cisco Firepower gmeta:HolderFsmTask:seqId managed object property")
_CfprApGmetaPolicyMapElementTable_Object = MibTable
cfprApGmetaPolicyMapElementTable = _CfprApGmetaPolicyMapElementTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 7)
)
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementTable.setDescription("Cisco Firepower gmeta:PolicyMapElement managed object table")
_CfprApGmetaPolicyMapElementEntry_Object = MibTableRow
cfprApGmetaPolicyMapElementEntry = _CfprApGmetaPolicyMapElementEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 7, 1)
)
cfprApGmetaPolicyMapElementEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-GMETA-MIB", "cfprApGmetaPolicyMapElementInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementEntry.setDescription("Entry for the cfprApGmetaPolicyMapElementTable table.")
_CfprApGmetaPolicyMapElementInstanceId_Type = CfprApManagedObjectId
_CfprApGmetaPolicyMapElementInstanceId_Object = MibTableColumn
cfprApGmetaPolicyMapElementInstanceId = _CfprApGmetaPolicyMapElementInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 7, 1, 1),
    _CfprApGmetaPolicyMapElementInstanceId_Type()
)
cfprApGmetaPolicyMapElementInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApGmetaPolicyMapElementDn_Type = CfprApManagedObjectDn
_CfprApGmetaPolicyMapElementDn_Object = MibTableColumn
cfprApGmetaPolicyMapElementDn = _CfprApGmetaPolicyMapElementDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 7, 1, 2),
    _CfprApGmetaPolicyMapElementDn_Type()
)
cfprApGmetaPolicyMapElementDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementDn.setDescription("Cisco Firepower gmeta:PolicyMapElement:dn managed object property")
_CfprApGmetaPolicyMapElementRn_Type = SnmpAdminString
_CfprApGmetaPolicyMapElementRn_Object = MibTableColumn
cfprApGmetaPolicyMapElementRn = _CfprApGmetaPolicyMapElementRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 7, 1, 3),
    _CfprApGmetaPolicyMapElementRn_Type()
)
cfprApGmetaPolicyMapElementRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementRn.setDescription("Cisco Firepower gmeta:PolicyMapElement:rn managed object property")
_CfprApGmetaPolicyMapElementName_Type = SnmpAdminString
_CfprApGmetaPolicyMapElementName_Object = MibTableColumn
cfprApGmetaPolicyMapElementName = _CfprApGmetaPolicyMapElementName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 7, 1, 4),
    _CfprApGmetaPolicyMapElementName_Type()
)
cfprApGmetaPolicyMapElementName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapElementName.setDescription("Cisco Firepower gmeta:PolicyMapElement:name managed object property")
_CfprApGmetaPolicyMapHolderTable_Object = MibTable
cfprApGmetaPolicyMapHolderTable = _CfprApGmetaPolicyMapHolderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 8)
)
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderTable.setDescription("Cisco Firepower gmeta:PolicyMapHolder managed object table")
_CfprApGmetaPolicyMapHolderEntry_Object = MibTableRow
cfprApGmetaPolicyMapHolderEntry = _CfprApGmetaPolicyMapHolderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 8, 1)
)
cfprApGmetaPolicyMapHolderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-GMETA-MIB", "cfprApGmetaPolicyMapHolderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderEntry.setDescription("Entry for the cfprApGmetaPolicyMapHolderTable table.")
_CfprApGmetaPolicyMapHolderInstanceId_Type = CfprApManagedObjectId
_CfprApGmetaPolicyMapHolderInstanceId_Object = MibTableColumn
cfprApGmetaPolicyMapHolderInstanceId = _CfprApGmetaPolicyMapHolderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 8, 1, 1),
    _CfprApGmetaPolicyMapHolderInstanceId_Type()
)
cfprApGmetaPolicyMapHolderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApGmetaPolicyMapHolderDn_Type = CfprApManagedObjectDn
_CfprApGmetaPolicyMapHolderDn_Object = MibTableColumn
cfprApGmetaPolicyMapHolderDn = _CfprApGmetaPolicyMapHolderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 8, 1, 2),
    _CfprApGmetaPolicyMapHolderDn_Type()
)
cfprApGmetaPolicyMapHolderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderDn.setDescription("Cisco Firepower gmeta:PolicyMapHolder:dn managed object property")
_CfprApGmetaPolicyMapHolderRn_Type = SnmpAdminString
_CfprApGmetaPolicyMapHolderRn_Object = MibTableColumn
cfprApGmetaPolicyMapHolderRn = _CfprApGmetaPolicyMapHolderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 8, 1, 3),
    _CfprApGmetaPolicyMapHolderRn_Type()
)
cfprApGmetaPolicyMapHolderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPolicyMapHolderRn.setDescription("Cisco Firepower gmeta:PolicyMapHolder:rn managed object property")
_CfprApGmetaPropTable_Object = MibTable
cfprApGmetaPropTable = _CfprApGmetaPropTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 9)
)
if mibBuilder.loadTexts:
    cfprApGmetaPropTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPropTable.setDescription("Cisco Firepower gmeta:Prop managed object table")
_CfprApGmetaPropEntry_Object = MibTableRow
cfprApGmetaPropEntry = _CfprApGmetaPropEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 9, 1)
)
cfprApGmetaPropEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-GMETA-MIB", "cfprApGmetaPropInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApGmetaPropEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPropEntry.setDescription("Entry for the cfprApGmetaPropTable table.")
_CfprApGmetaPropInstanceId_Type = CfprApManagedObjectId
_CfprApGmetaPropInstanceId_Object = MibTableColumn
cfprApGmetaPropInstanceId = _CfprApGmetaPropInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 9, 1, 1),
    _CfprApGmetaPropInstanceId_Type()
)
cfprApGmetaPropInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApGmetaPropInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPropInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApGmetaPropDn_Type = CfprApManagedObjectDn
_CfprApGmetaPropDn_Object = MibTableColumn
cfprApGmetaPropDn = _CfprApGmetaPropDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 9, 1, 2),
    _CfprApGmetaPropDn_Type()
)
cfprApGmetaPropDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPropDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPropDn.setDescription("Cisco Firepower gmeta:Prop:dn managed object property")
_CfprApGmetaPropRn_Type = SnmpAdminString
_CfprApGmetaPropRn_Object = MibTableColumn
cfprApGmetaPropRn = _CfprApGmetaPropRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 9, 1, 3),
    _CfprApGmetaPropRn_Type()
)
cfprApGmetaPropRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPropRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPropRn.setDescription("Cisco Firepower gmeta:Prop:rn managed object property")
_CfprApGmetaPropName_Type = SnmpAdminString
_CfprApGmetaPropName_Object = MibTableColumn
cfprApGmetaPropName = _CfprApGmetaPropName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 9, 1, 4),
    _CfprApGmetaPropName_Type()
)
cfprApGmetaPropName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPropName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPropName.setDescription("Cisco Firepower gmeta:Prop:name managed object property")
_CfprApGmetaPropOrder_Type = Gauge32
_CfprApGmetaPropOrder_Object = MibTableColumn
cfprApGmetaPropOrder = _CfprApGmetaPropOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 9, 1, 5),
    _CfprApGmetaPropOrder_Type()
)
cfprApGmetaPropOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPropOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPropOrder.setDescription("Cisco Firepower gmeta:Prop:order managed object property")
_CfprApGmetaPropPropId_Type = SnmpAdminString
_CfprApGmetaPropPropId_Object = MibTableColumn
cfprApGmetaPropPropId = _CfprApGmetaPropPropId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 33, 9, 1, 6),
    _CfprApGmetaPropPropId_Type()
)
cfprApGmetaPropPropId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApGmetaPropPropId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApGmetaPropPropId.setDescription("Cisco Firepower gmeta:Prop:propId managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-GMETA-MIB",
    **{"cfprApGmetaObjects": cfprApGmetaObjects,
       "cfprApGmetaClassTable": cfprApGmetaClassTable,
       "cfprApGmetaClassEntry": cfprApGmetaClassEntry,
       "cfprApGmetaClassInstanceId": cfprApGmetaClassInstanceId,
       "cfprApGmetaClassDn": cfprApGmetaClassDn,
       "cfprApGmetaClassRn": cfprApGmetaClassRn,
       "cfprApGmetaClassAdminPropMask": cfprApGmetaClassAdminPropMask,
       "cfprApGmetaClassEpClassId": cfprApGmetaClassEpClassId,
       "cfprApGmetaClassId": cfprApGmetaClassId,
       "cfprApGmetaClassName": cfprApGmetaClassName,
       "cfprApGmetaClassOperPropMask": cfprApGmetaClassOperPropMask,
       "cfprApGmetaEpTable": cfprApGmetaEpTable,
       "cfprApGmetaEpEntry": cfprApGmetaEpEntry,
       "cfprApGmetaEpInstanceId": cfprApGmetaEpInstanceId,
       "cfprApGmetaEpDn": cfprApGmetaEpDn,
       "cfprApGmetaEpRn": cfprApGmetaEpRn,
       "cfprApGmetaHolderTable": cfprApGmetaHolderTable,
       "cfprApGmetaHolderEntry": cfprApGmetaHolderEntry,
       "cfprApGmetaHolderInstanceId": cfprApGmetaHolderInstanceId,
       "cfprApGmetaHolderDn": cfprApGmetaHolderDn,
       "cfprApGmetaHolderRn": cfprApGmetaHolderRn,
       "cfprApGmetaHolderCategory": cfprApGmetaHolderCategory,
       "cfprApGmetaHolderFsmDescr": cfprApGmetaHolderFsmDescr,
       "cfprApGmetaHolderFsmFlags": cfprApGmetaHolderFsmFlags,
       "cfprApGmetaHolderFsmPrev": cfprApGmetaHolderFsmPrev,
       "cfprApGmetaHolderFsmProgr": cfprApGmetaHolderFsmProgr,
       "cfprApGmetaHolderFsmRmtInvErrCode": cfprApGmetaHolderFsmRmtInvErrCode,
       "cfprApGmetaHolderFsmRmtInvErrDescr": cfprApGmetaHolderFsmRmtInvErrDescr,
       "cfprApGmetaHolderFsmRmtInvRslt": cfprApGmetaHolderFsmRmtInvRslt,
       "cfprApGmetaHolderFsmStageDescr": cfprApGmetaHolderFsmStageDescr,
       "cfprApGmetaHolderFsmStamp": cfprApGmetaHolderFsmStamp,
       "cfprApGmetaHolderFsmStatus": cfprApGmetaHolderFsmStatus,
       "cfprApGmetaHolderFsmTry": cfprApGmetaHolderFsmTry,
       "cfprApGmetaHolderInventoryStatus": cfprApGmetaHolderInventoryStatus,
       "cfprApGmetaHolderPollInterval": cfprApGmetaHolderPollInterval,
       "cfprApGmetaHolderProvider": cfprApGmetaHolderProvider,
       "cfprApGmetaHolderFsmTable": cfprApGmetaHolderFsmTable,
       "cfprApGmetaHolderFsmEntry": cfprApGmetaHolderFsmEntry,
       "cfprApGmetaHolderFsmInstanceId": cfprApGmetaHolderFsmInstanceId,
       "cfprApGmetaHolderFsmDn": cfprApGmetaHolderFsmDn,
       "cfprApGmetaHolderFsmRn": cfprApGmetaHolderFsmRn,
       "cfprApGmetaHolderFsmCompletionTime": cfprApGmetaHolderFsmCompletionTime,
       "cfprApGmetaHolderFsmCurrentFsm": cfprApGmetaHolderFsmCurrentFsm,
       "cfprApGmetaHolderFsmDescrData": cfprApGmetaHolderFsmDescrData,
       "cfprApGmetaHolderFsmFsmStatus": cfprApGmetaHolderFsmFsmStatus,
       "cfprApGmetaHolderFsmProgress": cfprApGmetaHolderFsmProgress,
       "cfprApGmetaHolderFsmRmtErrCode": cfprApGmetaHolderFsmRmtErrCode,
       "cfprApGmetaHolderFsmRmtErrDescr": cfprApGmetaHolderFsmRmtErrDescr,
       "cfprApGmetaHolderFsmRmtRslt": cfprApGmetaHolderFsmRmtRslt,
       "cfprApGmetaHolderFsmStageTable": cfprApGmetaHolderFsmStageTable,
       "cfprApGmetaHolderFsmStageEntry": cfprApGmetaHolderFsmStageEntry,
       "cfprApGmetaHolderFsmStageInstanceId": cfprApGmetaHolderFsmStageInstanceId,
       "cfprApGmetaHolderFsmStageDn": cfprApGmetaHolderFsmStageDn,
       "cfprApGmetaHolderFsmStageRn": cfprApGmetaHolderFsmStageRn,
       "cfprApGmetaHolderFsmStageDescrData": cfprApGmetaHolderFsmStageDescrData,
       "cfprApGmetaHolderFsmStageLastUpdateTime": cfprApGmetaHolderFsmStageLastUpdateTime,
       "cfprApGmetaHolderFsmStageName": cfprApGmetaHolderFsmStageName,
       "cfprApGmetaHolderFsmStageOrder": cfprApGmetaHolderFsmStageOrder,
       "cfprApGmetaHolderFsmStageRetry": cfprApGmetaHolderFsmStageRetry,
       "cfprApGmetaHolderFsmStageStageStatus": cfprApGmetaHolderFsmStageStageStatus,
       "cfprApGmetaHolderFsmTaskTable": cfprApGmetaHolderFsmTaskTable,
       "cfprApGmetaHolderFsmTaskEntry": cfprApGmetaHolderFsmTaskEntry,
       "cfprApGmetaHolderFsmTaskInstanceId": cfprApGmetaHolderFsmTaskInstanceId,
       "cfprApGmetaHolderFsmTaskDn": cfprApGmetaHolderFsmTaskDn,
       "cfprApGmetaHolderFsmTaskRn": cfprApGmetaHolderFsmTaskRn,
       "cfprApGmetaHolderFsmTaskCompletion": cfprApGmetaHolderFsmTaskCompletion,
       "cfprApGmetaHolderFsmTaskFlags": cfprApGmetaHolderFsmTaskFlags,
       "cfprApGmetaHolderFsmTaskItem": cfprApGmetaHolderFsmTaskItem,
       "cfprApGmetaHolderFsmTaskSeqId": cfprApGmetaHolderFsmTaskSeqId,
       "cfprApGmetaPolicyMapElementTable": cfprApGmetaPolicyMapElementTable,
       "cfprApGmetaPolicyMapElementEntry": cfprApGmetaPolicyMapElementEntry,
       "cfprApGmetaPolicyMapElementInstanceId": cfprApGmetaPolicyMapElementInstanceId,
       "cfprApGmetaPolicyMapElementDn": cfprApGmetaPolicyMapElementDn,
       "cfprApGmetaPolicyMapElementRn": cfprApGmetaPolicyMapElementRn,
       "cfprApGmetaPolicyMapElementName": cfprApGmetaPolicyMapElementName,
       "cfprApGmetaPolicyMapHolderTable": cfprApGmetaPolicyMapHolderTable,
       "cfprApGmetaPolicyMapHolderEntry": cfprApGmetaPolicyMapHolderEntry,
       "cfprApGmetaPolicyMapHolderInstanceId": cfprApGmetaPolicyMapHolderInstanceId,
       "cfprApGmetaPolicyMapHolderDn": cfprApGmetaPolicyMapHolderDn,
       "cfprApGmetaPolicyMapHolderRn": cfprApGmetaPolicyMapHolderRn,
       "cfprApGmetaPropTable": cfprApGmetaPropTable,
       "cfprApGmetaPropEntry": cfprApGmetaPropEntry,
       "cfprApGmetaPropInstanceId": cfprApGmetaPropInstanceId,
       "cfprApGmetaPropDn": cfprApGmetaPropDn,
       "cfprApGmetaPropRn": cfprApGmetaPropRn,
       "cfprApGmetaPropName": cfprApGmetaPropName,
       "cfprApGmetaPropOrder": cfprApGmetaPropOrder,
       "cfprApGmetaPropPropId": cfprApGmetaPropPropId}
)
