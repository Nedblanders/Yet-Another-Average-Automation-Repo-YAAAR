# SNMP MIB module (CISCO-FIREPOWER-AP-VERSION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-VERSION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:23:11 2026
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

cfprApVersionObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81)
)
if mibBuilder.loadTexts:
    cfprApVersionObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApVersionObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApVersionObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApVersionObjects.setDescription("MIB representation of the Cisco Firepower VERSION management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApVersionApplicationTable_Object = MibTable
cfprApVersionApplicationTable = _CfprApVersionApplicationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 1)
)
if mibBuilder.loadTexts:
    cfprApVersionApplicationTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionApplicationTable.setDescription("Cisco Firepower version:Application managed object table")
_CfprApVersionApplicationEntry_Object = MibTableRow
cfprApVersionApplicationEntry = _CfprApVersionApplicationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 1, 1)
)
cfprApVersionApplicationEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-VERSION-MIB", "cfprApVersionApplicationInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApVersionApplicationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionApplicationEntry.setDescription("Entry for the cfprApVersionApplicationTable table.")
_CfprApVersionApplicationInstanceId_Type = CfprApManagedObjectId
_CfprApVersionApplicationInstanceId_Object = MibTableColumn
cfprApVersionApplicationInstanceId = _CfprApVersionApplicationInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 1, 1, 1),
    _CfprApVersionApplicationInstanceId_Type()
)
cfprApVersionApplicationInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApVersionApplicationInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionApplicationInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApVersionApplicationDn_Type = CfprApManagedObjectDn
_CfprApVersionApplicationDn_Object = MibTableColumn
cfprApVersionApplicationDn = _CfprApVersionApplicationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 1, 1, 2),
    _CfprApVersionApplicationDn_Type()
)
cfprApVersionApplicationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApVersionApplicationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionApplicationDn.setDescription("Cisco Firepower version:Application:dn managed object property")
_CfprApVersionApplicationRn_Type = SnmpAdminString
_CfprApVersionApplicationRn_Object = MibTableColumn
cfprApVersionApplicationRn = _CfprApVersionApplicationRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 1, 1, 3),
    _CfprApVersionApplicationRn_Type()
)
cfprApVersionApplicationRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApVersionApplicationRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionApplicationRn.setDescription("Cisco Firepower version:Application:rn managed object property")
_CfprApVersionApplicationDetail_Type = SnmpAdminString
_CfprApVersionApplicationDetail_Object = MibTableColumn
cfprApVersionApplicationDetail = _CfprApVersionApplicationDetail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 1, 1, 4),
    _CfprApVersionApplicationDetail_Type()
)
cfprApVersionApplicationDetail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApVersionApplicationDetail.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionApplicationDetail.setDescription("Cisco Firepower version:Application:detail managed object property")
_CfprApVersionApplicationTime_Type = SnmpAdminString
_CfprApVersionApplicationTime_Object = MibTableColumn
cfprApVersionApplicationTime = _CfprApVersionApplicationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 1, 1, 5),
    _CfprApVersionApplicationTime_Type()
)
cfprApVersionApplicationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApVersionApplicationTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionApplicationTime.setDescription("Cisco Firepower version:Application:time managed object property")
_CfprApVersionApplicationVersion_Type = SnmpAdminString
_CfprApVersionApplicationVersion_Object = MibTableColumn
cfprApVersionApplicationVersion = _CfprApVersionApplicationVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 1, 1, 6),
    _CfprApVersionApplicationVersion_Type()
)
cfprApVersionApplicationVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApVersionApplicationVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionApplicationVersion.setDescription("Cisco Firepower version:Application:version managed object property")
_CfprApVersionEpTable_Object = MibTable
cfprApVersionEpTable = _CfprApVersionEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 2)
)
if mibBuilder.loadTexts:
    cfprApVersionEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionEpTable.setDescription("Cisco Firepower version:Ep managed object table")
_CfprApVersionEpEntry_Object = MibTableRow
cfprApVersionEpEntry = _CfprApVersionEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 2, 1)
)
cfprApVersionEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-VERSION-MIB", "cfprApVersionEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApVersionEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionEpEntry.setDescription("Entry for the cfprApVersionEpTable table.")
_CfprApVersionEpInstanceId_Type = CfprApManagedObjectId
_CfprApVersionEpInstanceId_Object = MibTableColumn
cfprApVersionEpInstanceId = _CfprApVersionEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 2, 1, 1),
    _CfprApVersionEpInstanceId_Type()
)
cfprApVersionEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApVersionEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApVersionEpDn_Type = CfprApManagedObjectDn
_CfprApVersionEpDn_Object = MibTableColumn
cfprApVersionEpDn = _CfprApVersionEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 2, 1, 2),
    _CfprApVersionEpDn_Type()
)
cfprApVersionEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApVersionEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionEpDn.setDescription("Cisco Firepower version:Ep:dn managed object property")
_CfprApVersionEpRn_Type = SnmpAdminString
_CfprApVersionEpRn_Object = MibTableColumn
cfprApVersionEpRn = _CfprApVersionEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 81, 2, 1, 3),
    _CfprApVersionEpRn_Type()
)
cfprApVersionEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApVersionEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApVersionEpRn.setDescription("Cisco Firepower version:Ep:rn managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-VERSION-MIB",
    **{"cfprApVersionObjects": cfprApVersionObjects,
       "cfprApVersionApplicationTable": cfprApVersionApplicationTable,
       "cfprApVersionApplicationEntry": cfprApVersionApplicationEntry,
       "cfprApVersionApplicationInstanceId": cfprApVersionApplicationInstanceId,
       "cfprApVersionApplicationDn": cfprApVersionApplicationDn,
       "cfprApVersionApplicationRn": cfprApVersionApplicationRn,
       "cfprApVersionApplicationDetail": cfprApVersionApplicationDetail,
       "cfprApVersionApplicationTime": cfprApVersionApplicationTime,
       "cfprApVersionApplicationVersion": cfprApVersionApplicationVersion,
       "cfprApVersionEpTable": cfprApVersionEpTable,
       "cfprApVersionEpEntry": cfprApVersionEpEntry,
       "cfprApVersionEpInstanceId": cfprApVersionEpInstanceId,
       "cfprApVersionEpDn": cfprApVersionEpDn,
       "cfprApVersionEpRn": cfprApVersionEpRn}
)
