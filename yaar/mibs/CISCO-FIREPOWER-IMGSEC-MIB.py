# SNMP MIB module (CISCO-FIREPOWER-IMGSEC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-IMGSEC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:25:35 2026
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

(CfprImgsecKeyType,
 CfprPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprImgsecKeyType",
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

cfprImgsecObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38)
)
if mibBuilder.loadTexts:
    cfprImgsecObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprImgsecObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprImgsecObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprImgsecObjects.setDescription("MIB representation of the Cisco Firepower IMGSEC management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprImgsecKeyTable_Object = MibTable
cfprImgsecKeyTable = _CfprImgsecKeyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 1)
)
if mibBuilder.loadTexts:
    cfprImgsecKeyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecKeyTable.setDescription("Cisco Firepower imgsec:Key managed object table")
_CfprImgsecKeyEntry_Object = MibTableRow
cfprImgsecKeyEntry = _CfprImgsecKeyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 1, 1)
)
cfprImgsecKeyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IMGSEC-MIB", "cfprImgsecKeyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprImgsecKeyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecKeyEntry.setDescription("Entry for the cfprImgsecKeyTable table.")
_CfprImgsecKeyInstanceId_Type = CfprManagedObjectId
_CfprImgsecKeyInstanceId_Object = MibTableColumn
cfprImgsecKeyInstanceId = _CfprImgsecKeyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 1, 1, 1),
    _CfprImgsecKeyInstanceId_Type()
)
cfprImgsecKeyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprImgsecKeyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecKeyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprImgsecKeyDn_Type = CfprManagedObjectDn
_CfprImgsecKeyDn_Object = MibTableColumn
cfprImgsecKeyDn = _CfprImgsecKeyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 1, 1, 2),
    _CfprImgsecKeyDn_Type()
)
cfprImgsecKeyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecKeyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecKeyDn.setDescription("Cisco Firepower imgsec:Key:dn managed object property")
_CfprImgsecKeyRn_Type = SnmpAdminString
_CfprImgsecKeyRn_Object = MibTableColumn
cfprImgsecKeyRn = _CfprImgsecKeyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 1, 1, 3),
    _CfprImgsecKeyRn_Type()
)
cfprImgsecKeyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecKeyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecKeyRn.setDescription("Cisco Firepower imgsec:Key:rn managed object property")
_CfprImgsecKeyType_Type = CfprImgsecKeyType
_CfprImgsecKeyType_Object = MibTableColumn
cfprImgsecKeyType = _CfprImgsecKeyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 1, 1, 4),
    _CfprImgsecKeyType_Type()
)
cfprImgsecKeyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecKeyType.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecKeyType.setDescription("Cisco Firepower imgsec:Key:type managed object property")
_CfprImgsecKeyValue_Type = SnmpAdminString
_CfprImgsecKeyValue_Object = MibTableColumn
cfprImgsecKeyValue = _CfprImgsecKeyValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 1, 1, 5),
    _CfprImgsecKeyValue_Type()
)
cfprImgsecKeyValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecKeyValue.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecKeyValue.setDescription("Cisco Firepower imgsec:Key:value managed object property")
_CfprImgsecPolicyTable_Object = MibTable
cfprImgsecPolicyTable = _CfprImgsecPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2)
)
if mibBuilder.loadTexts:
    cfprImgsecPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyTable.setDescription("Cisco Firepower imgsec:Policy managed object table")
