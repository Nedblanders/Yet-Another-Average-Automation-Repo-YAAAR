# SNMP MIB module (CISCO-ENVMON-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENVMON-MIB.my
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoEnvMonMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 13)
)
if mibBuilder.loadTexts:
    ciscoEnvMonMIB.setRevisions(
        ("2018-03-21 00:00",
         "2003-12-01 00:00",
         "2003-11-25 00:00",
         "2002-10-15 00:00",
         "2002-07-17 00:00",
         "2002-02-04 00:00",
         "2001-08-30 00:00",
         "2001-08-16 00:00",
         "2001-05-07 00:00",
         "2000-01-31 00:00",
         "1998-10-22 00:00",
         "1998-08-05 00:00",
         "1996-11-12 00:00",
         "1995-08-15 00:00",
         "1995-03-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEnvMonMIB.setLastUpdated("201803210000Z")
if mibBuilder.loadTexts:
    ciscoEnvMonMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEnvMonMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEnvMonMIB.setDescription("Added an object ciscoEnvMonTemperatureStatusValueRev1 to CiscoEnvMonTemperatureStatusEntry for support of negative temperature")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoEnvMonState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("warning", 2),
          ("critical", 3),
          ("shutdown", 4),
          ("notPresent", 5),
          ("notFunctioning", 6))
    )

    if mibBuilder.loadTexts:
        description = "Represents the state of a device being monitored. Valid values are: normal(1): the environment is good, such as low temperature. warning(2): the environment is bad, such as temperature above normal operation range but not too high. critical(3): the environment is very bad, such as temperature much higher than normal operation limit. shutdown(4): the environment is the worst, the system should be shutdown immediately. notPresent(5): the environmental monitor is not present, such as temperature sensors do not exist. notFunctioning(6): the environmental monitor does not function properly, such as a temperature sensor generates a abnormal data like 1000 C. "


class CiscoSignedGauge(TextualConvention, Integer32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Represents the current value of an entity, as a signed integer."


# MIB Managed Objects in the order of their OIDs

_CiscoEnvMonObjects_ObjectIdentity = ObjectIdentity
ciscoEnvMonObjects = _CiscoEnvMonObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1)
)


class _CiscoEnvMonPresent_Type(Integer32):
    """Custom type ciscoEnvMonPresent based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16)
        )
    )
    namedValues = NamedValues(
        *(("oldAgs", 1),
          ("ags", 2),
          ("c7000", 3),
          ("ci", 4),
          ("cAccessMon", 6),
          ("cat6000", 7),
          ("ubr7200", 8),
          ("cat4000", 9),
          ("c10000", 10),
          ("osr7600", 11),
          ("c7600", 12),
          ("c37xx", 13),
          ("other", 14),
          ("c7301", 15),
          ("c7304", 16))
    )


_CiscoEnvMonPresent_Type.__name__ = "Integer32"
_CiscoEnvMonPresent_Object = MibScalar
ciscoEnvMonPresent = _CiscoEnvMonPresent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 1),
    _CiscoEnvMonPresent_Type()
)
ciscoEnvMonPresent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonPresent.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonPresent.setDescription("The type of environmental monitor located in the chassis. An oldAgs environmental monitor card is identical to an ags environmental card except that it is not capable of supplying data, and hence no instance of the remaining objects in this MIB will be returned in response to an SNMP query. Note that only a firmware upgrade is required to convert an oldAgs into an ags card.")
_CiscoEnvMonVoltageStatusTable_Object = MibTable
ciscoEnvMonVoltageStatusTable = _CiscoEnvMonVoltageStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusTable.setDescription("The table of voltage status maintained by the environmental monitor.")
_CiscoEnvMonVoltageStatusEntry_Object = MibTableRow
ciscoEnvMonVoltageStatusEntry = _CiscoEnvMonVoltageStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 2, 1)
)
ciscoEnvMonVoltageStatusEntry.setIndexNames(
    (0, "CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusIndex"),
)
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusEntry.setDescription("An entry in the voltage status table, representing the status of the associated testpoint maintained by the environmental monitor.")


class _CiscoEnvMonVoltageStatusIndex_Type(Integer32):
    """Custom type ciscoEnvMonVoltageStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoEnvMonVoltageStatusIndex_Type.__name__ = "Integer32"
_CiscoEnvMonVoltageStatusIndex_Object = MibTableColumn
ciscoEnvMonVoltageStatusIndex = _CiscoEnvMonVoltageStatusIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 2, 1, 1),
    _CiscoEnvMonVoltageStatusIndex_Type()
)
ciscoEnvMonVoltageStatusIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusIndex.setDescription("Unique index for the testpoint being instrumented. This index is for SNMP purposes only, and has no intrinsic meaning.")


