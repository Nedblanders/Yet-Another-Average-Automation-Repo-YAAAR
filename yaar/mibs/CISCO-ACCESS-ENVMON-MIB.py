# SNMP MIB module (CISCO-ACCESS-ENVMON-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ACCESS-ENVMON-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:12 2026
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

(ciscoEnvMonSupplyStatusEntry,
 ciscoEnvMonTemperatureState,
 ciscoEnvMonTemperatureStatusDescr,
 ciscoEnvMonVoltageState,
 ciscoEnvMonVoltageStatusDescr) = mibBuilder.importSymbols(
    "CISCO-ENVMON-MIB",
    "ciscoEnvMonSupplyStatusEntry",
    "ciscoEnvMonTemperatureState",
    "ciscoEnvMonTemperatureStatusDescr",
    "ciscoEnvMonVoltageState",
    "ciscoEnvMonVoltageStatusDescr")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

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

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoAccessEnvMonMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 61)
)
if mibBuilder.loadTexts:
    ciscoAccessEnvMonMIB.setRevisions(
        ("1998-08-05 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAccessEnvMonMIB.setLastUpdated("9808050000Z")
if mibBuilder.loadTexts:
    ciscoAccessEnvMonMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAccessEnvMonMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoAccessEnvMonMIB.setDescription("The MIB module to describe the additional status of the Environmental Monitor on those Cisco Access devices which support one. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CaemObjects_ObjectIdentity = ObjectIdentity
caemObjects = _CaemObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 1)
)
_CaemSupplyStatusTable_Object = MibTable
caemSupplyStatusTable = _CaemSupplyStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 1, 1)
)
if mibBuilder.loadTexts:
    caemSupplyStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    caemSupplyStatusTable.setDescription("The table contains the additional power supply information that are not covered in the ciscoEnvMonSupplyStatusTable of CISCO-ENVMON-MIB. ")
_CaemSupplyStatusEntry_Object = MibTableRow
caemSupplyStatusEntry = _CaemSupplyStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 1, 1, 1)
)
if mibBuilder.loadTexts:
    caemSupplyStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    caemSupplyStatusEntry.setDescription("Additional information about the failure component or location in the power Supply beyond that provided by Cisco Environmental Monitor MIB's ciscoEnvMonSupplyStatusEntry. ")


class _CaemSupplyFailedComponent_Type(Integer32):
    """Custom type caemSupplyFailedComponent based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("inputVoltage", 2),
          ("dcOutputVoltage", 3),
          ("thermal", 4),
          ("multiple", 5),
          ("fan", 6),
          ("overvoltage", 7))
    )


_CaemSupplyFailedComponent_Type.__name__ = "Integer32"
_CaemSupplyFailedComponent_Object = MibTableColumn
caemSupplyFailedComponent = _CaemSupplyFailedComponent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 1, 1, 1, 1),
    _CaemSupplyFailedComponent_Type()
)
caemSupplyFailedComponent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caemSupplyFailedComponent.setStatus("current")
if mibBuilder.loadTexts:
    caemSupplyFailedComponent.setDescription("The failure component of the power supply being instrumented. none - No failure. inputVoltage - Input power lost in one of the power supplies dcOutputVoltage - DC output voltage lost in one of the power supplies thermal - Power supply thermal failure. multiple - Multiple failures. fan - Fan failure overvoltage - Over voltage. ")
_CaemMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
caemMIBNotificationPrefix = _CaemMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 2)
)
_CaemMIBNotifications_ObjectIdentity = ObjectIdentity
caemMIBNotifications = _CaemMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 2, 0)
)
_CaemConformance_ObjectIdentity = ObjectIdentity
caemConformance = _CaemConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 3)
)
_CaemCompliances_ObjectIdentity = ObjectIdentity
caemCompliances = _CaemCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 3, 1)
)
_CaemGroups_ObjectIdentity = ObjectIdentity
caemGroups = _CaemGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 3, 2)
)
ciscoEnvMonSupplyStatusEntry.registerAugmentions(
    ("CISCO-ACCESS-ENVMON-MIB",
     "caemSupplyStatusEntry")
)
caemSupplyStatusEntry.setIndexNames(*ciscoEnvMonSupplyStatusEntry.getIndexNames())

# Managed Objects groups

caemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 3, 2, 1)
)
caemGroup.setObjects(
    ("CISCO-ACCESS-ENVMON-MIB", "caemSupplyFailedComponent")
)
if mibBuilder.loadTexts:
    caemGroup.setStatus("current")
if mibBuilder.loadTexts:
    caemGroup.setDescription("A collection of objects providing the additional Environmental Monitor information beyond that provided by Cisco Environmental Monitor MIB. ")


# Notification objects

caemTemperatureNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 2, 0, 1)
)
caemTemperatureNotification.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureState"))
)
if mibBuilder.loadTexts:
    caemTemperatureNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caemTemperatureNotification.setDescription("A caemTemperatureNotification is sent if the over temperature condition is detected in the managed system. This is a replacement for the ciscoEnvMonTemperatureNotification trap because the information 'ciscoEnvMonTemperatureStatusValue' required by the trap is not available in the managed system. ")

caemVoltageNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 2, 0, 2)
)
caemVoltageNotification.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageState"))
)
if mibBuilder.loadTexts:
    caemVoltageNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caemVoltageNotification.setDescription("A caemVoltageNotification is sent if the over voltage condition is detected and ciscoEnvMonVoltageState is not set to 'notPresent' in the managed system. This is a replacement for the ciscoEnvMonVoltageNotification trap because the information 'ciscoEnvMonVoltageStatusValue' required by the trap is not available in the managed system. ")


# Notifications groups


# Agent capabilities


# Module compliance

caemCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 61, 3, 1, 1)
)
caemCompliance.setObjects(
    ("CISCO-ACCESS-ENVMON-MIB", "caemGroup")
)
if mibBuilder.loadTexts:
    caemCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caemCompliance.setDescription("The compliance statement for entities which implement the Cisco Environmental Monitor Supplemental MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ACCESS-ENVMON-MIB",
    **{"ciscoAccessEnvMonMIB": ciscoAccessEnvMonMIB,
       "caemObjects": caemObjects,
       "caemSupplyStatusTable": caemSupplyStatusTable,
       "caemSupplyStatusEntry": caemSupplyStatusEntry,
       "caemSupplyFailedComponent": caemSupplyFailedComponent,
       "caemMIBNotificationPrefix": caemMIBNotificationPrefix,
       "caemMIBNotifications": caemMIBNotifications,
       "caemTemperatureNotification": caemTemperatureNotification,
       "caemVoltageNotification": caemVoltageNotification,
       "caemConformance": caemConformance,
       "caemCompliances": caemCompliances,
       "caemCompliance": caemCompliance,
       "caemGroups": caemGroups,
       "caemGroup": caemGroup}
)
