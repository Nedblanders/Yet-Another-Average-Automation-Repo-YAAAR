# SNMP MIB module (CISCO-FIREPOWER-ORG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-ORG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:26:58 2026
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

(CfprOrgLevel,
 CfprOrgSrcMask) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprOrgLevel",
    "CfprOrgSrcMask")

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

cfprOrgObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58)
)
if mibBuilder.loadTexts:
    cfprOrgObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprOrgObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprOrgObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprOrgObjects.setDescription("MIB representation of the Cisco Firepower ORG management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprOrgOrgTable_Object = MibTable
cfprOrgOrgTable = _CfprOrgOrgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1)
)
if mibBuilder.loadTexts:
    cfprOrgOrgTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgTable.setDescription("Cisco Firepower org:Org managed object table")
_CfprOrgOrgEntry_Object = MibTableRow
cfprOrgOrgEntry = _CfprOrgOrgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1, 1)
)
cfprOrgOrgEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-ORG-MIB", "cfprOrgOrgInstanceId"),
)
if mibBuilder.loadTexts:
    cfprOrgOrgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgEntry.setDescription("Entry for the cfprOrgOrgTable table.")
_CfprOrgOrgInstanceId_Type = CfprManagedObjectId
_CfprOrgOrgInstanceId_Object = MibTableColumn
cfprOrgOrgInstanceId = _CfprOrgOrgInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1, 1, 1),
    _CfprOrgOrgInstanceId_Type()
)
cfprOrgOrgInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprOrgOrgInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgInstanceId.setDescription("Instance identifier of the managed object.")
_CfprOrgOrgDn_Type = CfprManagedObjectDn
_CfprOrgOrgDn_Object = MibTableColumn
cfprOrgOrgDn = _CfprOrgOrgDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1, 1, 2),
    _CfprOrgOrgDn_Type()
)
cfprOrgOrgDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgOrgDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgDn.setDescription("Cisco Firepower org:Org:dn managed object property")
_CfprOrgOrgRn_Type = SnmpAdminString
_CfprOrgOrgRn_Object = MibTableColumn
cfprOrgOrgRn = _CfprOrgOrgRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1, 1, 3),
    _CfprOrgOrgRn_Type()
)
cfprOrgOrgRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgOrgRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgRn.setDescription("Cisco Firepower org:Org:rn managed object property")
_CfprOrgOrgDescr_Type = SnmpAdminString
_CfprOrgOrgDescr_Object = MibTableColumn
cfprOrgOrgDescr = _CfprOrgOrgDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1, 1, 4),
    _CfprOrgOrgDescr_Type()
)
cfprOrgOrgDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgOrgDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgDescr.setDescription("Cisco Firepower org:Org:descr managed object property")
_CfprOrgOrgFltAggr_Type = Unsigned64
_CfprOrgOrgFltAggr_Object = MibTableColumn
cfprOrgOrgFltAggr = _CfprOrgOrgFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1, 1, 5),
    _CfprOrgOrgFltAggr_Type()
)
cfprOrgOrgFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgOrgFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgFltAggr.setDescription("Cisco Firepower org:Org:fltAggr managed object property")
_CfprOrgOrgLevel_Type = CfprOrgLevel
_CfprOrgOrgLevel_Object = MibTableColumn
cfprOrgOrgLevel = _CfprOrgOrgLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1, 1, 6),
    _CfprOrgOrgLevel_Type()
)
cfprOrgOrgLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgOrgLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgLevel.setDescription("Cisco Firepower org:Org:level managed object property")
_CfprOrgOrgName_Type = SnmpAdminString
_CfprOrgOrgName_Object = MibTableColumn
cfprOrgOrgName = _CfprOrgOrgName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1, 1, 7),
    _CfprOrgOrgName_Type()
)
cfprOrgOrgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgOrgName.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgName.setDescription("Cisco Firepower org:Org:name managed object property")
_CfprOrgOrgPermAccess_Type = TruthValue
_CfprOrgOrgPermAccess_Object = MibTableColumn
cfprOrgOrgPermAccess = _CfprOrgOrgPermAccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 1, 1, 8),
    _CfprOrgOrgPermAccess_Type()
)
cfprOrgOrgPermAccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgOrgPermAccess.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgOrgPermAccess.setDescription("Cisco Firepower org:Org:permAccess managed object property")
_CfprOrgSourceMaskTable_Object = MibTable
cfprOrgSourceMaskTable = _CfprOrgSourceMaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 2)
)
if mibBuilder.loadTexts:
    cfprOrgSourceMaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskTable.setDescription("Cisco Firepower org:SourceMask managed object table")