class _CiscoEnvMonVoltageStatusDescr_Type(DisplayString):
    """Custom type ciscoEnvMonVoltageStatusDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CiscoEnvMonVoltageStatusDescr_Type.__name__ = "DisplayString"
_CiscoEnvMonVoltageStatusDescr_Object = MibTableColumn
ciscoEnvMonVoltageStatusDescr = _CiscoEnvMonVoltageStatusDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 2, 1, 2),
    _CiscoEnvMonVoltageStatusDescr_Type()
)
ciscoEnvMonVoltageStatusDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusDescr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusDescr.setDescription("Textual description of the testpoint being instrumented. This description is a short textual label, suitable as a human-sensible identification for the rest of the information in the entry.")
_CiscoEnvMonVoltageStatusValue_Type = CiscoSignedGauge
_CiscoEnvMonVoltageStatusValue_Object = MibTableColumn
ciscoEnvMonVoltageStatusValue = _CiscoEnvMonVoltageStatusValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 2, 1, 3),
    _CiscoEnvMonVoltageStatusValue_Type()
)
ciscoEnvMonVoltageStatusValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusValue.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusValue.setUnits("millivolts")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageStatusValue.setDescription("The current measurement of the testpoint being instrumented.")
_CiscoEnvMonVoltageThresholdLow_Type = Integer32
_CiscoEnvMonVoltageThresholdLow_Object = MibTableColumn
ciscoEnvMonVoltageThresholdLow = _CiscoEnvMonVoltageThresholdLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 2, 1, 4),
    _CiscoEnvMonVoltageThresholdLow_Type()
)
ciscoEnvMonVoltageThresholdLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageThresholdLow.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageThresholdLow.setUnits("millivolts")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageThresholdLow.setDescription("The lowest value that the associated instance of the object ciscoEnvMonVoltageStatusValue may obtain before an emergency shutdown of the managed device is initiated.")
_CiscoEnvMonVoltageThresholdHigh_Type = Integer32
_CiscoEnvMonVoltageThresholdHigh_Object = MibTableColumn
ciscoEnvMonVoltageThresholdHigh = _CiscoEnvMonVoltageThresholdHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 2, 1, 5),
    _CiscoEnvMonVoltageThresholdHigh_Type()
)
ciscoEnvMonVoltageThresholdHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageThresholdHigh.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageThresholdHigh.setUnits("millivolts")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageThresholdHigh.setDescription("The highest value that the associated instance of the object ciscoEnvMonVoltageStatusValue may obtain before an emergency shutdown of the managed device is initiated.")
_CiscoEnvMonVoltageLastShutdown_Type = Integer32
_CiscoEnvMonVoltageLastShutdown_Object = MibTableColumn
ciscoEnvMonVoltageLastShutdown = _CiscoEnvMonVoltageLastShutdown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 2, 1, 6),
    _CiscoEnvMonVoltageLastShutdown_Type()
)
ciscoEnvMonVoltageLastShutdown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageLastShutdown.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageLastShutdown.setUnits("millivolts")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageLastShutdown.setDescription("The value of the associated instance of the object ciscoEnvMonVoltageStatusValue at the time an emergency shutdown of the managed device was last initiated. This value is stored in non-volatile RAM and hence is able to survive the shutdown.")
_CiscoEnvMonVoltageState_Type = CiscoEnvMonState
_CiscoEnvMonVoltageState_Object = MibTableColumn
ciscoEnvMonVoltageState = _CiscoEnvMonVoltageState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 2, 1, 7),
    _CiscoEnvMonVoltageState_Type()
)
ciscoEnvMonVoltageState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageState.setDescription("The current state of the testpoint being instrumented.")
_CiscoEnvMonTemperatureStatusTable_Object = MibTable
ciscoEnvMonTemperatureStatusTable = _CiscoEnvMonTemperatureStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 3)
)
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusTable.setDescription("The table of ambient temperature status maintained by the environmental monitor.")
_CiscoEnvMonTemperatureStatusEntry_Object = MibTableRow
ciscoEnvMonTemperatureStatusEntry = _CiscoEnvMonTemperatureStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 3, 1)
)
ciscoEnvMonTemperatureStatusEntry.setIndexNames(
    (0, "CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusIndex"),
)
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusEntry.setDescription("An entry in the ambient temperature status table, representing the status of the associated testpoint maintained by the environmental monitor.")


class _CiscoEnvMonTemperatureStatusIndex_Type(Integer32):
    """Custom type ciscoEnvMonTemperatureStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoEnvMonTemperatureStatusIndex_Type.__name__ = "Integer32"
_CiscoEnvMonTemperatureStatusIndex_Object = MibTableColumn
ciscoEnvMonTemperatureStatusIndex = _CiscoEnvMonTemperatureStatusIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 3, 1, 1),
    _CiscoEnvMonTemperatureStatusIndex_Type()
)
ciscoEnvMonTemperatureStatusIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusIndex.setDescription("Unique index for the testpoint being instrumented. This index is for SNMP purposes only, and has no intrinsic meaning.")