_CfprImgsecPolicyEntry_Object = MibTableRow
cfprImgsecPolicyEntry = _CfprImgsecPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2, 1)
)
cfprImgsecPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-IMGSEC-MIB", "cfprImgsecPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprImgsecPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyEntry.setDescription("Entry for the cfprImgsecPolicyTable table.")
_CfprImgsecPolicyInstanceId_Type = CfprManagedObjectId
_CfprImgsecPolicyInstanceId_Object = MibTableColumn
cfprImgsecPolicyInstanceId = _CfprImgsecPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2, 1, 1),
    _CfprImgsecPolicyInstanceId_Type()
)
cfprImgsecPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprImgsecPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprImgsecPolicyDn_Type = CfprManagedObjectDn
_CfprImgsecPolicyDn_Object = MibTableColumn
cfprImgsecPolicyDn = _CfprImgsecPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2, 1, 2),
    _CfprImgsecPolicyDn_Type()
)
cfprImgsecPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyDn.setDescription("Cisco Firepower imgsec:Policy:dn managed object property")
_CfprImgsecPolicyRn_Type = SnmpAdminString
_CfprImgsecPolicyRn_Object = MibTableColumn
cfprImgsecPolicyRn = _CfprImgsecPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2, 1, 3),
    _CfprImgsecPolicyRn_Type()
)
cfprImgsecPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyRn.setDescription("Cisco Firepower imgsec:Policy:rn managed object property")
_CfprImgsecPolicyDescr_Type = SnmpAdminString
_CfprImgsecPolicyDescr_Object = MibTableColumn
cfprImgsecPolicyDescr = _CfprImgsecPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2, 1, 4),
    _CfprImgsecPolicyDescr_Type()
)
cfprImgsecPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyDescr.setDescription("Cisco Firepower imgsec:Policy:descr managed object property")
_CfprImgsecPolicyIntId_Type = SnmpAdminString
_CfprImgsecPolicyIntId_Object = MibTableColumn
cfprImgsecPolicyIntId = _CfprImgsecPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2, 1, 5),
    _CfprImgsecPolicyIntId_Type()
)
cfprImgsecPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyIntId.setDescription("Cisco Firepower imgsec:Policy:intId managed object property")
_CfprImgsecPolicyName_Type = SnmpAdminString
_CfprImgsecPolicyName_Object = MibTableColumn
cfprImgsecPolicyName = _CfprImgsecPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2, 1, 6),
    _CfprImgsecPolicyName_Type()
)
cfprImgsecPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyName.setDescription("Cisco Firepower imgsec:Policy:name managed object property")
_CfprImgsecPolicyPolicyLevel_Type = Gauge32
_CfprImgsecPolicyPolicyLevel_Object = MibTableColumn
cfprImgsecPolicyPolicyLevel = _CfprImgsecPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2, 1, 7),
    _CfprImgsecPolicyPolicyLevel_Type()
)
cfprImgsecPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyPolicyLevel.setDescription("Cisco Firepower imgsec:Policy:policyLevel managed object property")
_CfprImgsecPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprImgsecPolicyPolicyOwner_Object = MibTableColumn
cfprImgsecPolicyPolicyOwner = _CfprImgsecPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 38, 2, 1, 8),
    _CfprImgsecPolicyPolicyOwner_Type()
)
cfprImgsecPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprImgsecPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprImgsecPolicyPolicyOwner.setDescription("Cisco Firepower imgsec:Policy:policyOwner managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-IMGSEC-MIB",
    **{"cfprImgsecObjects": cfprImgsecObjects,
       "cfprImgsecKeyTable": cfprImgsecKeyTable,
       "cfprImgsecKeyEntry": cfprImgsecKeyEntry,
       "cfprImgsecKeyInstanceId": cfprImgsecKeyInstanceId,
       "cfprImgsecKeyDn": cfprImgsecKeyDn,
       "cfprImgsecKeyRn": cfprImgsecKeyRn,
       "cfprImgsecKeyType": cfprImgsecKeyType,
       "cfprImgsecKeyValue": cfprImgsecKeyValue,
       "cfprImgsecPolicyTable": cfprImgsecPolicyTable,
       "cfprImgsecPolicyEntry": cfprImgsecPolicyEntry,
       "cfprImgsecPolicyInstanceId": cfprImgsecPolicyInstanceId,
       "cfprImgsecPolicyDn": cfprImgsecPolicyDn,
       "cfprImgsecPolicyRn": cfprImgsecPolicyRn,
       "cfprImgsecPolicyDescr": cfprImgsecPolicyDescr,
       "cfprImgsecPolicyIntId": cfprImgsecPolicyIntId,
       "cfprImgsecPolicyName": cfprImgsecPolicyName,
       "cfprImgsecPolicyPolicyLevel": cfprImgsecPolicyPolicyLevel,
       "cfprImgsecPolicyPolicyOwner": cfprImgsecPolicyPolicyOwner}
)
