# SNMP MIB module (CISCO-FIREPOWER-HOSTIMG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-HOSTIMG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:25:22 2026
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

(CfprHostimgComposition,
 CfprHostimgDistribution,
 CfprHostimgImgType,
 CfprHostimgType,
 CfprPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprHostimgComposition",
    "CfprHostimgDistribution",
    "CfprHostimgImgType",
    "CfprHostimgType",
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

cfprHostimgObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35)
)
if mibBuilder.loadTexts:
    cfprHostimgObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprHostimgObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprHostimgObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprHostimgObjects.setDescription("MIB representation of the Cisco Firepower HOSTIMG management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprHostimgPolicyTable_Object = MibTable
cfprHostimgPolicyTable = _CfprHostimgPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1)
)
if mibBuilder.loadTexts:
    cfprHostimgPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyTable.setDescription("Cisco Firepower hostimg:Policy managed object table")
_CfprHostimgPolicyEntry_Object = MibTableRow
cfprHostimgPolicyEntry = _CfprHostimgPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1)
)
cfprHostimgPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-HOSTIMG-MIB", "cfprHostimgPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprHostimgPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyEntry.setDescription("Entry for the cfprHostimgPolicyTable table.")
_CfprHostimgPolicyInstanceId_Type = CfprManagedObjectId
_CfprHostimgPolicyInstanceId_Object = MibTableColumn
cfprHostimgPolicyInstanceId = _CfprHostimgPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 1),
    _CfprHostimgPolicyInstanceId_Type()
)
cfprHostimgPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprHostimgPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprHostimgPolicyDn_Type = CfprManagedObjectDn
_CfprHostimgPolicyDn_Object = MibTableColumn
cfprHostimgPolicyDn = _CfprHostimgPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 2),
    _CfprHostimgPolicyDn_Type()
)
cfprHostimgPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyDn.setDescription("Cisco Firepower hostimg:Policy:dn managed object property")
_CfprHostimgPolicyRn_Type = SnmpAdminString
_CfprHostimgPolicyRn_Object = MibTableColumn
cfprHostimgPolicyRn = _CfprHostimgPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 3),
    _CfprHostimgPolicyRn_Type()
)
cfprHostimgPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyRn.setDescription("Cisco Firepower hostimg:Policy:rn managed object property")
_CfprHostimgPolicyComp_Type = CfprHostimgComposition
_CfprHostimgPolicyComp_Object = MibTableColumn
cfprHostimgPolicyComp = _CfprHostimgPolicyComp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 4),
    _CfprHostimgPolicyComp_Type()
)
cfprHostimgPolicyComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyComp.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyComp.setDescription("Cisco Firepower hostimg:Policy:comp managed object property")
_CfprHostimgPolicyConf_Type = SnmpAdminString
_CfprHostimgPolicyConf_Object = MibTableColumn
cfprHostimgPolicyConf = _CfprHostimgPolicyConf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 5),
    _CfprHostimgPolicyConf_Type()
)
cfprHostimgPolicyConf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyConf.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyConf.setDescription("Cisco Firepower hostimg:Policy:conf managed object property")
_CfprHostimgPolicyDescr_Type = SnmpAdminString
_CfprHostimgPolicyDescr_Object = MibTableColumn
cfprHostimgPolicyDescr = _CfprHostimgPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 6),
    _CfprHostimgPolicyDescr_Type()
)
cfprHostimgPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyDescr.setDescription("Cisco Firepower hostimg:Policy:descr managed object property")
_CfprHostimgPolicyDistro_Type = CfprHostimgDistribution
_CfprHostimgPolicyDistro_Object = MibTableColumn
cfprHostimgPolicyDistro = _CfprHostimgPolicyDistro_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 7),
    _CfprHostimgPolicyDistro_Type()
)
cfprHostimgPolicyDistro.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyDistro.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyDistro.setDescription("Cisco Firepower hostimg:Policy:distro managed object property")
_CfprHostimgPolicyIntId_Type = SnmpAdminString
_CfprHostimgPolicyIntId_Object = MibTableColumn
cfprHostimgPolicyIntId = _CfprHostimgPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 8),
    _CfprHostimgPolicyIntId_Type()
)
cfprHostimgPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyIntId.setDescription("Cisco Firepower hostimg:Policy:intId managed object property")
_CfprHostimgPolicyName_Type = SnmpAdminString
_CfprHostimgPolicyName_Object = MibTableColumn
cfprHostimgPolicyName = _CfprHostimgPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 9),
    _CfprHostimgPolicyName_Type()
)
cfprHostimgPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyName.setDescription("Cisco Firepower hostimg:Policy:name managed object property")
_CfprHostimgPolicyPolicyLevel_Type = Gauge32
_CfprHostimgPolicyPolicyLevel_Object = MibTableColumn
cfprHostimgPolicyPolicyLevel = _CfprHostimgPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 10),
    _CfprHostimgPolicyPolicyLevel_Type()
)
cfprHostimgPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyPolicyLevel.setDescription("Cisco Firepower hostimg:Policy:policyLevel managed object property")
_CfprHostimgPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprHostimgPolicyPolicyOwner_Object = MibTableColumn
cfprHostimgPolicyPolicyOwner = _CfprHostimgPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 11),
    _CfprHostimgPolicyPolicyOwner_Type()
)
cfprHostimgPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyPolicyOwner.setDescription("Cisco Firepower hostimg:Policy:policyOwner managed object property")
_CfprHostimgPolicyType_Type = CfprHostimgImgType
_CfprHostimgPolicyType_Object = MibTableColumn
cfprHostimgPolicyType = _CfprHostimgPolicyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 1, 1, 12),
    _CfprHostimgPolicyType_Type()
)
cfprHostimgPolicyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgPolicyType.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgPolicyType.setDescription("Cisco Firepower hostimg:Policy:type managed object property")
_CfprHostimgTargetTable_Object = MibTable
cfprHostimgTargetTable = _CfprHostimgTargetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 2)
)
if mibBuilder.loadTexts:
    cfprHostimgTargetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgTargetTable.setDescription("Cisco Firepower hostimg:Target managed object table")