_CfprOrgSourceMaskEntry_Object = MibTableRow
cfprOrgSourceMaskEntry = _CfprOrgSourceMaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 2, 1)
)
cfprOrgSourceMaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-ORG-MIB", "cfprOrgSourceMaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprOrgSourceMaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskEntry.setDescription("Entry for the cfprOrgSourceMaskTable table.")
_CfprOrgSourceMaskInstanceId_Type = CfprManagedObjectId
_CfprOrgSourceMaskInstanceId_Object = MibTableColumn
cfprOrgSourceMaskInstanceId = _CfprOrgSourceMaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 2, 1, 1),
    _CfprOrgSourceMaskInstanceId_Type()
)
cfprOrgSourceMaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprOrgSourceMaskDn_Type = CfprManagedObjectDn
_CfprOrgSourceMaskDn_Object = MibTableColumn
cfprOrgSourceMaskDn = _CfprOrgSourceMaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 2, 1, 2),
    _CfprOrgSourceMaskDn_Type()
)
cfprOrgSourceMaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskDn.setDescription("Cisco Firepower org:SourceMask:dn managed object property")
_CfprOrgSourceMaskRn_Type = SnmpAdminString
_CfprOrgSourceMaskRn_Object = MibTableColumn
cfprOrgSourceMaskRn = _CfprOrgSourceMaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 2, 1, 3),
    _CfprOrgSourceMaskRn_Type()
)
cfprOrgSourceMaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskRn.setDescription("Cisco Firepower org:SourceMask:rn managed object property")
_CfprOrgSourceMaskMask_Type = CfprOrgSrcMask
_CfprOrgSourceMaskMask_Object = MibTableColumn
cfprOrgSourceMaskMask = _CfprOrgSourceMaskMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 58, 2, 1, 4),
    _CfprOrgSourceMaskMask_Type()
)
cfprOrgSourceMaskMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskMask.setStatus("current")
if mibBuilder.loadTexts:
    cfprOrgSourceMaskMask.setDescription("Cisco Firepower org:SourceMask:mask managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-ORG-MIB",
    **{"cfprOrgObjects": cfprOrgObjects,
       "cfprOrgOrgTable": cfprOrgOrgTable,
       "cfprOrgOrgEntry": cfprOrgOrgEntry,
       "cfprOrgOrgInstanceId": cfprOrgOrgInstanceId,
       "cfprOrgOrgDn": cfprOrgOrgDn,
       "cfprOrgOrgRn": cfprOrgOrgRn,
       "cfprOrgOrgDescr": cfprOrgOrgDescr,
       "cfprOrgOrgFltAggr": cfprOrgOrgFltAggr,
       "cfprOrgOrgLevel": cfprOrgOrgLevel,
       "cfprOrgOrgName": cfprOrgOrgName,
       "cfprOrgOrgPermAccess": cfprOrgOrgPermAccess,
       "cfprOrgSourceMaskTable": cfprOrgSourceMaskTable,
       "cfprOrgSourceMaskEntry": cfprOrgSourceMaskEntry,
       "cfprOrgSourceMaskInstanceId": cfprOrgSourceMaskInstanceId,
       "cfprOrgSourceMaskDn": cfprOrgSourceMaskDn,
       "cfprOrgSourceMaskRn": cfprOrgSourceMaskRn,
       "cfprOrgSourceMaskMask": cfprOrgSourceMaskMask}
)
