# SNMP MIB module (CISCO-FIREPOWER-IMGPROV-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-IMGPROV-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:25:31 2026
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

(CfprPolicyPolicyOwner,) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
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

cfprImgprovObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37)
)
if mibBuilder.loadTexts:
    cfprImgprovObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprImgprovObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprImgprovObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprImgprovObjects.setDescription("MIB representation of the Cisco Firepower IMGPROV management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprImgprovPolicyTable_Object = MibTable
cfprImgprovPolicyTable = _CfprImgprovPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1)
)
if mibBuilder.loadTexts:
    cfprImgprovPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyTable.setDescription("Cisco Firepower imgprov:Policy managed object table")
_CfprImgprovPolicyEntry_Object = MibTableRow
cfprImgprovPolicyEntry = _CfprImgprovPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1, 1)
)
cfprImgprovPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IMGPROV-MIB", "cfprImgprovPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprImgprovPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyEntry.setDescription("Entry for the cfprImgprovPolicyTable table.")
_CfprImgprovPolicyInstanceId_Type = CfprManagedObjectId
_CfprImgprovPolicyInstanceId_Object = MibTableColumn
cfprImgprovPolicyInstanceId = _CfprImgprovPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1, 1, 1),
    _CfprImgprovPolicyInstanceId_Type()
)
cfprImgprovPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprImgprovPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprImgprovPolicyDn_Type = CfprManagedObjectDn
_CfprImgprovPolicyDn_Object = MibTableColumn
cfprImgprovPolicyDn = _CfprImgprovPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1, 1, 2),
    _CfprImgprovPolicyDn_Type()
)
cfprImgprovPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyDn.setDescription("Cisco Firepower imgprov:Policy:dn managed object property")
_CfprImgprovPolicyRn_Type = SnmpAdminString
_CfprImgprovPolicyRn_Object = MibTableColumn
cfprImgprovPolicyRn = _CfprImgprovPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1, 1, 3),
    _CfprImgprovPolicyRn_Type()
)
cfprImgprovPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyRn.setDescription("Cisco Firepower imgprov:Policy:rn managed object property")
_CfprImgprovPolicyDescr_Type = SnmpAdminString
_CfprImgprovPolicyDescr_Object = MibTableColumn
cfprImgprovPolicyDescr = _CfprImgprovPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1, 1, 4),
    _CfprImgprovPolicyDescr_Type()
)
cfprImgprovPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyDescr.setDescription("Cisco Firepower imgprov:Policy:descr managed object property")
_CfprImgprovPolicyIntId_Type = SnmpAdminString
_CfprImgprovPolicyIntId_Object = MibTableColumn
cfprImgprovPolicyIntId = _CfprImgprovPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1, 1, 5),
    _CfprImgprovPolicyIntId_Type()
)
cfprImgprovPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyIntId.setDescription("Cisco Firepower imgprov:Policy:intId managed object property")
_CfprImgprovPolicyName_Type = SnmpAdminString
_CfprImgprovPolicyName_Object = MibTableColumn
cfprImgprovPolicyName = _CfprImgprovPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1, 1, 6),
    _CfprImgprovPolicyName_Type()
)
cfprImgprovPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyName.setDescription("Cisco Firepower imgprov:Policy:name managed object property")
_CfprImgprovPolicyPolicyLevel_Type = Gauge32
_CfprImgprovPolicyPolicyLevel_Object = MibTableColumn
cfprImgprovPolicyPolicyLevel = _CfprImgprovPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1, 1, 7),
    _CfprImgprovPolicyPolicyLevel_Type()
)
cfprImgprovPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyPolicyLevel.setDescription("Cisco Firepower imgprov:Policy:policyLevel managed object property")
_CfprImgprovPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprImgprovPolicyPolicyOwner_Object = MibTableColumn
cfprImgprovPolicyPolicyOwner = _CfprImgprovPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 1, 1, 8),
    _CfprImgprovPolicyPolicyOwner_Type()
)
cfprImgprovPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovPolicyPolicyOwner.setDescription("Cisco Firepower imgprov:Policy:policyOwner managed object property")
_CfprImgprovTargetTable_Object = MibTable
cfprImgprovTargetTable = _CfprImgprovTargetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 2)
)
if mibBuilder.loadTexts:
    cfprImgprovTargetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovTargetTable.setDescription("Cisco Firepower imgprov:Target managed object table")
