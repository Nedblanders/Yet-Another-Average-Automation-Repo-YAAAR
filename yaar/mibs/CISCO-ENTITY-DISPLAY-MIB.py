# SNMP MIB module (CISCO-ENTITY-DISPLAY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-DISPLAY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:18 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoEntityDisplayMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 344)
)
if mibBuilder.loadTexts:
    ciscoEntityDisplayMIB.setRevisions(
        ("2009-10-05 00:00",
         "2003-03-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEntityDisplayMIB.setLastUpdated("200910050000Z")
if mibBuilder.loadTexts:
    ciscoEntityDisplayMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityDisplayMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-displaymib@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityDisplayMIB.setDescription("This MIB module provides information about the status of display devices such as Light Emitting Diodes (LEDs) and alphanumeric displays present on the physical entities contained by the managed system.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CDisplayType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("led", 1),
          ("alphanumeric", 2))
    )

    if mibBuilder.loadTexts:
        description = "An integer value that indicates the type of display device."


class CDisplayColor(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("white", 2),
          ("red", 3),
          ("green", 4),
          ("yellow", 5),
          ("amber", 6),
          ("blue", 7),
          ("greenAndAmber", 8))
    )

    if mibBuilder.loadTexts:
        description = "An integer value that describes the color of the display. 'greenAndAmber' - Indicates that the display color toggles between green and amber."


class CDisplayState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("off", 2),
          ("on", 3),
          ("blinking", 4))
    )

    if mibBuilder.loadTexts:
        description = "An integer value that describes the state of the display."


# MIB Managed Objects in the order of their OIDs

_CiscoEntityDisplayMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEntityDisplayMIBObjects = _CiscoEntityDisplayMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1)
)
_CeDisplayTable_Object = MibTable
ceDisplayTable = _CeDisplayTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 1)
)
if mibBuilder.loadTexts:
    ceDisplayTable.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayTable.setDescription("This table provides information about the display devices on the physical entities in the managed system and their current display status.")
_CeDisplayEntry_Object = MibTableRow
ceDisplayEntry = _CeDisplayEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 1, 1)
)
ceDisplayEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-DISPLAY-MIB", "ceDisplayIndex"),
)
if mibBuilder.loadTexts:
    ceDisplayEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayEntry.setDescription("An entry in the ceDisplayTable that provides information about an LED or an alphanumeric display in the system including its current display status.")


