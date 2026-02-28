# SNMP MIB module (CISCO-MGX82XX-ENVMON-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX82XX-ENVMON-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:41 2026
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

(basisAsm,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "basisAsm")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoMgx82xxEnvmonMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 70)
)
if mibBuilder.loadTexts:
    ciscoMgx82xxEnvmonMIB.setRevisions(
        ("2003-04-17 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMgx82xxEnvmonMIB.setLastUpdated("200304170000Z")
if mibBuilder.loadTexts:
    ciscoMgx82xxEnvmonMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMgx82xxEnvmonMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMgx82xxEnvmonMIB.setDescription("The MIB module to describe the status of the Environmental Monitoring devices in MGX82xx products.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AsmAlarmTable_Object = MibTable
asmAlarmTable = _AsmAlarmTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1)
)
if mibBuilder.loadTexts:
    asmAlarmTable.setStatus("current")
if mibBuilder.loadTexts:
    asmAlarmTable.setDescription("The ASM Alarm table. The table size is given by the value of ASMNumOfValidEntries.")
_AsmAlarmEntry_Object = MibTableRow
asmAlarmEntry = _AsmAlarmEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1)
)
asmAlarmEntry.setIndexNames(
    (0, "CISCO-MGX82XX-ENVMON-MIB", "asmAlarmNum"),
)
if mibBuilder.loadTexts:
    asmAlarmEntry.setStatus("current")
if mibBuilder.loadTexts:
    asmAlarmEntry.setDescription("An entry in the Basis ASM Alarm Table.")


class _AsmAlarmNum_Type(Integer32):
    """Custom type asmAlarmNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_AsmAlarmNum_Type.__name__ = "Integer32"
_AsmAlarmNum_Object = MibTableColumn
asmAlarmNum = _AsmAlarmNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1, 1),
    _AsmAlarmNum_Type()
)
asmAlarmNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmAlarmNum.setStatus("current")
if mibBuilder.loadTexts:
    asmAlarmNum.setDescription("This object is the identifier of a ASM alarm entry. The Alarm is further identified by the objects ASMAlarmType & ASMAlarmUnitNum.")


class _AsmAlarmType_Type(Integer32):
    """Custom type asmAlarmType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("alarmOther", 1),
          ("alarmTemperature", 2),
          ("alarmPSU", 3),
          ("alarmDCLevel", 4),
          ("alarmFanUnit", 5))
    )


_AsmAlarmType_Type.__name__ = "Integer32"
_AsmAlarmType_Object = MibTableColumn
asmAlarmType = _AsmAlarmType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1, 2),
    _AsmAlarmType_Type()
)
asmAlarmType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmAlarmType.setStatus("current")
if mibBuilder.loadTexts:
    asmAlarmType.setDescription("The value for this object indicates the type of device for which alarm is applicable. The possible values are : alarmOther (1) : Other than specified below alarmTemperature(2) : Temperature sensor alarmPSU (3) : Power Supply Unit alarmDCLevel (4) : DC Level Sensor alarmFanUnit (5) : FAN speed sensor.")


class _AsmAlarmUnitNum_Type(Integer32):
    """Custom type asmAlarmUnitNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_AsmAlarmUnitNum_Type.__name__ = "Integer32"
_AsmAlarmUnitNum_Object = MibTableColumn
asmAlarmUnitNum = _AsmAlarmUnitNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1, 3),
    _AsmAlarmUnitNum_Type()
)
asmAlarmUnitNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmAlarmUnitNum.setStatus("current")
if mibBuilder.loadTexts:
    asmAlarmUnitNum.setDescription("This object identifies one unit among a number of identical units represented in this table having the same asmAlarmType.")


class _AsmAlarmThreshold_Type(Integer32):
    """Custom type asmAlarmThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_AsmAlarmThreshold_Type.__name__ = "Integer32"
_AsmAlarmThreshold_Object = MibTableColumn
asmAlarmThreshold = _AsmAlarmThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1, 4),
    _AsmAlarmThreshold_Type()
)
asmAlarmThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmAlarmThreshold.setStatus("current")
if mibBuilder.loadTexts:
    asmAlarmThreshold.setDescription("This object specifies the threshold beyond which the alarmable unit is said to be in an abnormal state.")