_CfprImgprovTargetEntry_Object = MibTableRow
cfprImgprovTargetEntry = _CfprImgprovTargetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 2, 1)
)
cfprImgprovTargetEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IMGPROV-MIB", "cfprImgprovTargetInstanceId"),
)
if mibBuilder.loadTexts:
    cfprImgprovTargetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovTargetEntry.setDescription("Entry for the cfprImgprovTargetTable table.")
_CfprImgprovTargetInstanceId_Type = CfprManagedObjectId
_CfprImgprovTargetInstanceId_Object = MibTableColumn
cfprImgprovTargetInstanceId = _CfprImgprovTargetInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 2, 1, 1),
    _CfprImgprovTargetInstanceId_Type()
)
cfprImgprovTargetInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprImgprovTargetInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovTargetInstanceId.setDescription("Instance identifier of the managed object.")
_CfprImgprovTargetDn_Type = CfprManagedObjectDn
_CfprImgprovTargetDn_Object = MibTableColumn
cfprImgprovTargetDn = _CfprImgprovTargetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 2, 1, 2),
    _CfprImgprovTargetDn_Type()
)
cfprImgprovTargetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovTargetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovTargetDn.setDescription("Cisco Firepower imgprov:Target:dn managed object property")
_CfprImgprovTargetRn_Type = SnmpAdminString
_CfprImgprovTargetRn_Object = MibTableColumn
cfprImgprovTargetRn = _CfprImgprovTargetRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 2, 1, 3),
    _CfprImgprovTargetRn_Type()
)
cfprImgprovTargetRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovTargetRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovTargetRn.setDescription("Cisco Firepower imgprov:Target:rn managed object property")
_CfprImgprovTargetName_Type = SnmpAdminString
_CfprImgprovTargetName_Object = MibTableColumn
cfprImgprovTargetName = _CfprImgprovTargetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 37, 2, 1, 4),
    _CfprImgprovTargetName_Type()
)
cfprImgprovTargetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgprovTargetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgprovTargetName.setDescription("Cisco Firepower imgprov:Target:name managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-IMGPROV-MIB",
    **{"cfprImgprovObjects": cfprImgprovObjects,
       "cfprImgprovPolicyTable": cfprImgprovPolicyTable,
       "cfprImgprovPolicyEntry": cfprImgprovPolicyEntry,
       "cfprImgprovPolicyInstanceId": cfprImgprovPolicyInstanceId,
       "cfprImgprovPolicyDn": cfprImgprovPolicyDn,
       "cfprImgprovPolicyRn": cfprImgprovPolicyRn,
       "cfprImgprovPolicyDescr": cfprImgprovPolicyDescr,
       "cfprImgprovPolicyIntId": cfprImgprovPolicyIntId,
       "cfprImgprovPolicyName": cfprImgprovPolicyName,
       "cfprImgprovPolicyPolicyLevel": cfprImgprovPolicyPolicyLevel,
       "cfprImgprovPolicyPolicyOwner": cfprImgprovPolicyPolicyOwner,
       "cfprImgprovTargetTable": cfprImgprovTargetTable,
       "cfprImgprovTargetEntry": cfprImgprovTargetEntry,
       "cfprImgprovTargetInstanceId": cfprImgprovTargetInstanceId,
       "cfprImgprovTargetDn": cfprImgprovTargetDn,
       "cfprImgprovTargetRn": cfprImgprovTargetRn,
       "cfprImgprovTargetName": cfprImgprovTargetName}
)