class _CeDisplayIndex_Type(Unsigned32):
    """Custom type ceDisplayIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CeDisplayIndex_Type.__name__ = "Unsigned32"
_CeDisplayIndex_Object = MibTableColumn
ceDisplayIndex = _CeDisplayIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 1, 1, 1),
    _CeDisplayIndex_Type()
)
ceDisplayIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceDisplayIndex.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayIndex.setDescription("An arbitrary index that uniquely identifies an LED or an alphanumeric display on the physical entity identified by entPhysicalIndex.")
_CeDisplayType_Type = CDisplayType
_CeDisplayType_Object = MibTableColumn
ceDisplayType = _CeDisplayType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 1, 1, 2),
    _CeDisplayType_Type()
)
ceDisplayType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceDisplayType.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayType.setDescription("This object indicates the type of display described in this entry. i.e. whether it is an LED display or an alphanumeric display.")
_CeDisplayName_Type = SnmpAdminString
_CeDisplayName_Object = MibTableColumn
ceDisplayName = _CeDisplayName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 1, 1, 3),
    _CeDisplayName_Type()
)
ceDisplayName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceDisplayName.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayName.setDescription("This object provides a human-readable string which is the name for the display device specified in this entry.")
_CeDisplayState_Type = CDisplayState
_CeDisplayState_Object = MibTableColumn
ceDisplayState = _CeDisplayState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 1, 1, 4),
    _CeDisplayState_Type()
)
ceDisplayState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceDisplayState.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayState.setDescription("This object indicates the current display state for the display specified in this entry.")
_CeDisplayColor_Type = CDisplayColor
_CeDisplayColor_Object = MibTableColumn
ceDisplayColor = _CeDisplayColor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 1, 1, 5),
    _CeDisplayColor_Type()
)
ceDisplayColor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceDisplayColor.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayColor.setDescription("This object indicates the color currently seen on the display specified in this entry. If the display specified by this entry is an alphanumeric display, i.e. ceDisplayType is of type 'alphanumeric' then, color may not apply and the agent may choose to indicate this by setting this object to 'unknown'.")
_CeDisplayText_Type = SnmpAdminString
_CeDisplayText_Object = MibTableColumn
ceDisplayText = _CeDisplayText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 1, 1, 6),
    _CeDisplayText_Type()
)
ceDisplayText.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceDisplayText.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayText.setDescription("This object provides a human-readable string which is the text currently displayed in the alphanumeric display specified in this entry. If the display specified by this entry is an LED, i.e. ceDisplayType is of type 'led' then, this object would be an empty string.")
_CeDisplayBeaconTable_Object = MibTable
ceDisplayBeaconTable = _CeDisplayBeaconTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 2)
)
if mibBuilder.loadTexts:
    ceDisplayBeaconTable.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayBeaconTable.setDescription("This table provides functionality to manage beacon display devices in the managed system.")
_CeDisplayBeaconEntry_Object = MibTableRow
ceDisplayBeaconEntry = _CeDisplayBeaconEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 2, 1)
)
ceDisplayBeaconEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-DISPLAY-MIB", "ceDisplayIndex"),
)
if mibBuilder.loadTexts:
    ceDisplayBeaconEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayBeaconEntry.setDescription("An entry containing management information of beacon functionality of a particular beacon display device. Only those display devices, as specified by entPhysicalIndex in ENTITY-MIB, that support beacon functionality will be populated in this table.")
_CeDisplayBeaconEnabled_Type = TruthValue
_CeDisplayBeaconEnabled_Object = MibTableColumn
ceDisplayBeaconEnabled = _CeDisplayBeaconEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 1, 2, 1, 1),
    _CeDisplayBeaconEnabled_Type()
)
ceDisplayBeaconEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceDisplayBeaconEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayBeaconEnabled.setDescription("This object specifies if the beacon functionality is administratively enabled for this display device. 'true' - beacon functionality is administratively enabled 'false' - beacon functionality is administratively disabled.")
_CeDisplayMIBConformance_ObjectIdentity = ObjectIdentity
ceDisplayMIBConformance = _CeDisplayMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 2)
)
_CeDisplayMIBCompliances_ObjectIdentity = ObjectIdentity
ceDisplayMIBCompliances = _CeDisplayMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 2, 1)
)
_CeDisplayMIBGroups_ObjectIdentity = ObjectIdentity
ceDisplayMIBGroups = _CeDisplayMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 2, 2)
)

# Managed Objects groups

ceDisplayGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 2, 2, 1)
)
ceDisplayGroup.setObjects(
      *(("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayType"),
        ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayName"),
        ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayState"))
)
if mibBuilder.loadTexts:
    ceDisplayGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayGroup.setDescription("A collection of managed objects that provide information about a display in the system including its current state.")

ceDisplayLEDGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 2, 2, 2)
)
ceDisplayLEDGroup.setObjects(
    ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayColor")
)
if mibBuilder.loadTexts:
    ceDisplayLEDGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayLEDGroup.setDescription("A collection of objects relevant to LED display.")

ceDisplayAlphaNumericGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 2, 2, 3)
)
ceDisplayAlphaNumericGroup.setObjects(
    ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayText")
)
if mibBuilder.loadTexts:
    ceDisplayAlphaNumericGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayAlphaNumericGroup.setDescription("A collection of objects relevant to alphanumeric display.")

ceDisplayBeaconGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 2, 2, 4)
)
ceDisplayBeaconGroup.setObjects(
    ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayBeaconEnabled")
)
if mibBuilder.loadTexts:
    ceDisplayBeaconGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceDisplayBeaconGroup.setDescription("A collection of objects relevant to beacon functionality.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ceDisplayMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 2, 1, 1)
)
ceDisplayMIBCompliance.setObjects(
      *(("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayGroup"),
        ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayLEDGroup"),
        ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayAlphaNumericGroup"))
)
if mibBuilder.loadTexts:
    ceDisplayMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ceDisplayMIBCompliance.setDescription("The compliance statement for entities that implement the CISCO-ENTITY-DISPLAY-MIB. This compliance statement is deprecated and superceded by ceDisplayMIBCompliance2.")

ceDisplayMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 344, 2, 1, 2)
)
ceDisplayMIBCompliance2.setObjects(
      *(("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayGroup"),
        ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayLEDGroup"),
        ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayAlphaNumericGroup"),
        ("CISCO-ENTITY-DISPLAY-MIB", "ceDisplayBeaconGroup"))
)
if mibBuilder.loadTexts:
    ceDisplayMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceDisplayMIBCompliance2.setDescription("The compliance statement for entities that implement the CISCO-ENTITY-DISPLAY-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-DISPLAY-MIB",
    **{"CDisplayType": CDisplayType,
       "CDisplayColor": CDisplayColor,
       "CDisplayState": CDisplayState,
       "ciscoEntityDisplayMIB": ciscoEntityDisplayMIB,
       "ciscoEntityDisplayMIBObjects": ciscoEntityDisplayMIBObjects,
       "ceDisplayTable": ceDisplayTable,
       "ceDisplayEntry": ceDisplayEntry,
       "ceDisplayIndex": ceDisplayIndex,
       "ceDisplayType": ceDisplayType,
       "ceDisplayName": ceDisplayName,
       "ceDisplayState": ceDisplayState,
       "ceDisplayColor": ceDisplayColor,
       "ceDisplayText": ceDisplayText,
       "ceDisplayBeaconTable": ceDisplayBeaconTable,
       "ceDisplayBeaconEntry": ceDisplayBeaconEntry,
       "ceDisplayBeaconEnabled": ceDisplayBeaconEnabled,
       "ceDisplayMIBConformance": ceDisplayMIBConformance,
       "ceDisplayMIBCompliances": ceDisplayMIBCompliances,
       "ceDisplayMIBCompliance": ceDisplayMIBCompliance,
       "ceDisplayMIBCompliance2": ceDisplayMIBCompliance2,
       "ceDisplayMIBGroups": ceDisplayMIBGroups,
       "ceDisplayGroup": ceDisplayGroup,
       "ceDisplayLEDGroup": ceDisplayLEDGroup,
       "ceDisplayAlphaNumericGroup": ceDisplayAlphaNumericGroup,
       "ceDisplayBeaconGroup": ceDisplayBeaconGroup}
)