class _AsmAlarmSeverity_Type(Integer32):
    """Custom type asmAlarmSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("alarmMinor", 1),
          ("alarmMajor", 2))
    )


_AsmAlarmSeverity_Type.__name__ = "Integer32"
_AsmAlarmSeverity_Object = MibTableColumn
asmAlarmSeverity = _AsmAlarmSeverity_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1, 5),
    _AsmAlarmSeverity_Type()
)
asmAlarmSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmAlarmSeverity.setStatus("current")
if mibBuilder.loadTexts:
    asmAlarmSeverity.setDescription("This variable specifies the severity of the alarm to be declared when the asmAlarmThreshold specified is exceeded.")


class _AsmUnitMeasurable_Type(Integer32):
    """Custom type asmUnitMeasurable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("no", 1),
          ("yes", 2))
    )


_AsmUnitMeasurable_Type.__name__ = "Integer32"
_AsmUnitMeasurable_Object = MibTableColumn
asmUnitMeasurable = _AsmUnitMeasurable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1, 6),
    _AsmUnitMeasurable_Type()
)
asmUnitMeasurable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmUnitMeasurable.setStatus("current")
if mibBuilder.loadTexts:
    asmUnitMeasurable.setDescription("This object indicates if the alarm unit is measurable by the switch/system.")


class _AsmUnitMeasuredValue_Type(Integer32):
    """Custom type asmUnitMeasuredValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AsmUnitMeasuredValue_Type.__name__ = "Integer32"
_AsmUnitMeasuredValue_Object = MibTableColumn
asmUnitMeasuredValue = _AsmUnitMeasuredValue_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1, 7),
    _AsmUnitMeasuredValue_Type()
)
asmUnitMeasuredValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmUnitMeasuredValue.setStatus("current")
if mibBuilder.loadTexts:
    asmUnitMeasuredValue.setDescription("This object gives the measured value of the entity addressed by asmAlarmNum. The value in this object is valid only if asmUnitMeasurable is set to 'yes'. This object contains value zero for asmUnitMeasurable value of 'no'.")


class _AsmPhysicalAlarmState_Type(Integer32):
    """Custom type asmPhysicalAlarmState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AsmPhysicalAlarmState_Type.__name__ = "Integer32"
_AsmPhysicalAlarmState_Object = MibTableColumn
asmPhysicalAlarmState = _AsmPhysicalAlarmState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1, 8),
    _AsmPhysicalAlarmState_Type()
)
asmPhysicalAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmPhysicalAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    asmPhysicalAlarmState.setDescription("This object indicates the status of the ASM alarm represented in this entry. It is a bitmap where a set bit indicates an abnormal condition. A reset bit signifies normal operation.")


class _AsmClrButton_Type(Integer32):
    """Custom type asmClrButton based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("asmAlarmNoAction", 1),
          ("asmAlarmClear", 2))
    )


_AsmClrButton_Type.__name__ = "Integer32"
_AsmClrButton_Object = MibTableColumn
asmClrButton = _AsmClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 1, 1, 9),
    _AsmClrButton_Type()
)
asmClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    asmClrButton.setStatus("current")
if mibBuilder.loadTexts:
    asmClrButton.setDescription("This object when set to asmAlarmClear(2),causes the alarm to be cleared.")


class _AsmNumOfValidEntries_Type(Integer32):
    """Custom type asmNumOfValidEntries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_AsmNumOfValidEntries_Type.__name__ = "Integer32"
_AsmNumOfValidEntries_Object = MibScalar
asmNumOfValidEntries = _AsmNumOfValidEntries_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 2),
    _AsmNumOfValidEntries_Type()
)
asmNumOfValidEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmNumOfValidEntries.setStatus("current")
if mibBuilder.loadTexts:
    asmNumOfValidEntries.setDescription("The number of valid asmAlarmTable entries (regardless of how many are actually configured) in the table.")


