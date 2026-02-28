# SNMP MIB module (CISCO-FIREPOWER-AP-NWCTRL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-NWCTRL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:21:50 2026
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

(CfprApNwctrlAdminState,
 CfprApNwctrlLinkFailAction,
 CfprApNwctrlRegistrationMode,
 CfprApPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApNwctrlAdminState",
    "CfprApNwctrlLinkFailAction",
    "CfprApNwctrlRegistrationMode",
    "CfprApPolicyPolicyOwner")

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

cfprApNwctrlObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56)
)
if mibBuilder.loadTexts:
    cfprApNwctrlObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApNwctrlObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApNwctrlObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApNwctrlObjects.setDescription("MIB representation of the Cisco Firepower NWCTRL management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApNwctrlDefinitionTable_Object = MibTable
cfprApNwctrlDefinitionTable = _CfprApNwctrlDefinitionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1)
)
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionTable.setDescription("Cisco Firepower nwctrl:Definition managed object table")
_CfprApNwctrlDefinitionEntry_Object = MibTableRow
cfprApNwctrlDefinitionEntry = _CfprApNwctrlDefinitionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1)
)
cfprApNwctrlDefinitionEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-NWCTRL-MIB", "cfprApNwctrlDefinitionInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionEntry.setDescription("Entry for the cfprApNwctrlDefinitionTable table.")
_CfprApNwctrlDefinitionInstanceId_Type = CfprApManagedObjectId
_CfprApNwctrlDefinitionInstanceId_Object = MibTableColumn
cfprApNwctrlDefinitionInstanceId = _CfprApNwctrlDefinitionInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 1),
    _CfprApNwctrlDefinitionInstanceId_Type()
)
cfprApNwctrlDefinitionInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApNwctrlDefinitionDn_Type = CfprApManagedObjectDn
_CfprApNwctrlDefinitionDn_Object = MibTableColumn
cfprApNwctrlDefinitionDn = _CfprApNwctrlDefinitionDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 2),
    _CfprApNwctrlDefinitionDn_Type()
)
cfprApNwctrlDefinitionDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionDn.setDescription("Cisco Firepower nwctrl:Definition:dn managed object property")
_CfprApNwctrlDefinitionRn_Type = SnmpAdminString
_CfprApNwctrlDefinitionRn_Object = MibTableColumn
cfprApNwctrlDefinitionRn = _CfprApNwctrlDefinitionRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 3),
    _CfprApNwctrlDefinitionRn_Type()
)
cfprApNwctrlDefinitionRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionRn.setDescription("Cisco Firepower nwctrl:Definition:rn managed object property")
_CfprApNwctrlDefinitionCdp_Type = CfprApNwctrlAdminState
_CfprApNwctrlDefinitionCdp_Object = MibTableColumn
cfprApNwctrlDefinitionCdp = _CfprApNwctrlDefinitionCdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 4),
    _CfprApNwctrlDefinitionCdp_Type()
)
cfprApNwctrlDefinitionCdp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionCdp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionCdp.setDescription("Cisco Firepower nwctrl:Definition:cdp managed object property")
_CfprApNwctrlDefinitionDescr_Type = SnmpAdminString
_CfprApNwctrlDefinitionDescr_Object = MibTableColumn
cfprApNwctrlDefinitionDescr = _CfprApNwctrlDefinitionDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 5),
    _CfprApNwctrlDefinitionDescr_Type()
)
cfprApNwctrlDefinitionDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionDescr.setDescription("Cisco Firepower nwctrl:Definition:descr managed object property")
_CfprApNwctrlDefinitionIntId_Type = SnmpAdminString
_CfprApNwctrlDefinitionIntId_Object = MibTableColumn
cfprApNwctrlDefinitionIntId = _CfprApNwctrlDefinitionIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 6),
    _CfprApNwctrlDefinitionIntId_Type()
)
cfprApNwctrlDefinitionIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionIntId.setDescription("Cisco Firepower nwctrl:Definition:intId managed object property")
_CfprApNwctrlDefinitionMacRegisterMode_Type = CfprApNwctrlRegistrationMode
_CfprApNwctrlDefinitionMacRegisterMode_Object = MibTableColumn
cfprApNwctrlDefinitionMacRegisterMode = _CfprApNwctrlDefinitionMacRegisterMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 7),
    _CfprApNwctrlDefinitionMacRegisterMode_Type()
)
cfprApNwctrlDefinitionMacRegisterMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionMacRegisterMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionMacRegisterMode.setDescription("Cisco Firepower nwctrl:Definition:macRegisterMode managed object property")
_CfprApNwctrlDefinitionName_Type = SnmpAdminString
_CfprApNwctrlDefinitionName_Object = MibTableColumn
cfprApNwctrlDefinitionName = _CfprApNwctrlDefinitionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 8),
    _CfprApNwctrlDefinitionName_Type()
)
cfprApNwctrlDefinitionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionName.setDescription("Cisco Firepower nwctrl:Definition:name managed object property")
_CfprApNwctrlDefinitionPolicyLevel_Type = Gauge32
_CfprApNwctrlDefinitionPolicyLevel_Object = MibTableColumn
cfprApNwctrlDefinitionPolicyLevel = _CfprApNwctrlDefinitionPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 9),
    _CfprApNwctrlDefinitionPolicyLevel_Type()
)
cfprApNwctrlDefinitionPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionPolicyLevel.setDescription("Cisco Firepower nwctrl:Definition:policyLevel managed object property")
_CfprApNwctrlDefinitionPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApNwctrlDefinitionPolicyOwner_Object = MibTableColumn
cfprApNwctrlDefinitionPolicyOwner = _CfprApNwctrlDefinitionPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 10),
    _CfprApNwctrlDefinitionPolicyOwner_Type()
)
cfprApNwctrlDefinitionPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionPolicyOwner.setDescription("Cisco Firepower nwctrl:Definition:policyOwner managed object property")
_CfprApNwctrlDefinitionUplinkFailAction_Type = CfprApNwctrlLinkFailAction
_CfprApNwctrlDefinitionUplinkFailAction_Object = MibTableColumn
cfprApNwctrlDefinitionUplinkFailAction = _CfprApNwctrlDefinitionUplinkFailAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 56, 1, 1, 11),
    _CfprApNwctrlDefinitionUplinkFailAction_Type()
)
cfprApNwctrlDefinitionUplinkFailAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionUplinkFailAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprApNwctrlDefinitionUplinkFailAction.setDescription("Cisco Firepower nwctrl:Definition:uplinkFailAction managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-NWCTRL-MIB",
    **{"cfprApNwctrlObjects": cfprApNwctrlObjects,
       "cfprApNwctrlDefinitionTable": cfprApNwctrlDefinitionTable,
       "cfprApNwctrlDefinitionEntry": cfprApNwctrlDefinitionEntry,
       "cfprApNwctrlDefinitionInstanceId": cfprApNwctrlDefinitionInstanceId,
       "cfprApNwctrlDefinitionDn": cfprApNwctrlDefinitionDn,
       "cfprApNwctrlDefinitionRn": cfprApNwctrlDefinitionRn,
       "cfprApNwctrlDefinitionCdp": cfprApNwctrlDefinitionCdp,
       "cfprApNwctrlDefinitionDescr": cfprApNwctrlDefinitionDescr,
       "cfprApNwctrlDefinitionIntId": cfprApNwctrlDefinitionIntId,
       "cfprApNwctrlDefinitionMacRegisterMode": cfprApNwctrlDefinitionMacRegisterMode,
       "cfprApNwctrlDefinitionName": cfprApNwctrlDefinitionName,
       "cfprApNwctrlDefinitionPolicyLevel": cfprApNwctrlDefinitionPolicyLevel,
       "cfprApNwctrlDefinitionPolicyOwner": cfprApNwctrlDefinitionPolicyOwner,
       "cfprApNwctrlDefinitionUplinkFailAction": cfprApNwctrlDefinitionUplinkFailAction}
)