class _CiscoEnvMonTemperatureStatusDescr_Type(DisplayString):
    """Custom type ciscoEnvMonTemperatureStatusDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CiscoEnvMonTemperatureStatusDescr_Type.__name__ = "DisplayString"
_CiscoEnvMonTemperatureStatusDescr_Object = MibTableColumn
ciscoEnvMonTemperatureStatusDescr = _CiscoEnvMonTemperatureStatusDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 3, 1, 2),
    _CiscoEnvMonTemperatureStatusDescr_Type()
)
ciscoEnvMonTemperatureStatusDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusDescr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusDescr.setDescription("Textual description of the testpoint being instrumented. This description is a short textual label, suitable as a human-sensible identification for the rest of the information in the entry.")
_CiscoEnvMonTemperatureStatusValue_Type = Gauge32
_CiscoEnvMonTemperatureStatusValue_Object = MibTableColumn
ciscoEnvMonTemperatureStatusValue = _CiscoEnvMonTemperatureStatusValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 3, 1, 3),
    _CiscoEnvMonTemperatureStatusValue_Type()
)
ciscoEnvMonTemperatureStatusValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusValue.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusValue.setUnits("degrees Celsius")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusValue.setDescription("The current measurement of the testpoint being instrumented. The object ciscoEnvMonTemperatureStatusValueRev1 should be used to read the temperature.")
_CiscoEnvMonTemperatureThreshold_Type = Integer32
_CiscoEnvMonTemperatureThreshold_Object = MibTableColumn
ciscoEnvMonTemperatureThreshold = _CiscoEnvMonTemperatureThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 3, 1, 4),
    _CiscoEnvMonTemperatureThreshold_Type()
)
ciscoEnvMonTemperatureThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureThreshold.setUnits("degrees Celsius")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureThreshold.setDescription("The highest value that the associated instance of the object ciscoEnvMonTemperatureStatusValueRev1 may obtain before an emergency shutdown of the managed device is initiated.")
_CiscoEnvMonTemperatureLastShutdown_Type = Integer32
_CiscoEnvMonTemperatureLastShutdown_Object = MibTableColumn
ciscoEnvMonTemperatureLastShutdown = _CiscoEnvMonTemperatureLastShutdown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 3, 1, 5),
    _CiscoEnvMonTemperatureLastShutdown_Type()
)
ciscoEnvMonTemperatureLastShutdown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureLastShutdown.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureLastShutdown.setUnits("degrees Celsius")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureLastShutdown.setDescription("The value of the associated instance of the object ciscoEnvMonTemperatureStatusValueRev1 at the time an emergency shutdown of the managed device was last initiated. This value is stored in non-volatile RAM and hence is able to survive the shutdown.")
_CiscoEnvMonTemperatureState_Type = CiscoEnvMonState
_CiscoEnvMonTemperatureState_Object = MibTableColumn
ciscoEnvMonTemperatureState = _CiscoEnvMonTemperatureState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 3, 1, 6),
    _CiscoEnvMonTemperatureState_Type()
)
ciscoEnvMonTemperatureState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureState.setDescription("The current state of the testpoint being instrumented.")
_CiscoEnvMonTemperatureStatusValueRev1_Type = Integer32
_CiscoEnvMonTemperatureStatusValueRev1_Object = MibTableColumn
ciscoEnvMonTemperatureStatusValueRev1 = _CiscoEnvMonTemperatureStatusValueRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 3, 1, 7),
    _CiscoEnvMonTemperatureStatusValueRev1_Type()
)
ciscoEnvMonTemperatureStatusValueRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusValueRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusValueRev1.setUnits("degrees Celsius")
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureStatusValueRev1.setDescription("The current measurement of the testpoint being instrumented.It also accomodates negative temperature values.")
_CiscoEnvMonFanStatusTable_Object = MibTable
ciscoEnvMonFanStatusTable = _CiscoEnvMonFanStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 4)
)
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusTable.setDescription("The table of fan status maintained by the environmental monitor.")
_CiscoEnvMonFanStatusEntry_Object = MibTableRow
ciscoEnvMonFanStatusEntry = _CiscoEnvMonFanStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 4, 1)
)
ciscoEnvMonFanStatusEntry.setIndexNames(
    (0, "CISCO-ENVMON-MIB", "ciscoEnvMonFanStatusIndex"),
)
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusEntry.setDescription("An entry in the fan status table, representing the status of the associated fan maintained by the environmental monitor.")


class _CiscoEnvMonFanStatusIndex_Type(Integer32):
    """Custom type ciscoEnvMonFanStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoEnvMonFanStatusIndex_Type.__name__ = "Integer32"
_CiscoEnvMonFanStatusIndex_Object = MibTableColumn
ciscoEnvMonFanStatusIndex = _CiscoEnvMonFanStatusIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 4, 1, 1),
    _CiscoEnvMonFanStatusIndex_Type()
)
ciscoEnvMonFanStatusIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusIndex.setDescription("Unique index for the fan being instrumented. This index is for SNMP purposes only, and has no intrinsic meaning.")