class _AsmShelfAlarmState_Type(Integer32):
    """Custom type asmShelfAlarmState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("alarmOff", 1),
          ("alarmOn", 2))
    )


_AsmShelfAlarmState_Type.__name__ = "Integer32"
_AsmShelfAlarmState_Object = MibScalar
asmShelfAlarmState = _AsmShelfAlarmState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 1, 2, 3),
    _AsmShelfAlarmState_Type()
)
asmShelfAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asmShelfAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    asmShelfAlarmState.setDescription("This object indicates whether any Shelf/Node Alarm has been declared in the system.")
_CmEnvmonMIBConformance_ObjectIdentity = ObjectIdentity
cmEnvmonMIBConformance = _CmEnvmonMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 70, 2)
)
_CmEnvmonMIBGroups_ObjectIdentity = ObjectIdentity
cmEnvmonMIBGroups = _CmEnvmonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 70, 2, 1)
)
_CmEnvmonMIBCompliances_ObjectIdentity = ObjectIdentity
cmEnvmonMIBCompliances = _CmEnvmonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 70, 2, 2)
)

# Managed Objects groups

cmEnvmonInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 70, 2, 1, 1)
)
cmEnvmonInfoGroup.setObjects(
      *(("CISCO-MGX82XX-ENVMON-MIB", "asmAlarmNum"),
        ("CISCO-MGX82XX-ENVMON-MIB", "asmAlarmType"),
        ("CISCO-MGX82XX-ENVMON-MIB", "asmAlarmUnitNum"),
        ("CISCO-MGX82XX-ENVMON-MIB", "asmAlarmThreshold"),
        ("CISCO-MGX82XX-ENVMON-MIB", "asmAlarmSeverity"),
        ("CISCO-MGX82XX-ENVMON-MIB", "asmUnitMeasurable"),
        ("CISCO-MGX82XX-ENVMON-MIB", "asmUnitMeasuredValue"),
        ("CISCO-MGX82XX-ENVMON-MIB", "asmPhysicalAlarmState"),
        ("CISCO-MGX82XX-ENVMON-MIB", "asmClrButton"))
)
if mibBuilder.loadTexts:
    cmEnvmonInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmEnvmonInfoGroup.setDescription("The collection of objects which are used for providing information on environmental monitoring devices.")

cmEnvmonGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 70, 2, 1, 2)
)
cmEnvmonGeneralGroup.setObjects(
      *(("CISCO-MGX82XX-ENVMON-MIB", "asmNumOfValidEntries"),
        ("CISCO-MGX82XX-ENVMON-MIB", "asmShelfAlarmState"))
)
if mibBuilder.loadTexts:
    cmEnvmonGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmEnvmonGeneralGroup.setDescription("The collection of objects which are used for providing information on shelf level objects related to environmental monitoring devices.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmEnvmonCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 70, 2, 2, 1)
)
cmEnvmonCompliance.setObjects(
      *(("CISCO-MGX82XX-ENVMON-MIB", "cmEnvmonInfoGroup"),
        ("CISCO-MGX82XX-ENVMON-MIB", "cmEnvmonGeneralGroup"))
)
if mibBuilder.loadTexts:
    cmEnvmonCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmEnvmonCompliance.setDescription("The compliance statement for objects related to MGX82xx Environmental monitoring MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX82XX-ENVMON-MIB",
    **{"asmAlarmTable": asmAlarmTable,
       "asmAlarmEntry": asmAlarmEntry,
       "asmAlarmNum": asmAlarmNum,
       "asmAlarmType": asmAlarmType,
       "asmAlarmUnitNum": asmAlarmUnitNum,
       "asmAlarmThreshold": asmAlarmThreshold,
       "asmAlarmSeverity": asmAlarmSeverity,
       "asmUnitMeasurable": asmUnitMeasurable,
       "asmUnitMeasuredValue": asmUnitMeasuredValue,
       "asmPhysicalAlarmState": asmPhysicalAlarmState,
       "asmClrButton": asmClrButton,
       "asmNumOfValidEntries": asmNumOfValidEntries,
       "asmShelfAlarmState": asmShelfAlarmState,
       "ciscoMgx82xxEnvmonMIB": ciscoMgx82xxEnvmonMIB,
       "cmEnvmonMIBConformance": cmEnvmonMIBConformance,
       "cmEnvmonMIBGroups": cmEnvmonMIBGroups,
       "cmEnvmonInfoGroup": cmEnvmonInfoGroup,
       "cmEnvmonGeneralGroup": cmEnvmonGeneralGroup,
       "cmEnvmonMIBCompliances": cmEnvmonMIBCompliances,
       "cmEnvmonCompliance": cmEnvmonCompliance}
)
