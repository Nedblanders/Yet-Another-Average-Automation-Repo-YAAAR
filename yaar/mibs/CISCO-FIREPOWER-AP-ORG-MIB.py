# SNMP MIB module (CISCO-FIREPOWER-AP-ORG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-ORG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:21:58 2026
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

(CfprApOrgLevel,
 CfprApOrgSrcMask) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApOrgLevel",
    "CfprApOrgSrcMask")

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

cfprApOrgObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58)
)
if mibBuilder.loadTexts:
    cfprApOrgObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApOrgObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApOrgObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApOrgObjects.setDescription("MIB representation of the Cisco Firepower ORG management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApOrgOrgTable_Object = MibTable
cfprApOrgOrgTable = _CfprApOrgOrgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1)
)
if mibBuilder.loadTexts:
    cfprApOrgOrgTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgTable.setDescription("Cisco Firepower org:Org managed object table")
_CfprApOrgOrgEntry_Object = MibTableRow
cfprApOrgOrgEntry = _CfprApOrgOrgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1, 1)
)
cfprApOrgOrgEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-ORG-MIB", "cfprApOrgOrgInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApOrgOrgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgEntry.setDescription("Entry for the cfprApOrgOrgTable table.")
_CfprApOrgOrgInstanceId_Type = CfprApManagedObjectId
_CfprApOrgOrgInstanceId_Object = MibTableColumn
cfprApOrgOrgInstanceId = _CfprApOrgOrgInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1, 1, 1),
    _CfprApOrgOrgInstanceId_Type()
)
cfprApOrgOrgInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApOrgOrgInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApOrgOrgDn_Type = CfprApManagedObjectDn
_CfprApOrgOrgDn_Object = MibTableColumn
cfprApOrgOrgDn = _CfprApOrgOrgDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1, 1, 2),
    _CfprApOrgOrgDn_Type()
)
cfprApOrgOrgDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgOrgDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgDn.setDescription("Cisco Firepower org:Org:dn managed object property")
_CfprApOrgOrgRn_Type = SnmpAdminString
_CfprApOrgOrgRn_Object = MibTableColumn
cfprApOrgOrgRn = _CfprApOrgOrgRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1, 1, 3),
    _CfprApOrgOrgRn_Type()
)
cfprApOrgOrgRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgOrgRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgRn.setDescription("Cisco Firepower org:Org:rn managed object property")
_CfprApOrgOrgDescr_Type = SnmpAdminString
_CfprApOrgOrgDescr_Object = MibTableColumn
cfprApOrgOrgDescr = _CfprApOrgOrgDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1, 1, 4),
    _CfprApOrgOrgDescr_Type()
)
cfprApOrgOrgDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgOrgDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgDescr.setDescription("Cisco Firepower org:Org:descr managed object property")
_CfprApOrgOrgFltAggr_Type = Unsigned64
_CfprApOrgOrgFltAggr_Object = MibTableColumn
cfprApOrgOrgFltAggr = _CfprApOrgOrgFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1, 1, 5),
    _CfprApOrgOrgFltAggr_Type()
)
cfprApOrgOrgFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgOrgFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgFltAggr.setDescription("Cisco Firepower org:Org:fltAggr managed object property")
_CfprApOrgOrgLevel_Type = CfprApOrgLevel
_CfprApOrgOrgLevel_Object = MibTableColumn
cfprApOrgOrgLevel = _CfprApOrgOrgLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1, 1, 6),
    _CfprApOrgOrgLevel_Type()
)
cfprApOrgOrgLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgOrgLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgLevel.setDescription("Cisco Firepower org:Org:level managed object property")
_CfprApOrgOrgName_Type = SnmpAdminString
_CfprApOrgOrgName_Object = MibTableColumn
cfprApOrgOrgName = _CfprApOrgOrgName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1, 1, 7),
    _CfprApOrgOrgName_Type()
)
cfprApOrgOrgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgOrgName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgName.setDescription("Cisco Firepower org:Org:name managed object property")
_CfprApOrgOrgPermAccess_Type = TruthValue
_CfprApOrgOrgPermAccess_Object = MibTableColumn
cfprApOrgOrgPermAccess = _CfprApOrgOrgPermAccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 1, 1, 8),
    _CfprApOrgOrgPermAccess_Type()
)
cfprApOrgOrgPermAccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgOrgPermAccess.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgOrgPermAccess.setDescription("Cisco Firepower org:Org:permAccess managed object property")
_CfprApOrgSourceMaskTable_Object = MibTable
cfprApOrgSourceMaskTable = _CfprApOrgSourceMaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 2)
)
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskTable.setDescription("Cisco Firepower org:SourceMask managed object table")
_CfprApOrgSourceMaskEntry_Object = MibTableRow
cfprApOrgSourceMaskEntry = _CfprApOrgSourceMaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 2, 1)
)
cfprApOrgSourceMaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-ORG-MIB", "cfprApOrgSourceMaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskEntry.setDescription("Entry for the cfprApOrgSourceMaskTable table.")
_CfprApOrgSourceMaskInstanceId_Type = CfprApManagedObjectId
_CfprApOrgSourceMaskInstanceId_Object = MibTableColumn
cfprApOrgSourceMaskInstanceId = _CfprApOrgSourceMaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 2, 1, 1),
    _CfprApOrgSourceMaskInstanceId_Type()
)
cfprApOrgSourceMaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApOrgSourceMaskDn_Type = CfprApManagedObjectDn
_CfprApOrgSourceMaskDn_Object = MibTableColumn
cfprApOrgSourceMaskDn = _CfprApOrgSourceMaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 2, 1, 2),
    _CfprApOrgSourceMaskDn_Type()
)
cfprApOrgSourceMaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskDn.setDescription("Cisco Firepower org:SourceMask:dn managed object property")
_CfprApOrgSourceMaskRn_Type = SnmpAdminString
_CfprApOrgSourceMaskRn_Object = MibTableColumn
cfprApOrgSourceMaskRn = _CfprApOrgSourceMaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 2, 1, 3),
    _CfprApOrgSourceMaskRn_Type()
)
cfprApOrgSourceMaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskRn.setDescription("Cisco Firepower org:SourceMask:rn managed object property")
_CfprApOrgSourceMaskMask_Type = CfprApOrgSrcMask
_CfprApOrgSourceMaskMask_Object = MibTableColumn
cfprApOrgSourceMaskMask = _CfprApOrgSourceMaskMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 58, 2, 1, 4),
    _CfprApOrgSourceMaskMask_Type()
)
cfprApOrgSourceMaskMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskMask.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOrgSourceMaskMask.setDescription("Cisco Firepower org:SourceMask:mask managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-ORG-MIB",
    **{"cfprApOrgObjects": cfprApOrgObjects,
       "cfprApOrgOrgTable": cfprApOrgOrgTable,
       "cfprApOrgOrgEntry": cfprApOrgOrgEntry,
       "cfprApOrgOrgInstanceId": cfprApOrgOrgInstanceId,
       "cfprApOrgOrgDn": cfprApOrgOrgDn,
       "cfprApOrgOrgRn": cfprApOrgOrgRn,
       "cfprApOrgOrgDescr": cfprApOrgOrgDescr,
       "cfprApOrgOrgFltAggr": cfprApOrgOrgFltAggr,
       "cfprApOrgOrgLevel": cfprApOrgOrgLevel,
       "cfprApOrgOrgName": cfprApOrgOrgName,
       "cfprApOrgOrgPermAccess": cfprApOrgOrgPermAccess,
       "cfprApOrgSourceMaskTable": cfprApOrgSourceMaskTable,
       "cfprApOrgSourceMaskEntry": cfprApOrgSourceMaskEntry,
       "cfprApOrgSourceMaskInstanceId": cfprApOrgSourceMaskInstanceId,
       "cfprApOrgSourceMaskDn": cfprApOrgSourceMaskDn,
       "cfprApOrgSourceMaskRn": cfprApOrgSourceMaskRn,
       "cfprApOrgSourceMaskMask": cfprApOrgSourceMaskMask}
)