class _CiscoEnvMonFanStatusDescr_Type(DisplayString):
    """Custom type ciscoEnvMonFanStatusDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CiscoEnvMonFanStatusDescr_Type.__name__ = "DisplayString"
_CiscoEnvMonFanStatusDescr_Object = MibTableColumn
ciscoEnvMonFanStatusDescr = _CiscoEnvMonFanStatusDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 4, 1, 2),
    _CiscoEnvMonFanStatusDescr_Type()
)
ciscoEnvMonFanStatusDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusDescr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusDescr.setDescription("Textual description of the fan being instrumented. This description is a short textual label, suitable as a human-sensible identification for the rest of the information in the entry.")
_CiscoEnvMonFanState_Type = CiscoEnvMonState
_CiscoEnvMonFanState_Object = MibTableColumn
ciscoEnvMonFanState = _CiscoEnvMonFanState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 4, 1, 3),
    _CiscoEnvMonFanState_Type()
)
ciscoEnvMonFanState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonFanState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonFanState.setDescription("The current state of the fan being instrumented.")
_CiscoEnvMonSupplyStatusTable_Object = MibTable
ciscoEnvMonSupplyStatusTable = _CiscoEnvMonSupplyStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 5)
)
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyStatusTable.setDescription("The table of power supply status maintained by the environmental monitor card.")
_CiscoEnvMonSupplyStatusEntry_Object = MibTableRow
ciscoEnvMonSupplyStatusEntry = _CiscoEnvMonSupplyStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 5, 1)
)
ciscoEnvMonSupplyStatusEntry.setIndexNames(
    (0, "CISCO-ENVMON-MIB", "ciscoEnvMonSupplyStatusIndex"),
)
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyStatusEntry.setDescription("An entry in the power supply status table, representing the status of the associated power supply maintained by the environmental monitor card.")


class _CiscoEnvMonSupplyStatusIndex_Type(Integer32):
    """Custom type ciscoEnvMonSupplyStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoEnvMonSupplyStatusIndex_Type.__name__ = "Integer32"
_CiscoEnvMonSupplyStatusIndex_Object = MibTableColumn
ciscoEnvMonSupplyStatusIndex = _CiscoEnvMonSupplyStatusIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 5, 1, 1),
    _CiscoEnvMonSupplyStatusIndex_Type()
)
ciscoEnvMonSupplyStatusIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyStatusIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyStatusIndex.setDescription("Unique index for the power supply being instrumented. This index is for SNMP purposes only, and has no intrinsic meaning.")