_CfprHostimgTargetEntry_Object = MibTableRow
cfprHostimgTargetEntry = _CfprHostimgTargetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 2, 1)
)
cfprHostimgTargetEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-HOSTIMG-MIB", "cfprHostimgTargetInstanceId"),
)
if mibBuilder.loadTexts:
    cfprHostimgTargetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgTargetEntry.setDescription("Entry for the cfprHostimgTargetTable table.")
_CfprHostimgTargetInstanceId_Type = CfprManagedObjectId
_CfprHostimgTargetInstanceId_Object = MibTableColumn
cfprHostimgTargetInstanceId = _CfprHostimgTargetInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 2, 1, 1),
    _CfprHostimgTargetInstanceId_Type()
)
cfprHostimgTargetInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprHostimgTargetInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgTargetInstanceId.setDescription("Instance identifier of the managed object.")
_CfprHostimgTargetDn_Type = CfprManagedObjectDn
_CfprHostimgTargetDn_Object = MibTableColumn
cfprHostimgTargetDn = _CfprHostimgTargetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 2, 1, 2),
    _CfprHostimgTargetDn_Type()
)
cfprHostimgTargetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgTargetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgTargetDn.setDescription("Cisco Firepower hostimg:Target:dn managed object property")
_CfprHostimgTargetRn_Type = SnmpAdminString
_CfprHostimgTargetRn_Object = MibTableColumn
cfprHostimgTargetRn = _CfprHostimgTargetRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 2, 1, 3),
    _CfprHostimgTargetRn_Type()
)
cfprHostimgTargetRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgTargetRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgTargetRn.setDescription("Cisco Firepower hostimg:Target:rn managed object property")
_CfprHostimgTargetName_Type = SnmpAdminString
_CfprHostimgTargetName_Object = MibTableColumn
cfprHostimgTargetName = _CfprHostimgTargetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 2, 1, 4),
    _CfprHostimgTargetName_Type()
)
cfprHostimgTargetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgTargetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgTargetName.setDescription("Cisco Firepower hostimg:Target:name managed object property")
_CfprHostimgTargetOrder_Type = Gauge32
_CfprHostimgTargetOrder_Object = MibTableColumn
cfprHostimgTargetOrder = _CfprHostimgTargetOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 2, 1, 5),
    _CfprHostimgTargetOrder_Type()
)
cfprHostimgTargetOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgTargetOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgTargetOrder.setDescription("Cisco Firepower hostimg:Target:order managed object property")
_CfprHostimgTargetType_Type = CfprHostimgType
_CfprHostimgTargetType_Object = MibTableColumn
cfprHostimgTargetType = _CfprHostimgTargetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 2, 1, 6),
    _CfprHostimgTargetType_Type()
)
cfprHostimgTargetType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgTargetType.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgTargetType.setDescription("Cisco Firepower hostimg:Target:type managed object property")
_CfprHostimgTargetUri_Type = SnmpAdminString
_CfprHostimgTargetUri_Object = MibTableColumn
cfprHostimgTargetUri = _CfprHostimgTargetUri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 35, 2, 1, 7),
    _CfprHostimgTargetUri_Type()
)
cfprHostimgTargetUri.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprHostimgTargetUri.setStatus("current")
if mibBuilder.loadTexts:
    cfprHostimgTargetUri.setDescription("Cisco Firepower hostimg:Target:uri managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-HOSTIMG-MIB",
    **{"cfprHostimgObjects": cfprHostimgObjects,
       "cfprHostimgPolicyTable": cfprHostimgPolicyTable,
       "cfprHostimgPolicyEntry": cfprHostimgPolicyEntry,
       "cfprHostimgPolicyInstanceId": cfprHostimgPolicyInstanceId,
       "cfprHostimgPolicyDn": cfprHostimgPolicyDn,
       "cfprHostimgPolicyRn": cfprHostimgPolicyRn,
       "cfprHostimgPolicyComp": cfprHostimgPolicyComp,
       "cfprHostimgPolicyConf": cfprHostimgPolicyConf,
       "cfprHostimgPolicyDescr": cfprHostimgPolicyDescr,
       "cfprHostimgPolicyDistro": cfprHostimgPolicyDistro,
       "cfprHostimgPolicyIntId": cfprHostimgPolicyIntId,
       "cfprHostimgPolicyName": cfprHostimgPolicyName,
       "cfprHostimgPolicyPolicyLevel": cfprHostimgPolicyPolicyLevel,
       "cfprHostimgPolicyPolicyOwner": cfprHostimgPolicyPolicyOwner,
       "cfprHostimgPolicyType": cfprHostimgPolicyType,
       "cfprHostimgTargetTable": cfprHostimgTargetTable,
       "cfprHostimgTargetEntry": cfprHostimgTargetEntry,
       "cfprHostimgTargetInstanceId": cfprHostimgTargetInstanceId,
       "cfprHostimgTargetDn": cfprHostimgTargetDn,
       "cfprHostimgTargetRn": cfprHostimgTargetRn,
       "cfprHostimgTargetName": cfprHostimgTargetName,
       "cfprHostimgTargetOrder": cfprHostimgTargetOrder,
       "cfprHostimgTargetType": cfprHostimgTargetType,
       "cfprHostimgTargetUri": cfprHostimgTargetUri}
)