class _CiscoEnvMonSupplyStatusDescr_Type(DisplayString):
    """Custom type ciscoEnvMonSupplyStatusDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CiscoEnvMonSupplyStatusDescr_Type.__name__ = "DisplayString"
_CiscoEnvMonSupplyStatusDescr_Object = MibTableColumn
ciscoEnvMonSupplyStatusDescr = _CiscoEnvMonSupplyStatusDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 5, 1, 2),
    _CiscoEnvMonSupplyStatusDescr_Type()
)
ciscoEnvMonSupplyStatusDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyStatusDescr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyStatusDescr.setDescription("Textual description of the power supply being instrumented. This description is a short textual label, suitable as a human-sensible identification for the rest of the information in the entry.")
_CiscoEnvMonSupplyState_Type = CiscoEnvMonState
_CiscoEnvMonSupplyState_Object = MibTableColumn
ciscoEnvMonSupplyState = _CiscoEnvMonSupplyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 5, 1, 3),
    _CiscoEnvMonSupplyState_Type()
)
ciscoEnvMonSupplyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplyState.setDescription("The current state of the power supply being instrumented.")


class _CiscoEnvMonSupplySource_Type(Integer32):
    """Custom type ciscoEnvMonSupplySource based on Integer32"""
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
        *(("unknown", 1),
          ("ac", 2),
          ("dc", 3),
          ("externalPowerSupply", 4),
          ("internalRedundant", 5))
    )


_CiscoEnvMonSupplySource_Type.__name__ = "Integer32"
_CiscoEnvMonSupplySource_Object = MibTableColumn
ciscoEnvMonSupplySource = _CiscoEnvMonSupplySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 5, 1, 4),
    _CiscoEnvMonSupplySource_Type()
)
ciscoEnvMonSupplySource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplySource.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonSupplySource.setDescription("The power supply source. unknown - Power supply source unknown ac - AC power supply dc - DC power supply externalPowerSupply - External power supply internalRedundant - Internal redundant power supply ")


class _CiscoEnvMonAlarmContacts_Type(Bits):
    """Custom type ciscoEnvMonAlarmContacts based on Bits"""
    namedValues = NamedValues(
        *(("minorVisual", 0),
          ("majorVisual", 1),
          ("criticalVisual", 2),
          ("minorAudible", 3),
          ("majorAudible", 4),
          ("criticalAudible", 5),
          ("input", 6))
    )

_CiscoEnvMonAlarmContacts_Type.__name__ = "Bits"
_CiscoEnvMonAlarmContacts_Object = MibScalar
ciscoEnvMonAlarmContacts = _CiscoEnvMonAlarmContacts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 1, 6),
    _CiscoEnvMonAlarmContacts_Type()
)
ciscoEnvMonAlarmContacts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoEnvMonAlarmContacts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonAlarmContacts.setDescription("Each bit is set to reflect the respective alarm being set. The bit will be cleared when the respective alarm is cleared.")
_CiscoEnvMonMIBNotificationEnables_ObjectIdentity = ObjectIdentity
ciscoEnvMonMIBNotificationEnables = _CiscoEnvMonMIBNotificationEnables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 2)
)


class _CiscoEnvMonEnableShutdownNotification_Type(TruthValue):
    """Custom type ciscoEnvMonEnableShutdownNotification based on TruthValue"""
    defaultValue = 2


_CiscoEnvMonEnableShutdownNotification_Type.__name__ = "TruthValue"
_CiscoEnvMonEnableShutdownNotification_Object = MibScalar
ciscoEnvMonEnableShutdownNotification = _CiscoEnvMonEnableShutdownNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 2, 1),
    _CiscoEnvMonEnableShutdownNotification_Type()
)
ciscoEnvMonEnableShutdownNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableShutdownNotification.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableShutdownNotification.setDescription("This variable indicates whether the system produces the ciscoEnvMonShutdownNotification. A false value will prevent shutdown notifications from being generated by this system.")


class _CiscoEnvMonEnableVoltageNotification_Type(TruthValue):
    """Custom type ciscoEnvMonEnableVoltageNotification based on TruthValue"""
    defaultValue = 2


_CiscoEnvMonEnableVoltageNotification_Type.__name__ = "TruthValue"
_CiscoEnvMonEnableVoltageNotification_Object = MibScalar
ciscoEnvMonEnableVoltageNotification = _CiscoEnvMonEnableVoltageNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 2, 2),
    _CiscoEnvMonEnableVoltageNotification_Type()
)
ciscoEnvMonEnableVoltageNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableVoltageNotification.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableVoltageNotification.setDescription("This variable indicates whether the system produces the ciscoEnvMonVoltageNotification. A false value will prevent voltage notifications from being generated by this system. This object is deprecated in favour of ciscoEnvMonEnableStatChangeNotif.")


class _CiscoEnvMonEnableTemperatureNotification_Type(TruthValue):
    """Custom type ciscoEnvMonEnableTemperatureNotification based on TruthValue"""
    defaultValue = 2


_CiscoEnvMonEnableTemperatureNotification_Type.__name__ = "TruthValue"
_CiscoEnvMonEnableTemperatureNotification_Object = MibScalar
ciscoEnvMonEnableTemperatureNotification = _CiscoEnvMonEnableTemperatureNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 2, 3),
    _CiscoEnvMonEnableTemperatureNotification_Type()
)
ciscoEnvMonEnableTemperatureNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableTemperatureNotification.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableTemperatureNotification.setDescription("This variable indicates whether the system produces the ciscoEnvMonTemperatureNotification. A false value prevents temperature notifications from being sent by this entity. This object is deprecated in favour of ciscoEnvMonEnableStatChangeNotif.")


class _CiscoEnvMonEnableFanNotification_Type(TruthValue):
    """Custom type ciscoEnvMonEnableFanNotification based on TruthValue"""
    defaultValue = 2


_CiscoEnvMonEnableFanNotification_Type.__name__ = "TruthValue"
_CiscoEnvMonEnableFanNotification_Object = MibScalar
ciscoEnvMonEnableFanNotification = _CiscoEnvMonEnableFanNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 2, 4),
    _CiscoEnvMonEnableFanNotification_Type()
)
ciscoEnvMonEnableFanNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableFanNotification.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableFanNotification.setDescription("This variable indicates whether the system produces the ciscoEnvMonFanNotification. A false value prevents fan notifications from being sent by this entity. This object is deprecated in favour of ciscoEnvMonEnableStatChangeNotif.")


class _CiscoEnvMonEnableRedundantSupplyNotification_Type(TruthValue):
    """Custom type ciscoEnvMonEnableRedundantSupplyNotification based on TruthValue"""
    defaultValue = 2


_CiscoEnvMonEnableRedundantSupplyNotification_Type.__name__ = "TruthValue"
_CiscoEnvMonEnableRedundantSupplyNotification_Object = MibScalar
ciscoEnvMonEnableRedundantSupplyNotification = _CiscoEnvMonEnableRedundantSupplyNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 2, 5),
    _CiscoEnvMonEnableRedundantSupplyNotification_Type()
)
ciscoEnvMonEnableRedundantSupplyNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableRedundantSupplyNotification.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableRedundantSupplyNotification.setDescription("This variable indicates whether the system produces the ciscoEnvMonRedundantSupplyNotification. A false value prevents redundant supply notifications from being generated by this system. This object is deprecated in favour of ciscoEnvMonEnableStatChangeNotif.")


class _CiscoEnvMonEnableStatChangeNotif_Type(TruthValue):
    """Custom type ciscoEnvMonEnableStatChangeNotif based on TruthValue"""
    defaultValue = 2


_CiscoEnvMonEnableStatChangeNotif_Type.__name__ = "TruthValue"
_CiscoEnvMonEnableStatChangeNotif_Object = MibScalar
ciscoEnvMonEnableStatChangeNotif = _CiscoEnvMonEnableStatChangeNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 2, 6),
    _CiscoEnvMonEnableStatChangeNotif_Type()
)
ciscoEnvMonEnableStatChangeNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableStatChangeNotif.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableStatChangeNotif.setDescription("This variable indicates whether the system produces the ciscoEnvMonVoltStatusChangeNotif, ciscoEnvMonTempStatusChangeNotif, ciscoEnvMonFanStatusChangeNotif and ciscoEnvMonSuppStatusChangeNotif. A false value will prevent these notifications from being generated by this system.")
_CiscoEnvMonMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoEnvMonMIBNotificationPrefix = _CiscoEnvMonMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3)
)
_CiscoEnvMonMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoEnvMonMIBNotifications = _CiscoEnvMonMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0)
)
_CiscoEnvMonMIBConformance_ObjectIdentity = ObjectIdentity
ciscoEnvMonMIBConformance = _CiscoEnvMonMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4)
)
_CiscoEnvMonMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEnvMonMIBCompliances = _CiscoEnvMonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 1)
)
_CiscoEnvMonMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEnvMonMIBGroups = _CiscoEnvMonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 2)
)

# Managed Objects groups

ciscoEnvMonMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 2, 1)
)
ciscoEnvMonMIBGroup.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonPresent"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusValue"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageThresholdLow"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageThresholdHigh"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageLastShutdown"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusValue"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureThreshold"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureLastShutdown"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusValueRev1"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonFanStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonFanState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonSupplyStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonSupplyState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonSupplySource"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonAlarmContacts"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonEnableShutdownNotification"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonEnableVoltageNotification"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonEnableTemperatureNotification"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonEnableFanNotification"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonEnableRedundantSupplyNotification"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoEnvMonMIBGroup.setDescription("A collection of objects providing environmental monitoring capability to a cisco chassis. This group is deprecated in favour of ciscoEnvMonMIBGroupRev.")

ciscoEnvMonMIBGroupRev = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 2, 2)
)
ciscoEnvMonMIBGroupRev.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonPresent"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusValue"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageThresholdLow"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageThresholdHigh"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageLastShutdown"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusValue"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureThreshold"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureLastShutdown"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusValueRev1"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonFanStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonFanState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonSupplyStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonSupplyState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonSupplySource"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonAlarmContacts"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonEnableShutdownNotification"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonMIBGroupRev.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonMIBGroupRev.setDescription("A collection of objects providing environmental monitoring capability to a cisco chassis.")

ciscoEnvMonEnableStatChangeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 2, 3)
)
ciscoEnvMonEnableStatChangeGroup.setObjects(
    ("CISCO-ENVMON-MIB", "ciscoEnvMonEnableStatChangeNotif")
)
if mibBuilder.loadTexts:
    ciscoEnvMonEnableStatChangeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnvMonEnableStatChangeGroup.setDescription("A collection of objects providing enabling/disabling of the status change notifications for environmental monitoring.")


# Notification objects

ciscoEnvMonShutdownNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0, 1)
)
if mibBuilder.loadTexts:
    ciscoEnvMonShutdownNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonShutdownNotification.setDescription("A ciscoEnvMonShutdownNotification is sent if the environmental monitor detects a testpoint reaching a critical state and is about to initiate a shutdown. This notification contains no objects so that it may be encoded and sent in the shortest amount of time possible. Even so, management applications should not rely on receiving such a notification as it may not be sent before the shutdown completes.")

ciscoEnvMonVoltageNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0, 2)
)
ciscoEnvMonVoltageNotification.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusValue"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageState"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageNotification.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonVoltageNotification.setDescription("A ciscoEnvMonVoltageNotification is sent if the voltage measured at a given testpoint is outside the normal range for the testpoint (i.e. is at the warning, critical, or shutdown stage). Since such a notification is usually generated before the shutdown state is reached, it can convey more data and has a better chance of being sent than does the ciscoEnvMonShutdownNotification. This notification is deprecated in favour of ciscoEnvMonVoltStatusChangeNotif.")

ciscoEnvMonTemperatureNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0, 3)
)
ciscoEnvMonTemperatureNotification.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusValue"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusValueRev1"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureNotification.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonTemperatureNotification.setDescription("A ciscoEnvMonTemperatureNotification is sent if the temperature measured at a given testpoint is outside the normal range for the testpoint (i.e. is at the warning, critical, or shutdown stage). Since such a Notification is usually generated before the shutdown state is reached, it can convey more data and has a better chance of being sent than does the ciscoEnvMonShutdownNotification. This notification is deprecated in favour of ciscoEnvMonTempStatusChangeNotif.")

ciscoEnvMonFanNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0, 4)
)
ciscoEnvMonFanNotification.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonFanStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonFanState"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonFanNotification.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonFanNotification.setDescription("A ciscoEnvMonFanNotification is sent if any one of the fans in the fan array (where extant) fails. Since such a notification is usually generated before the shutdown state is reached, it can convey more data and has a better chance of being sent than does the ciscoEnvMonShutdownNotification. This notification is deprecated in favour of ciscoEnvMonFanStatusChangeNotif.")

ciscoEnvMonRedundantSupplyNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0, 5)
)
ciscoEnvMonRedundantSupplyNotification.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonSupplyStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonSupplyState"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonRedundantSupplyNotification.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonRedundantSupplyNotification.setDescription("A ciscoEnvMonRedundantSupplyNotification is sent if the redundant power supply (where extant) fails. Since such a notification is usually generated before the shutdown state is reached, it can convey more data and has a better chance of being sent than does the ciscoEnvMonShutdownNotification. This notification is deprecated in favour of ciscoEnvMonSuppStatusChangeNotif.")

ciscoEnvMonVoltStatusChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0, 6)
)
ciscoEnvMonVoltStatusChangeNotif.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageStatusValue"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageState"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonVoltStatusChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonVoltStatusChangeNotif.setDescription("A ciscoEnvMonVoltStatusChangeNotif is sent if there is change in the state of a device being monitored by ciscoEnvMonVoltageState.")

ciscoEnvMonTempStatusChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0, 7)
)
ciscoEnvMonTempStatusChangeNotif.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusValue"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureState"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureStatusValueRev1"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonTempStatusChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonTempStatusChangeNotif.setDescription("A ciscoEnvMonTempStatusChangeNotif is sent if there is change in the state of a device being monitored by ciscoEnvMonTemperatureState.")

ciscoEnvMonFanStatusChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0, 8)
)
ciscoEnvMonFanStatusChangeNotif.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonFanStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonFanState"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonFanStatusChangeNotif.setDescription("A ciscoEnvMonFanStatusChangeNotif is sent if there is change in the state of a device being monitored by ciscoEnvMonFanState.")

ciscoEnvMonSuppStatusChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 3, 0, 9)
)
ciscoEnvMonSuppStatusChangeNotif.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonSupplyStatusDescr"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonSupplyState"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonSuppStatusChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonSuppStatusChangeNotif.setDescription("A ciscoEnvMonSupplyStatChangeNotif is sent if there is change in the state of a device being monitored by ciscoEnvMonSupplyState.")


# Notifications groups

ciscoEnvMonMIBNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 2, 4)
)
ciscoEnvMonMIBNotifGroup.setObjects(
    ("CISCO-ENVMON-MIB", "ciscoEnvMonShutdownNotification")
)
if mibBuilder.loadTexts:
    ciscoEnvMonMIBNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonMIBNotifGroup.setDescription("A notification group providing shutdown notification for environmental monitoring. ")

ciscoEnvMonStatChangeNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 2, 5)
)
ciscoEnvMonStatChangeNotifGroup.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonVoltStatusChangeNotif"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTempStatusChangeNotif"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonFanStatusChangeNotif"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonSuppStatusChangeNotif"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonStatChangeNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonStatChangeNotifGroup.setDescription("A collection of notifications providing the status change for environmental monitoring.")

ciscoEnvMonMIBMiscNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 2, 6)
)
ciscoEnvMonMIBMiscNotifGroup.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonVoltageNotification"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonTemperatureNotification"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonFanNotification"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonRedundantSupplyNotification"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonMIBMiscNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonMIBMiscNotifGroup.setDescription("A collection of various notifications for the enviromental monitoring mib module. The notifications the group and the group are both in deprecated state. The notifications in the group were deprecated in favour of notifications in ciscoEnvMonStatChangeNotifGroup.")


# Agent capabilities


# Module compliance

ciscoEnvMonMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 1, 1)
)
ciscoEnvMonMIBCompliance.setObjects(
    ("CISCO-ENVMON-MIB", "ciscoEnvMonMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoEnvMonMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Environmental Monitor MIB. This is deprecated and new compliance ciscoEnvMonMIBComplianceRev1 is added.")

ciscoEnvMonMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 13, 4, 1, 2)
)
ciscoEnvMonMIBComplianceRev1.setObjects(
      *(("CISCO-ENVMON-MIB", "ciscoEnvMonMIBGroupRev"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonMIBNotifGroup"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonEnableStatChangeGroup"),
        ("CISCO-ENVMON-MIB", "ciscoEnvMonStatChangeNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnvMonMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Environmental Monitor MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENVMON-MIB",
    **{"CiscoEnvMonState": CiscoEnvMonState,
       "CiscoSignedGauge": CiscoSignedGauge,
       "ciscoEnvMonMIB": ciscoEnvMonMIB,
       "ciscoEnvMonObjects": ciscoEnvMonObjects,
       "ciscoEnvMonPresent": ciscoEnvMonPresent,
       "ciscoEnvMonVoltageStatusTable": ciscoEnvMonVoltageStatusTable,
       "ciscoEnvMonVoltageStatusEntry": ciscoEnvMonVoltageStatusEntry,
       "ciscoEnvMonVoltageStatusIndex": ciscoEnvMonVoltageStatusIndex,
       "ciscoEnvMonVoltageStatusDescr": ciscoEnvMonVoltageStatusDescr,
       "ciscoEnvMonVoltageStatusValue": ciscoEnvMonVoltageStatusValue,
       "ciscoEnvMonVoltageThresholdLow": ciscoEnvMonVoltageThresholdLow,
       "ciscoEnvMonVoltageThresholdHigh": ciscoEnvMonVoltageThresholdHigh,
       "ciscoEnvMonVoltageLastShutdown": ciscoEnvMonVoltageLastShutdown,
       "ciscoEnvMonVoltageState": ciscoEnvMonVoltageState,
       "ciscoEnvMonTemperatureStatusTable": ciscoEnvMonTemperatureStatusTable,
       "ciscoEnvMonTemperatureStatusEntry": ciscoEnvMonTemperatureStatusEntry,
       "ciscoEnvMonTemperatureStatusIndex": ciscoEnvMonTemperatureStatusIndex,
       "ciscoEnvMonTemperatureStatusDescr": ciscoEnvMonTemperatureStatusDescr,
       "ciscoEnvMonTemperatureStatusValue": ciscoEnvMonTemperatureStatusValue,
       "ciscoEnvMonTemperatureThreshold": ciscoEnvMonTemperatureThreshold,
       "ciscoEnvMonTemperatureLastShutdown": ciscoEnvMonTemperatureLastShutdown,
       "ciscoEnvMonTemperatureState": ciscoEnvMonTemperatureState,
       "ciscoEnvMonTemperatureStatusValueRev1": ciscoEnvMonTemperatureStatusValueRev1,
       "ciscoEnvMonFanStatusTable": ciscoEnvMonFanStatusTable,
       "ciscoEnvMonFanStatusEntry": ciscoEnvMonFanStatusEntry,
       "ciscoEnvMonFanStatusIndex": ciscoEnvMonFanStatusIndex,
       "ciscoEnvMonFanStatusDescr": ciscoEnvMonFanStatusDescr,
       "ciscoEnvMonFanState": ciscoEnvMonFanState,
       "ciscoEnvMonSupplyStatusTable": ciscoEnvMonSupplyStatusTable,
       "ciscoEnvMonSupplyStatusEntry": ciscoEnvMonSupplyStatusEntry,
       "ciscoEnvMonSupplyStatusIndex": ciscoEnvMonSupplyStatusIndex,
       "ciscoEnvMonSupplyStatusDescr": ciscoEnvMonSupplyStatusDescr,
       "ciscoEnvMonSupplyState": ciscoEnvMonSupplyState,
       "ciscoEnvMonSupplySource": ciscoEnvMonSupplySource,
       "ciscoEnvMonAlarmContacts": ciscoEnvMonAlarmContacts,
       "ciscoEnvMonMIBNotificationEnables": ciscoEnvMonMIBNotificationEnables,
       "ciscoEnvMonEnableShutdownNotification": ciscoEnvMonEnableShutdownNotification,
       "ciscoEnvMonEnableVoltageNotification": ciscoEnvMonEnableVoltageNotification,
       "ciscoEnvMonEnableTemperatureNotification": ciscoEnvMonEnableTemperatureNotification,
       "ciscoEnvMonEnableFanNotification": ciscoEnvMonEnableFanNotification,
       "ciscoEnvMonEnableRedundantSupplyNotification": ciscoEnvMonEnableRedundantSupplyNotification,
       "ciscoEnvMonEnableStatChangeNotif": ciscoEnvMonEnableStatChangeNotif,
       "ciscoEnvMonMIBNotificationPrefix": ciscoEnvMonMIBNotificationPrefix,
       "ciscoEnvMonMIBNotifications": ciscoEnvMonMIBNotifications,
       "ciscoEnvMonShutdownNotification": ciscoEnvMonShutdownNotification,
       "ciscoEnvMonVoltageNotification": ciscoEnvMonVoltageNotification,
       "ciscoEnvMonTemperatureNotification": ciscoEnvMonTemperatureNotification,
       "ciscoEnvMonFanNotification": ciscoEnvMonFanNotification,
       "ciscoEnvMonRedundantSupplyNotification": ciscoEnvMonRedundantSupplyNotification,
       "ciscoEnvMonVoltStatusChangeNotif": ciscoEnvMonVoltStatusChangeNotif,
       "ciscoEnvMonTempStatusChangeNotif": ciscoEnvMonTempStatusChangeNotif,
       "ciscoEnvMonFanStatusChangeNotif": ciscoEnvMonFanStatusChangeNotif,
       "ciscoEnvMonSuppStatusChangeNotif": ciscoEnvMonSuppStatusChangeNotif,
       "ciscoEnvMonMIBConformance": ciscoEnvMonMIBConformance,
       "ciscoEnvMonMIBCompliances": ciscoEnvMonMIBCompliances,
       "ciscoEnvMonMIBCompliance": ciscoEnvMonMIBCompliance,
       "ciscoEnvMonMIBComplianceRev1": ciscoEnvMonMIBComplianceRev1,
       "ciscoEnvMonMIBGroups": ciscoEnvMonMIBGroups,
       "ciscoEnvMonMIBGroup": ciscoEnvMonMIBGroup,
       "ciscoEnvMonMIBGroupRev": ciscoEnvMonMIBGroupRev,
       "ciscoEnvMonEnableStatChangeGroup": ciscoEnvMonEnableStatChangeGroup,
       "ciscoEnvMonMIBNotifGroup": ciscoEnvMonMIBNotifGroup,
       "ciscoEnvMonStatChangeNotifGroup": ciscoEnvMonStatChangeNotifGroup,
       "ciscoEnvMonMIBMiscNotifGroup": ciscoEnvMonMIBMiscNotifGroup}
)
