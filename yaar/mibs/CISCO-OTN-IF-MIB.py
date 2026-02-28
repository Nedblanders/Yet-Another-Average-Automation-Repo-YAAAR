# SNMP MIB module (CISCO-OTN-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OTN-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:55:06 2026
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

(ifIndex,
 ifName) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex",
    "ifName")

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
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoOtnIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 639)
)
if mibBuilder.loadTexts:
    ciscoOtnIfMIB.setRevisions(
        ("2016-05-25 00:00",
         "2011-01-24 00:00",
         "2008-09-11 00:00",
         "2007-10-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoOtnIfMIB.setLastUpdated("201605250000Z")
if mibBuilder.loadTexts:
    ciscoOtnIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoOtnIfMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dwdm-mibs@cisco.com")
if mibBuilder.loadTexts:
    ciscoOtnIfMIB.setDescription("This MIB module defines the managed objects for physical layer characteristics of DWDM optical channel interfaces and performance statistics objects for protocol specific error counters in DWDM optical devices. Performance monitoring (PM) parameters are used by service providers to gather, store, set thresholds for and report performance data for early detection of problems. Thresholds are used to set error levels for each PM parameter. During the accumulation cycle, if the current value of a performance monitoring parameter reaches or exceeds its corresponding threshold value, a threshold crossing alarm (TCA) is generated. The TCAs provide early detection of performance degradation. The definitions contained herein are based on the OTN specifications in ITU-T G.872[ITU-T G.872], G.709 [ITU-T G.709], G.798[ITU-T G.798], G.874[ITU-T G.874], and G.874.1[ITU-T G.874.1]. Glossary: OTN : Optical Transport Network (ITU-T G.709). FEC : Forward Error Correction. PM : Performance Monitor. DWDM : Dense Wavelength Division Multiplexing. FE : Farend or client side of the interface. NE : Nearend or trunk side of the interface. ADM : Add Drop Multiplexer. OCH : Optical Channel. OTS : Optical Transport Section. OMS : Optical Multiplex Section. TCA : Threshold Crossing Alarm. OSC : Optical Supervisory Channel. DCU : Dispersion Compensation Unit. EXP : Express Channel. OSNR : Optical singal to noise ratio. OTU : Optical Channel Transport Unit. ODU : Optical Channel Data Unit.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CoiIntervalType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("fifteenMin", 1),
          ("oneDay", 2),
          ("thirtySecond", 3))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the time period over which performance monitoring data has been collected. Valid values are - fifteenMin(1) - values for the 15 min interval. oneDay(2) - values for the 1 Day interval. thirtySecond(3)- values for the 30 Second interval"


class CoiMonitorType(TextualConvention, Integer32):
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
        *(("path", 1),
          ("section", 2),
          ("tcm1", 3),
          ("tcm2", 4))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the part of the optical network in which the performance statistics is being monitored. Valid values are - path(1) - Performance statistics for path parameters. section(2) - Performance statistics for section parameters. tcm1(3) - Performance statistics for tandem connection monitoring 1. tcm2(4) - Performance statistics for tandem connection monitoring 2."


class CoiOtnThresholdType(TextualConvention, Integer32):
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
        *(("fc", 1),
          ("es", 2),
          ("ses", 3),
          ("uas", 4),
          ("bbe", 5),
          ("esr", 6),
          ("sesr", 7),
          ("bber", 8))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the type of OTN Error Thresholds that can be defined. Valid values are - fc(1) - Failure Counts. es(2) - Errored Seconds. ses(3) - Severely Errored Seconds. uas(4) - Unavailable Seconds. bbe(5) - Bit Block Errors. esr(6) - Error Seconds Ratio. sesr(7) - Severely Errored Seconds Ratio. bber(8) - Background Block Errored Seconds Ratio."
    if mibBuilder.loadTexts:
        reference = "ITU - T Recommendation G.8201 - Error performance parameters and objectives for multi-operator international paths within the Optical Transport Network (OTN). ITU - T Recommendation M.2140: Transport network event correlation. ITU - T Recommendation G.826 - End-to-end error performance parameters and objectives for international constant bit-rate digital paths and connections."


class CoiOpticalWavelength(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1528770, 1604030),
    )

    if mibBuilder.loadTexts:
        description = "This value represents the wavelength of optical signals in a DWDM optical channel. It is represented in units of picometers. A value of zero either indicates that the wavelength is unknown, or that it does not fall under the frequency grid defined in ITU-T G.694.1"
    if mibBuilder.loadTexts:
        reference = "ITU - T Recommendation G.694.1 - Spectral grids for WDM applications: DWDM frequency grid, May 2002"


# MIB Managed Objects in the order of their OIDs

_CiscoOtnIfMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoOtnIfMIBNotifs = _CiscoOtnIfMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 0)
)
_CiscoOtnIfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoOtnIfMIBObjects = _CiscoOtnIfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1)
)
_CoiDwdmInterface_ObjectIdentity = ObjectIdentity
coiDwdmInterface = _CoiDwdmInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1)
)
_CoiIfControllerTable_Object = MibTable
coiIfControllerTable = _CoiIfControllerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1)
)
if mibBuilder.loadTexts:
    coiIfControllerTable.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerTable.setDescription("This table provides management information for physical layer related attributes of interfaces with an ifType of opticalChannel(195).")
_CoiIfControllerEntry_Object = MibTableRow
coiIfControllerEntry = _CoiIfControllerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1)
)
coiIfControllerEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coiIfControllerEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerEntry.setDescription("An entry containing management information on physical layer related attributes of interfaces with an ifType opticalChannel(195). Entries are created by the agent when a new interface is added to the ifTable. Entries are deleted by the agent when an interface is removed from the ifTable.")


class _CoiIfControllerLoopback_Type(Integer32):
    """Custom type coiIfControllerLoopback based on Integer32"""
    defaultValue = 1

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
        *(("noLoop", 1),
          ("otherLoop", 2),
          ("diagnosticLoop", 3),
          ("lineLoop", 4))
    )


_CoiIfControllerLoopback_Type.__name__ = "Integer32"
_CoiIfControllerLoopback_Object = MibTableColumn
coiIfControllerLoopback = _CoiIfControllerLoopback_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 1),
    _CoiIfControllerLoopback_Type()
)
coiIfControllerLoopback.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coiIfControllerLoopback.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerLoopback.setDescription("This object is used to configure the loopback mode of the interface. valid values are - 'noLoop' - No Loopback present. 'otherLoop' - A loopback of type other than rest of types defined in this enumeration. 'diagnosticLoop' - This is an internal loopback, where the data stream is looped from the transmit to receive section. It is used for hardware debug, bring-up and diagnostics. 'lineLoop' - In this mode, the receive data stream is looped back to the transmit side.")


class _CoiIfControllerWavelength_Type(CoiOpticalWavelength):
    """Custom type coiIfControllerWavelength based on CoiOpticalWavelength"""
    defaultValue = 1529553


_CoiIfControllerWavelength_Type.__name__ = "CoiOpticalWavelength"
_CoiIfControllerWavelength_Object = MibTableColumn
coiIfControllerWavelength = _CoiIfControllerWavelength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 2),
    _CoiIfControllerWavelength_Type()
)
coiIfControllerWavelength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coiIfControllerWavelength.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerWavelength.setDescription("This object is used to configure the wavelength of operation on applicable optical channel interfaces.")


class _CoiIfControllerLaserAdminStatus_Type(Integer32):
    """Custom type coiIfControllerLaserAdminStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CoiIfControllerLaserAdminStatus_Type.__name__ = "Integer32"
_CoiIfControllerLaserAdminStatus_Object = MibTableColumn
coiIfControllerLaserAdminStatus = _CoiIfControllerLaserAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 3),
    _CoiIfControllerLaserAdminStatus_Type()
)
coiIfControllerLaserAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coiIfControllerLaserAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerLaserAdminStatus.setDescription("This object is used to configure laser status on applicable interfaces. when it is set to down(2), it results in traffic drop and there should be corresponding change in coiIfControllerLaserOperStatus. Valid values are - 'up' - Turn on the Laser 'down' - shutdown the Laser.")


class _CoiIfControllerLaserOperStatus_Type(Integer32):
    """Custom type coiIfControllerLaserOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CoiIfControllerLaserOperStatus_Type.__name__ = "Integer32"
_CoiIfControllerLaserOperStatus_Object = MibTableColumn
coiIfControllerLaserOperStatus = _CoiIfControllerLaserOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 4),
    _CoiIfControllerLaserOperStatus_Type()
)
coiIfControllerLaserOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerLaserOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerLaserOperStatus.setDescription("This object gives the current operational state of the Laser. Valid values are - 'up' - The laser is operational. 'down' - The laser is not operational. if coiIfControllerLaserAdminStatus is down(2) then coiIfControllerLaserOperStatus should be down(2). If coiIfControllerLaserAdminStatus is changed to up(1) then coiIfControllerLaserOperStatus should change to up(1), provided the laser is operational and ready to transmit traffic. It should remain in down(2) if there is a fault that prevents it from going to the up(1) state.")


class _CoiIfControllerOtnStatus_Type(TruthValue):
    """Custom type coiIfControllerOtnStatus based on TruthValue"""
    defaultValue = 1


_CoiIfControllerOtnStatus_Type.__name__ = "TruthValue"
_CoiIfControllerOtnStatus_Object = MibTableColumn
coiIfControllerOtnStatus = _CoiIfControllerOtnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 5),
    _CoiIfControllerOtnStatus_Type()
)
coiIfControllerOtnStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coiIfControllerOtnStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerOtnStatus.setDescription("This object allows the management client to enable the OTN (ITU-T G.709) framing on applicable interfaces of ifType opticalChannel(195). Valid values are - 'true' - Enables OTN (ITU-T g.709) framing on the interface. 'false' - Disables OTN (ITU-T g.709 framing on the interface. Setting a value of 'false' to coiIfControllerOtnStatus would result in loss of traffic.")


class _CoiIfControllerFECMode_Type(Integer32):
    """Custom type coiIfControllerFECMode based on Integer32"""
    defaultValue = 3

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
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enableStandard", 2),
          ("enableEnhanced", 3),
          ("enableEnhancedI4", 4),
          ("enableEnhancedI7", 5),
          ("enableHighGain", 6),
          ("enableLongHaul", 7),
          ("enableEnhancedSD7", 8),
          ("enableEnhancedSD20", 9))
    )


_CoiIfControllerFECMode_Type.__name__ = "Integer32"
_CoiIfControllerFECMode_Object = MibTableColumn
coiIfControllerFECMode = _CoiIfControllerFECMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 6),
    _CoiIfControllerFECMode_Type()
)
coiIfControllerFECMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coiIfControllerFECMode.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerFECMode.setDescription("This object allows the management client to enable FEC ( Forward Error Correction ) on applicable interfaces. FEC is a technique that improves digital channel quality through the addition of redundant data at the sending node. This redundant data is decoded at the receiver to detect and correct errors. Valid values are 'disable' - disables FEC on the interface. 'enableStandard' - enables standard FEC on the interface (ITU-T G.975). 'enableEnhanced' - enables Default Enhanced FEC (ITU-T G.975 I.4/I.7) on the interface 'enableEnhancedI4' - enables ITU-T G.975 I.4 FEC Mode on the Interface 'enableEnhancedI7' - enables ITU-T G.975 I.7 FEC Mode on the Interface 'enableLongHaul' - enable proprietary long haul FEC on the Interface 'enableHighGain' - enable proprietary high gain FEC on the Interface 'enableEnhancedSD7' - enable FEC Software Decision 7% 'enableEnhancedSD20'- enable FEC Software Decision 20%.")


class _CoiIfControllerTDCOperMode_Type(Integer32):
    """Custom type coiIfControllerTDCOperMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("auto", 1),
          ("manual", 2))
    )


_CoiIfControllerTDCOperMode_Type.__name__ = "Integer32"
_CoiIfControllerTDCOperMode_Object = MibTableColumn
coiIfControllerTDCOperMode = _CoiIfControllerTDCOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 7),
    _CoiIfControllerTDCOperMode_Type()
)
coiIfControllerTDCOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerTDCOperMode.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerTDCOperMode.setDescription("This object gives the operational mode of the Tuned Dispersion Compensator (TDC). The values may be - 'auto' - Automatic tuning of dispersion compensation. 'manual' - Manual tuning of dispersion compensation.")


class _CoiIfControllerTDCOperStatus_Type(Integer32):
    """Custom type coiIfControllerTDCOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("acquiring", 2),
          ("locked", 3))
    )


_CoiIfControllerTDCOperStatus_Type.__name__ = "Integer32"
_CoiIfControllerTDCOperStatus_Object = MibTableColumn
coiIfControllerTDCOperStatus = _CoiIfControllerTDCOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 8),
    _CoiIfControllerTDCOperStatus_Type()
)
coiIfControllerTDCOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerTDCOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerTDCOperStatus.setDescription("This object gives the operational status of the Tuned Dispersion Compensator (TDC). The values may be - 'disabled' - TDC has been disabled. 'acquiring' - TDC is acquiring or tuning to the desired compensation setting. 'locked' - TDC has been tuned and locked at the desired compensation setting")


class _CoiIfControllerTDCOperSetting_Type(Integer32):
    """Custom type coiIfControllerTDCOperSetting based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2000, 2000),
    )


_CoiIfControllerTDCOperSetting_Type.__name__ = "Integer32"
_CoiIfControllerTDCOperSetting_Object = MibTableColumn
coiIfControllerTDCOperSetting = _CoiIfControllerTDCOperSetting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 9),
    _CoiIfControllerTDCOperSetting_Type()
)
coiIfControllerTDCOperSetting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerTDCOperSetting.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerTDCOperSetting.setUnits("ps/nm - picoseconds per nanometer")
if mibBuilder.loadTexts:
    coiIfControllerTDCOperSetting.setDescription("This object gives the dispersion compensation setting that the TDC has been tuned to. It is expressed in pico-seconds per nanometer. Example: The value of -650 represents a dispersion compensation setting of -650 ps/nm.")


class _CoiIfControllerPreFECBERMantissa_Type(Integer32):
    """Custom type coiIfControllerPreFECBERMantissa based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 999),
    )


_CoiIfControllerPreFECBERMantissa_Type.__name__ = "Integer32"
_CoiIfControllerPreFECBERMantissa_Object = MibTableColumn
coiIfControllerPreFECBERMantissa = _CoiIfControllerPreFECBERMantissa_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 10),
    _CoiIfControllerPreFECBERMantissa_Type()
)
coiIfControllerPreFECBERMantissa.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerPreFECBERMantissa.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerPreFECBERMantissa.setDescription("This object gives the mantissa part of the Pre FEC BER or correctable BER at any instance of time. It is represented in one hundreths of a unit.The exponent part is defined in coiIfControllerPreFECBERExponent Pre FEC BER is the BER of the signal before it undergoes the FEC algorithm. FEC will correct errors upto a certain Pre FEC BER beyond which the signal starts becoming uncorrectable. Knowing the Pre FEC BER helps monitor system health. Pre FEC BER is expressed in Scientific E notation with two decimal places Example: The value 235 represents the mantissa of 2.35")


class _CoiIfControllerPreFECBERExponent_Type(Integer32):
    """Custom type coiIfControllerPreFECBERExponent based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-30, 0),
    )


_CoiIfControllerPreFECBERExponent_Type.__name__ = "Integer32"
_CoiIfControllerPreFECBERExponent_Object = MibTableColumn
coiIfControllerPreFECBERExponent = _CoiIfControllerPreFECBERExponent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 11),
    _CoiIfControllerPreFECBERExponent_Type()
)
coiIfControllerPreFECBERExponent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerPreFECBERExponent.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerPreFECBERExponent.setDescription("This object gives the exponent part of the Pre FEC BER or correctable BER at any instance of time. It is represented in powers of 10. The mantissa part is defined in coiIfControllerPreFECBERMantissa. Pre FEC BER is the BER of the signal before it undergoes the FEC algorithm. FEC will correct errors upto a certain Pre FEC BER beyond which the signal starts becoming uncorrectable. Knowing the Pre FEC BER helps monitor system health. Pre FEC BER is expressed in Scientific E notation with two decimal places Example: The value -11 represents the exponent value of 10 to the power of -11.")


class _CoiIfControllerQFactor_Type(Integer32):
    """Custom type coiIfControllerQFactor based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 9999),
    )


_CoiIfControllerQFactor_Type.__name__ = "Integer32"
_CoiIfControllerQFactor_Object = MibTableColumn
coiIfControllerQFactor = _CoiIfControllerQFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 12),
    _CoiIfControllerQFactor_Type()
)
coiIfControllerQFactor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerQFactor.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerQFactor.setUnits("one hundredths of a dB")
if mibBuilder.loadTexts:
    coiIfControllerQFactor.setDescription("This Object gives the value of Q-Factor represented in one hundredths of a dB. Q-Factor represents the analog signal to noise ratio. It suggests the minimum correctable BER for a given signal. The higher the Q-factor, the better. Q-factor is expressed in dB Example: The value 365 represents a Q-Factor of 3.65 dB")


class _CoiIfControllerQMargin_Type(Integer32):
    """Custom type coiIfControllerQMargin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 9999),
    )


_CoiIfControllerQMargin_Type.__name__ = "Integer32"
_CoiIfControllerQMargin_Object = MibTableColumn
coiIfControllerQMargin = _CoiIfControllerQMargin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 13),
    _CoiIfControllerQMargin_Type()
)
coiIfControllerQMargin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerQMargin.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerQMargin.setUnits("one hundredths of a dBQ")
if mibBuilder.loadTexts:
    coiIfControllerQMargin.setDescription("Q-Margin defines how much operational system margin that is available for a given circuit. Minimum margin should be defined by one's Network Engineering Group. Q-margin is expressed in dBQ. dBQ is a scale relative to min required Q-Factor given by coiIfControllerQFactor. This object gives the value of the Q-Margin represented in one hundredths of a dBQ. Example: The value 236 represents a Q-Margin of 2.36 dBQ.")


class _CoiIfControllerOTNValidIntervals_Type(Unsigned32):
    """Custom type coiIfControllerOTNValidIntervals based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CoiIfControllerOTNValidIntervals_Type.__name__ = "Unsigned32"
_CoiIfControllerOTNValidIntervals_Object = MibTableColumn
coiIfControllerOTNValidIntervals = _CoiIfControllerOTNValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 14),
    _CoiIfControllerOTNValidIntervals_Type()
)
coiIfControllerOTNValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerOTNValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerOTNValidIntervals.setDescription("This object gives the number of contiguous 15 minute intervals for which valid OTN performance monitoring data is available for the particular interface. The actual performance data is available in the following Tables coiOtnNearEndIntervalTable coiOtnFarEndIntervalTable The value of this object will be n (where n is the maximum number of 15 minute intervals supported at this interface), unless the measurement was (re-)started within the last (nx15) minutes, in which case the value will be the number of 15 minute intervals for which the agent has some data. This object reports value zero, if OTN is turned off by setting coiIfControllerOtnStatus to 'false'.")


class _CoiIfControllerFECValidIntervals_Type(Unsigned32):
    """Custom type coiIfControllerFECValidIntervals based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CoiIfControllerFECValidIntervals_Type.__name__ = "Unsigned32"
_CoiIfControllerFECValidIntervals_Object = MibTableColumn
coiIfControllerFECValidIntervals = _CoiIfControllerFECValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 15),
    _CoiIfControllerFECValidIntervals_Type()
)
coiIfControllerFECValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiIfControllerFECValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerFECValidIntervals.setDescription("This object gives the number of contiguous 15 minute intervals for which valid FEC PM data is available for the particular interface. The actual performance data is available in the following Table coiFECIntervalTable The value of this object will be n (where n is the maximum number of 15 minute intervals supported at this interface), unless the measurement was (re-)started within the last (nx15) minutes, in which case the value will be the number of 15 minute intervals for which the agent has some data. This object reports a value 0, if FEC is disabled by setting coiIfControllerFECMode to 'disable'.")


class _CoiOtnIfOTUStatus_Type(Bits):
    """Custom type coiOtnIfOTUStatus based on Bits"""
    namedValues = NamedValues(
        *(("noDefect", 0),
          ("los", 1),
          ("lof", 2),
          ("lom", 3),
          ("bdi", 4),
          ("tim", 5),
          ("ais", 6),
          ("fecMismatch", 7),
          ("fecUncorrectedWord", 8))
    )

_CoiOtnIfOTUStatus_Type.__name__ = "Bits"
_CoiOtnIfOTUStatus_Object = MibTableColumn
coiOtnIfOTUStatus = _CoiOtnIfOTUStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 16),
    _CoiOtnIfOTUStatus_Type()
)
coiOtnIfOTUStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnIfOTUStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnIfOTUStatus.setDescription("This object indicates the current defect status of the OTU layer on an OTN interface. noDefect(0): No defect. This bit will be set when none of the following defect bits are set. los(1): LOS (Loss Of Signal). This bit will be set when LOS defect is present. lof(2): LOF (Loss Of Frame). This bit will be set when LOF defect is present. lom(3): LOM (Loss Of Multiframe). This bit will be set when LOM defect is present. bdi(4): BDI (Backward Defect Indication). This bit will be set when BDI defect is present. tim(5): TIM (Trace Identifier Mismatch). This bit will be set when TIM defect is present. ais(6): AIS (Alarm Indication Signal). This bit will be set when AIS defect is present. fecMismatch(7): FecMismatch (Forward Error Correction Mismatch ). This bit will be set when FECMISMATCH defect is present. fecUncorrectedWord(8): fecUncorrectedWord (Forward Error Correction Uncorrected Word). This bit will be set when at least one Uncorrected Word is detected.")


class _CoiOtnIfODUStatus_Type(Bits):
    """Custom type coiOtnIfODUStatus based on Bits"""
    namedValues = NamedValues(
        *(("noDefect", 0),
          ("oci", 1),
          ("lck", 2),
          ("tim", 3),
          ("bdi", 4),
          ("ais", 5))
    )

_CoiOtnIfODUStatus_Type.__name__ = "Bits"
_CoiOtnIfODUStatus_Object = MibTableColumn
coiOtnIfODUStatus = _CoiOtnIfODUStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 1, 1, 1, 17),
    _CoiOtnIfODUStatus_Type()
)
coiOtnIfODUStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnIfODUStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnIfODUStatus.setDescription("This object indicates the current defect status of the ODU layer on an OTN interface. noDefect(0): No Defect. This bit will be set when none of the following defect bits are set. oci(1): OCI (Open Connection Indication). This bit will be set when OCI defect is present. lck(2): LCK (Locked). This bit will be set when OCI defect is present. tim(3): TIM (Trace Identifier Mismatch). This bit will be set when TIM defect is present. bdi(4): BDI (Backward Defect Indication). This bit will be set when BDI defect is present. ais(5): AIS (Alarm Indication Signal). This bit will be set when AIS defect is present.")
_CoiDwdmIfOtn_ObjectIdentity = ObjectIdentity
coiDwdmIfOtn = _CoiDwdmIfOtn_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2)
)
_CoiOtnNearEndThresholdsTable_Object = MibTable
coiOtnNearEndThresholdsTable = _CoiOtnNearEndThresholdsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 1)
)
if mibBuilder.loadTexts:
    coiOtnNearEndThresholdsTable.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndThresholdsTable.setDescription("This table provides objects for configuring OTN ( G.709 ) near end error thresholds on interfaces of ifType opticalChannel (195).")
_CoiOtnNearEndThresholdsEntry_Object = MibTableRow
coiOtnNearEndThresholdsEntry = _CoiOtnNearEndThresholdsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 1, 1)
)
coiOtnNearEndThresholdsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnNearEndThreshIntervalType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnNearEndThreshMonType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnNearEndThresholdType"),
)
if mibBuilder.loadTexts:
    coiOtnNearEndThresholdsEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndThresholdsEntry.setDescription("An entry containing management information for configuration of performance monitoring thresholds for a given monitor and threshold type. Entries can be created for interfaces with ifType of opticalChannel(195). Thresholds are created/destroyed through the entry's RowStatus object semantics. The coiOtnNearEndThreshIntervalType defines the time interval over which the data being monitored is accumulated for which the threshold is to be applied. The coiOtnNearEndThreshMonType defines the type of statistics to which the threshold applies. The coiOtnNearEndThresholdType defines the specific threshold type value, which the threshold refers to.")
_CoiOtnNearEndThreshIntervalType_Type = CoiIntervalType
_CoiOtnNearEndThreshIntervalType_Object = MibTableColumn
coiOtnNearEndThreshIntervalType = _CoiOtnNearEndThreshIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 1, 1, 1),
    _CoiOtnNearEndThreshIntervalType_Type()
)
coiOtnNearEndThreshIntervalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshIntervalType.setDescription("This object specifies the interval type during which the performance statistics were accumulated.")
_CoiOtnNearEndThreshMonType_Type = CoiMonitorType
_CoiOtnNearEndThreshMonType_Object = MibTableColumn
coiOtnNearEndThreshMonType = _CoiOtnNearEndThreshMonType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 1, 1, 2),
    _CoiOtnNearEndThreshMonType_Type()
)
coiOtnNearEndThreshMonType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshMonType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshMonType.setDescription("This object gives the type of performance monitoring for which the threshold is being set.")
_CoiOtnNearEndThresholdType_Type = CoiOtnThresholdType
_CoiOtnNearEndThresholdType_Object = MibTableColumn
coiOtnNearEndThresholdType = _CoiOtnNearEndThresholdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 1, 1, 3),
    _CoiOtnNearEndThresholdType_Type()
)
coiOtnNearEndThresholdType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnNearEndThresholdType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndThresholdType.setDescription("This object gives the type of Error Threshold that is being set.")
_CoiOtnNearEndThreshValue_Type = Unsigned32
_CoiOtnNearEndThreshValue_Object = MibTableColumn
coiOtnNearEndThreshValue = _CoiOtnNearEndThreshValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 1, 1, 4),
    _CoiOtnNearEndThreshValue_Type()
)
coiOtnNearEndThreshValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshValue.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshValue.setDescription("This object is used to set the near end threshold value for the given threshold type as identified by coiOtnNearEndThresholdType For esr(Error Seconds Ratio), sesr(Severely Errored Seconds Ratio), bber(Background Block Errored Seconds Ratio), value displayed is multiplied by 10^5.")


class _CoiOtnNearEndThreshStorageType_Type(StorageType):
    """Custom type coiOtnNearEndThreshStorageType based on StorageType"""
    defaultValue = 3


_CoiOtnNearEndThreshStorageType_Type.__name__ = "StorageType"
_CoiOtnNearEndThreshStorageType_Object = MibTableColumn
coiOtnNearEndThreshStorageType = _CoiOtnNearEndThreshStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 1, 1, 5),
    _CoiOtnNearEndThreshStorageType_Type()
)
coiOtnNearEndThreshStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshStorageType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshStorageType.setDescription("The storage type for this conceptual row.")
_CoiOtnNearEndThreshStatus_Type = RowStatus
_CoiOtnNearEndThreshStatus_Object = MibTableColumn
coiOtnNearEndThreshStatus = _CoiOtnNearEndThreshStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 1, 1, 6),
    _CoiOtnNearEndThreshStatus_Type()
)
coiOtnNearEndThreshStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndThreshStatus.setDescription("This object controls the creation and deletion of a conceptual row in this table. The value of this object has no effect on whether other objects in this conceptual row can be modified. A conceptual row can not be made active until the coiOtnNearEndThreshValue has been set to a valid threshold value.")
_CoiOtnFarEndThresholdsTable_Object = MibTable
coiOtnFarEndThresholdsTable = _CoiOtnFarEndThresholdsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 2)
)
if mibBuilder.loadTexts:
    coiOtnFarEndThresholdsTable.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndThresholdsTable.setDescription("This table provides objects for configuring OTN ( G.709 ) thresholds for far end of interfaces of ifType opticalChannel(195).")
_CoiOtnFarEndThresholdsEntry_Object = MibTableRow
coiOtnFarEndThresholdsEntry = _CoiOtnFarEndThresholdsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 2, 1)
)
coiOtnFarEndThresholdsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnFarEndThreshIntervalType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnFarEndThreshMonType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnFarEndThresholdType"),
)
if mibBuilder.loadTexts:
    coiOtnFarEndThresholdsEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndThresholdsEntry.setDescription("An entry containing managment information for configuration of far end performance monitoring thresholds for a given monitor and threshold type. Entries can be created for interfaces with ifType of opticalChannel(195). Thresholds are created/destroyed through the entry's RowStatus object semantics. The coiOtnFarEndThreshIntervalType defines the time interval over which the data being monitored is accumulated for which the threshold is to be applied. The coiOtnFarEndThreshMonType defines the type of statistics to which the threshold applies. The coiOtnFarEndThresholdType defines the specific threshold type value, which the threshold refers to.")
_CoiOtnFarEndThreshIntervalType_Type = CoiIntervalType
_CoiOtnFarEndThreshIntervalType_Object = MibTableColumn
coiOtnFarEndThreshIntervalType = _CoiOtnFarEndThreshIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 2, 1, 1),
    _CoiOtnFarEndThreshIntervalType_Type()
)
coiOtnFarEndThreshIntervalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshIntervalType.setDescription("This object gives the interval type during which the performance statistics were accumulated in the far end of the interface.")
_CoiOtnFarEndThreshMonType_Type = CoiMonitorType
_CoiOtnFarEndThreshMonType_Object = MibTableColumn
coiOtnFarEndThreshMonType = _CoiOtnFarEndThreshMonType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 2, 1, 2),
    _CoiOtnFarEndThreshMonType_Type()
)
coiOtnFarEndThreshMonType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshMonType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshMonType.setDescription("This object gives specify the type of monitoring for which threshold is being set on interfaces in the far end of the interface .")
_CoiOtnFarEndThresholdType_Type = CoiOtnThresholdType
_CoiOtnFarEndThresholdType_Object = MibTableColumn
coiOtnFarEndThresholdType = _CoiOtnFarEndThresholdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 2, 1, 3),
    _CoiOtnFarEndThresholdType_Type()
)
coiOtnFarEndThresholdType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnFarEndThresholdType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndThresholdType.setDescription("This object gives the type of Error Threshold that is being set on far end interfaces of ifType opticalChannel (195).")
_CoiOtnFarEndThreshValue_Type = Unsigned32
_CoiOtnFarEndThreshValue_Object = MibTableColumn
coiOtnFarEndThreshValue = _CoiOtnFarEndThreshValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 2, 1, 4),
    _CoiOtnFarEndThreshValue_Type()
)
coiOtnFarEndThreshValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshValue.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshValue.setDescription("This object is used to set the far end threshold value for the given threshold type as identified by the index coiOtnFarEndThresholdType.For esr(Error Seconds Ratio), sesr(Severely Errored Seconds Ratio), bber(Background Block Errored Seconds Ratio), value displayed is multiplied by 10^5.")


class _CoiOtnFarEndThreshStorageType_Type(StorageType):
    """Custom type coiOtnFarEndThreshStorageType based on StorageType"""
    defaultValue = 3


_CoiOtnFarEndThreshStorageType_Type.__name__ = "StorageType"
_CoiOtnFarEndThreshStorageType_Object = MibTableColumn
coiOtnFarEndThreshStorageType = _CoiOtnFarEndThreshStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 2, 1, 5),
    _CoiOtnFarEndThreshStorageType_Type()
)
coiOtnFarEndThreshStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshStorageType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshStorageType.setDescription("The storage type for this conceptual row.")
_CoiOtnFarEndThreshStatus_Type = RowStatus
_CoiOtnFarEndThreshStatus_Object = MibTableColumn
coiOtnFarEndThreshStatus = _CoiOtnFarEndThreshStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 2, 1, 6),
    _CoiOtnFarEndThreshStatus_Type()
)
coiOtnFarEndThreshStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndThreshStatus.setDescription("This object controls the creation and deletion of a conceptual row in this table. The value of this object has no effect on whether other objects in this conceptual row can be modified. A conceptual row can not be made active until the coiOtnFarEndThreshValue has been set to valid threshold value.")
_CoiOtnNearEndCurrentTable_Object = MibTable
coiOtnNearEndCurrentTable = _CoiOtnNearEndCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3)
)
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentTable.setDescription("This table contains the cumulative OTN (G.709) PM statistics for the near end of interfaces of ifType opticalChannel(195). The statistics are for the current interval of interval type identified by coiOtnNearEndCurIntervalType. The current PM statistics is the accumlated statistics for the time period defined by the interval type.")
_CoiOtnNearEndCurrentEntry_Object = MibTableRow
coiOtnNearEndCurrentEntry = _CoiOtnNearEndCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1)
)
coiOtnNearEndCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnNearEndCurIntervalType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentMonType"),
)
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentEntry.setDescription("An entry containing management information on near end error/statistics counters such as Failure Counts, Errored Seconds...etc in the current interval")
_CoiOtnNearEndCurIntervalType_Type = CoiIntervalType
_CoiOtnNearEndCurIntervalType_Object = MibTableColumn
coiOtnNearEndCurIntervalType = _CoiOtnNearEndCurIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 1),
    _CoiOtnNearEndCurIntervalType_Type()
)
coiOtnNearEndCurIntervalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnNearEndCurIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurIntervalType.setDescription("This object gives the interval type during which the near end performance statistics are accumulated.")
_CoiOtnNearEndCurrentMonType_Type = CoiMonitorType
_CoiOtnNearEndCurrentMonType_Object = MibTableColumn
coiOtnNearEndCurrentMonType = _CoiOtnNearEndCurrentMonType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 2),
    _CoiOtnNearEndCurrentMonType_Type()
)
coiOtnNearEndCurrentMonType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentMonType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentMonType.setDescription("This object gives the part of optical network for which the near end OTN performance statistics are being monitored.")
_CoiOtnNearEndCurrentFCs_Type = Counter32
_CoiOtnNearEndCurrentFCs_Object = MibTableColumn
coiOtnNearEndCurrentFCs = _CoiOtnNearEndCurrentFCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 3),
    _CoiOtnNearEndCurrentFCs_Type()
)
coiOtnNearEndCurrentFCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentFCs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentFCs.setReference("ITU - T Recommendation G.826")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentFCs.setDescription("The counter associated with the number of failures encountered on the near end of interface in the current interval of type coiOtnNearEndCurIntervalType.")
_CoiOtnNearEndCurrentESs_Type = Counter32
_CoiOtnNearEndCurrentESs_Object = MibTableColumn
coiOtnNearEndCurrentESs = _CoiOtnNearEndCurrentESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 4),
    _CoiOtnNearEndCurrentESs_Type()
)
coiOtnNearEndCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentESs.setReference("ITU - T Recommendation G.826 Section 4.6.1")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentESs.setDescription("The counter associated with the number of Errored Seconds encountered on near end of interface in the current interval of type coiOtnNearEndCurIntervalType.")
_CoiOtnNearEndCurrentSESs_Type = Counter32
_CoiOtnNearEndCurrentSESs_Object = MibTableColumn
coiOtnNearEndCurrentSESs = _CoiOtnNearEndCurrentSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 5),
    _CoiOtnNearEndCurrentSESs_Type()
)
coiOtnNearEndCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentSESs.setReference("ITU - T Recommendation G.826 Section 4.6.2")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered on the near end of interface in the current interval of type coiOtnNearEndCurIntervalType.")
_CoiOtnNearEndCurrentUASs_Type = Counter32
_CoiOtnNearEndCurrentUASs_Object = MibTableColumn
coiOtnNearEndCurrentUASs = _CoiOtnNearEndCurrentUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 6),
    _CoiOtnNearEndCurrentUASs_Type()
)
coiOtnNearEndCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentUASs.setReference("ITU - T Recommendation G.826")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered on the near end of interface in the current interval of type coiOtnNearEndCurIntervalType.")
_CoiOtnNearEndCurrentBBEs_Type = Counter32
_CoiOtnNearEndCurrentBBEs_Object = MibTableColumn
coiOtnNearEndCurrentBBEs = _CoiOtnNearEndCurrentBBEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 7),
    _CoiOtnNearEndCurrentBBEs_Type()
)
coiOtnNearEndCurrentBBEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentBBEs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentBBEs.setReference("ITU - T Recommendation G.826 Section 4.5.4")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentBBEs.setDescription("The counter associated with the number of Background Block Errors encountered on the near end of interface in the current interval of type coiOtnNearEndCurIntervalType.")
_CoiOtnNearEndCurrentESRs_Type = Counter32
_CoiOtnNearEndCurrentESRs_Object = MibTableColumn
coiOtnNearEndCurrentESRs = _CoiOtnNearEndCurrentESRs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 8),
    _CoiOtnNearEndCurrentESRs_Type()
)
coiOtnNearEndCurrentESRs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentESRs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentESRs.setReference("ITU - T Recommendation G.826 Section 4.7.1")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentESRs.setDescription("The counter associated with the Errored Seconds Ratio on the near end of interface in the current interval of type coiOtnNearEndCurIntervalType. Display value multiplied by 10^5.")
_CoiOtnNearEndCurrentSESRs_Type = Counter32
_CoiOtnNearEndCurrentSESRs_Object = MibTableColumn
coiOtnNearEndCurrentSESRs = _CoiOtnNearEndCurrentSESRs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 9),
    _CoiOtnNearEndCurrentSESRs_Type()
)
coiOtnNearEndCurrentSESRs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentSESRs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentSESRs.setReference("ITU - T Recommendation G.826 Section 4.7.2")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentSESRs.setDescription("The counter associated with the Severely Errored Seconds ratio on the near end of interface in current interval of type coiOtnNearEndCurIntervalType. Display value multiplied by 10^5.")
_CoiOtnNearEndCurrentBBERs_Type = Counter32
_CoiOtnNearEndCurrentBBERs_Object = MibTableColumn
coiOtnNearEndCurrentBBERs = _CoiOtnNearEndCurrentBBERs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 3, 1, 10),
    _CoiOtnNearEndCurrentBBERs_Type()
)
coiOtnNearEndCurrentBBERs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentBBERs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentBBERs.setReference("ITU - T Recommendation G.826 Section 4.7.3")
if mibBuilder.loadTexts:
    coiOtnNearEndCurrentBBERs.setDescription("The counter associated with the Background Block Errors ratio on the near end of interface in current interval of type coiOtnNearEndCurIntervalType. Display value multiplied by 10^5.")
_CoiOtnFarEndCurrentTable_Object = MibTable
coiOtnFarEndCurrentTable = _CoiOtnFarEndCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4)
)
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentTable.setDescription("This table contains the cumulative OTN (G.709) PM stats for the far end of interfaces of ifType opticalChannel(195). The statistics are for the current interval of interval type identified by coiOtnFarEndCurIntervalType. The current PM statistics is the accumlated statistics for the time period defined by the interval type.")
_CoiOtnFarEndCurrentEntry_Object = MibTableRow
coiOtnFarEndCurrentEntry = _CoiOtnFarEndCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1)
)
coiOtnFarEndCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnFarEndCurIntervalType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentMonType"),
)
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentEntry.setDescription("An entry containing managment information on far end error/statistics counters such as Failure Counts, Errored Seconds...etc in the current interval")
_CoiOtnFarEndCurIntervalType_Type = CoiIntervalType
_CoiOtnFarEndCurIntervalType_Object = MibTableColumn
coiOtnFarEndCurIntervalType = _CoiOtnFarEndCurIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 1),
    _CoiOtnFarEndCurIntervalType_Type()
)
coiOtnFarEndCurIntervalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnFarEndCurIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurIntervalType.setDescription("This object gives the interval type during which the performance statistics are accumulated in the far end of the interface.")
_CoiOtnFarEndCurrentMonType_Type = CoiMonitorType
_CoiOtnFarEndCurrentMonType_Object = MibTableColumn
coiOtnFarEndCurrentMonType = _CoiOtnFarEndCurrentMonType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 2),
    _CoiOtnFarEndCurrentMonType_Type()
)
coiOtnFarEndCurrentMonType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentMonType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentMonType.setDescription("This object gives the part of optical network for which far end OTN performance statistics are being monitored.")
_CoiOtnFarEndCurrentFCs_Type = Counter32
_CoiOtnFarEndCurrentFCs_Object = MibTableColumn
coiOtnFarEndCurrentFCs = _CoiOtnFarEndCurrentFCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 3),
    _CoiOtnFarEndCurrentFCs_Type()
)
coiOtnFarEndCurrentFCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentFCs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentFCs.setReference("ITU - T Recommendation G.826")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentFCs.setDescription("The counter associated with the number of failures encountered on far end of interface in current interval of type coiOtnFarEndCurIntervalType.")
_CoiOtnFarEndCurrentESs_Type = Counter32
_CoiOtnFarEndCurrentESs_Object = MibTableColumn
coiOtnFarEndCurrentESs = _CoiOtnFarEndCurrentESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 4),
    _CoiOtnFarEndCurrentESs_Type()
)
coiOtnFarEndCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentESs.setReference("ITU - T Recommendation G.826 Section 4.6.1")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentESs.setDescription("The counter associated with the number of Errored Seconds encountered on far end of interface in current interval of type coiOtnFarEndCurIntervalType.")
_CoiOtnFarEndCurrentSESs_Type = Counter32
_CoiOtnFarEndCurrentSESs_Object = MibTableColumn
coiOtnFarEndCurrentSESs = _CoiOtnFarEndCurrentSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 5),
    _CoiOtnFarEndCurrentSESs_Type()
)
coiOtnFarEndCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentSESs.setReference("ITU - T Recommendation G.826 Section 4.6.2")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered on far end of interface in the current interval of type coiOtnFarEndCurIntervalType.")
_CoiOtnFarEndCurrentUASs_Type = Counter32
_CoiOtnFarEndCurrentUASs_Object = MibTableColumn
coiOtnFarEndCurrentUASs = _CoiOtnFarEndCurrentUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 6),
    _CoiOtnFarEndCurrentUASs_Type()
)
coiOtnFarEndCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentUASs.setReference("ITU - T Recommendation G.826")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered on far end of interface in the current interval of type coiOtnFarEndCurIntervalType.")
_CoiOtnFarEndCurrentBBEs_Type = Counter32
_CoiOtnFarEndCurrentBBEs_Object = MibTableColumn
coiOtnFarEndCurrentBBEs = _CoiOtnFarEndCurrentBBEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 7),
    _CoiOtnFarEndCurrentBBEs_Type()
)
coiOtnFarEndCurrentBBEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentBBEs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentBBEs.setReference("ITU - T Recommendation G.826 Section 4.5.4")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentBBEs.setDescription("The counter associated with the number of Background Block Errors encountered on far end of interface in the current interval of type coiOtnFarEndCurIntervalType.")
_CoiOtnFarEndCurrentESRs_Type = Counter32
_CoiOtnFarEndCurrentESRs_Object = MibTableColumn
coiOtnFarEndCurrentESRs = _CoiOtnFarEndCurrentESRs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 8),
    _CoiOtnFarEndCurrentESRs_Type()
)
coiOtnFarEndCurrentESRs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentESRs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentESRs.setReference("ITU - T Recommendation G.826 Section 4.7.1")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentESRs.setDescription("The counter associated with the Errored Seconds Ratio on far end of interface in the current interval of type coiOtnFarEndCurIntervalType. Display value multiplied by 10^5.")
_CoiOtnFarEndCurrentSESRs_Type = Counter32
_CoiOtnFarEndCurrentSESRs_Object = MibTableColumn
coiOtnFarEndCurrentSESRs = _CoiOtnFarEndCurrentSESRs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 9),
    _CoiOtnFarEndCurrentSESRs_Type()
)
coiOtnFarEndCurrentSESRs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentSESRs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentSESRs.setReference("ITU - T Recommendation G.826 Section 4.7.2")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentSESRs.setDescription("The counter associated with the Severely Errored Seconds ratio on far end of interface in the current interval of type coiOtnFarEndCurIntervalType. Display value multiplied by 10^5.")
_CoiOtnFarEndCurrentBBERs_Type = Counter32
_CoiOtnFarEndCurrentBBERs_Object = MibTableColumn
coiOtnFarEndCurrentBBERs = _CoiOtnFarEndCurrentBBERs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 4, 1, 10),
    _CoiOtnFarEndCurrentBBERs_Type()
)
coiOtnFarEndCurrentBBERs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentBBERs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentBBERs.setReference("ITU - T Recommendation G.826 Section 4.7.3")
if mibBuilder.loadTexts:
    coiOtnFarEndCurrentBBERs.setDescription("The counter associated with the Background Block Errors ratio on far end of interface in the current interval of type coiOtnFarEndCurIntervalType. Display value multiplied by 10^5.")
_CoiOtnNearEndIntervalTable_Object = MibTable
coiOtnNearEndIntervalTable = _CoiOtnNearEndIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5)
)
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalTable.setDescription("This table contains historical cumulative OTN (G.709) PM stats for the near end of interfaces of ifType opticalChannel(195), for the interval type identified by the index coiOtnNearEndIntervalType and the interval number as identified by the index coiOtnNearEndIntervalNum. The PM statistics is the accumlated stats for the time period defined by the interval type in the time interval as defined by interval number.")
_CoiOtnNearEndIntervalEntry_Object = MibTableRow
coiOtnNearEndIntervalEntry = _CoiOtnNearEndIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1)
)
coiOtnNearEndIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalMonType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalNum"),
)
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalEntry.setDescription("An entry containing management information on near end error/statistics counters such as Failure Counts, Errored Seconds...etc in the given interval.")
_CoiOtnNearEndIntervalType_Type = CoiIntervalType
_CoiOtnNearEndIntervalType_Object = MibTableColumn
coiOtnNearEndIntervalType = _CoiOtnNearEndIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 1),
    _CoiOtnNearEndIntervalType_Type()
)
coiOtnNearEndIntervalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalType.setDescription("This object gives the interval type during which the performance statistics are accumulated.")
_CoiOtnNearEndIntervalMonType_Type = CoiMonitorType
_CoiOtnNearEndIntervalMonType_Object = MibTableColumn
coiOtnNearEndIntervalMonType = _CoiOtnNearEndIntervalMonType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 2),
    _CoiOtnNearEndIntervalMonType_Type()
)
coiOtnNearEndIntervalMonType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalMonType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalMonType.setDescription("This object gives the part of optical network for which near end OTN performance statistics are being monitored.")


class _CoiOtnNearEndIntervalNum_Type(Integer32):
    """Custom type coiOtnNearEndIntervalNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CoiOtnNearEndIntervalNum_Type.__name__ = "Integer32"
_CoiOtnNearEndIntervalNum_Object = MibTableColumn
coiOtnNearEndIntervalNum = _CoiOtnNearEndIntervalNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 3),
    _CoiOtnNearEndIntervalNum_Type()
)
coiOtnNearEndIntervalNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalNum.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalNum.setDescription("This object identifies the interval for which the set of near end OTN performance values is available. The interval identified by 1 is the most recent 15 minute or 24 hour interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_CoiOtnNearEndIntervalFCs_Type = Counter32
_CoiOtnNearEndIntervalFCs_Object = MibTableColumn
coiOtnNearEndIntervalFCs = _CoiOtnNearEndIntervalFCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 4),
    _CoiOtnNearEndIntervalFCs_Type()
)
coiOtnNearEndIntervalFCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalFCs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalFCs.setReference("ITU - T Recommendation G.826.")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalFCs.setDescription("The counter associated with the number of failures encountered on the near end of interface in the interval identified by coiOtnNearEndIntervalType and coiOtnNearEndIntervalNum.")
_CoiOtnNearEndIntervalESs_Type = Counter32
_CoiOtnNearEndIntervalESs_Object = MibTableColumn
coiOtnNearEndIntervalESs = _CoiOtnNearEndIntervalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 5),
    _CoiOtnNearEndIntervalESs_Type()
)
coiOtnNearEndIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalESs.setReference("ITU - T Recommendation G.826 Section 4.6.1")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalESs.setDescription("The counter associated with the number of Errored Seconds encountered on the near end of interface in the interval identified by coiOtnNearEndIntervalType and coiOtnNearEndIntervalNum.")
_CoiOtnNearEndIntervalSESs_Type = Counter32
_CoiOtnNearEndIntervalSESs_Object = MibTableColumn
coiOtnNearEndIntervalSESs = _CoiOtnNearEndIntervalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 6),
    _CoiOtnNearEndIntervalSESs_Type()
)
coiOtnNearEndIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalSESs.setReference("ITU - T Recommendation G.826 Section 4.6.2")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered on the near end of interface in the interval identified by coiOtnNearEndIntervalType and coiOtnNearEndIntervalNum.")
_CoiOtnNearEndIntervalUASs_Type = Counter32
_CoiOtnNearEndIntervalUASs_Object = MibTableColumn
coiOtnNearEndIntervalUASs = _CoiOtnNearEndIntervalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 7),
    _CoiOtnNearEndIntervalUASs_Type()
)
coiOtnNearEndIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalUASs.setReference("ITU - T Recommendation G.826.")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered on the near end of interface in the interval identified by coiOtnNearEndIntervalType and coiOtnNearEndIntervalNum.")
_CoiOtnNearEndIntervalBBEs_Type = Counter32
_CoiOtnNearEndIntervalBBEs_Object = MibTableColumn
coiOtnNearEndIntervalBBEs = _CoiOtnNearEndIntervalBBEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 8),
    _CoiOtnNearEndIntervalBBEs_Type()
)
coiOtnNearEndIntervalBBEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalBBEs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalBBEs.setReference("ITU - T Recommendation G.826 Section 4.5.4")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalBBEs.setDescription("The counter associated with the number of Background Block Errors encountered on the near end of interface in the interval identified by coiOtnNearEndIntervalType and coiOtnNearEndIntervalNum.")
_CoiOtnNearEndIntervalESRs_Type = Counter32
_CoiOtnNearEndIntervalESRs_Object = MibTableColumn
coiOtnNearEndIntervalESRs = _CoiOtnNearEndIntervalESRs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 9),
    _CoiOtnNearEndIntervalESRs_Type()
)
coiOtnNearEndIntervalESRs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalESRs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalESRs.setReference("ITU - T Recommendation G.826 Section 4.7.1")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalESRs.setDescription("The counter associated with the Errored Seconds Ratio on the near end of interface in the interval identified by coiiOtnNearEndIntervalType and coiOtnNearEndIntervalNum. Display value multiplied by 10^5.")
_CoiOtnNearEndIntervalSESRs_Type = Counter32
_CoiOtnNearEndIntervalSESRs_Object = MibTableColumn
coiOtnNearEndIntervalSESRs = _CoiOtnNearEndIntervalSESRs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 10),
    _CoiOtnNearEndIntervalSESRs_Type()
)
coiOtnNearEndIntervalSESRs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalSESRs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalSESRs.setReference("ITU - T Recommendation G.826 Section 4.7.2")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalSESRs.setDescription("The counter associated with the Severely Errored Seconds ratio on the near end of interface in the interval identified by coiOtnNearEndIntervalType and coiOtnNearEndIntervalNum. Display value multiplied by 10^5.")
_CoiOtnNearEndIntervalBBERs_Type = Counter32
_CoiOtnNearEndIntervalBBERs_Object = MibTableColumn
coiOtnNearEndIntervalBBERs = _CoiOtnNearEndIntervalBBERs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 11),
    _CoiOtnNearEndIntervalBBERs_Type()
)
coiOtnNearEndIntervalBBERs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalBBERs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalBBERs.setReference("ITU - T Recommendation G.826 Section 4.7.2")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalBBERs.setDescription("The counter associated with the Background Block Errors ratio on the near end of interface in the interval identified by coiOtnNearEndIntervalType and coiOtnNearEndIntervalNum. Display value multiplied by 10^5.")
_CoiOtnNearEndIntervalValidData_Type = TruthValue
_CoiOtnNearEndIntervalValidData_Object = MibTableColumn
coiOtnNearEndIntervalValidData = _CoiOtnNearEndIntervalValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 5, 1, 12),
    _CoiOtnNearEndIntervalValidData_Type()
)
coiOtnNearEndIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnNearEndIntervalValidData.setDescription("This variable indicates if the data for the interval identified by coiOtnNearEndIntervalType and coiOtnNearEndIntervalNum is valid.")
_CoiOtnFarEndIntervalTable_Object = MibTable
coiOtnFarEndIntervalTable = _CoiOtnFarEndIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6)
)
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalTable.setDescription("This table contains historical cumulative OTN (G.709) PM stats for the far end interfaces of ifType opticalChannel(195), for the interval type identified by the index coiOtnFarEndIntervalType and the interval number as identified by coiOtnFarEndIntervalNum. The PM statistics is the accumlated stats for the time period defined by the interval type in the time interval as defined by interval number.")
_CoiOtnFarEndIntervalEntry_Object = MibTableRow
coiOtnFarEndIntervalEntry = _CoiOtnFarEndIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1)
)
coiOtnFarEndIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalMonType"),
    (0, "CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalNum"),
)
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalEntry.setDescription("An entry containing managment information on far end error/statistics counters such as Failure Counts, Errored Seconds...etc in the given interval")
_CoiOtnFarEndIntervalType_Type = CoiIntervalType
_CoiOtnFarEndIntervalType_Object = MibTableColumn
coiOtnFarEndIntervalType = _CoiOtnFarEndIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 1),
    _CoiOtnFarEndIntervalType_Type()
)
coiOtnFarEndIntervalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalType.setDescription("This object gives the interval type during which the far end performance statistics are accumulated.")
_CoiOtnFarEndIntervalMonType_Type = CoiMonitorType
_CoiOtnFarEndIntervalMonType_Object = MibTableColumn
coiOtnFarEndIntervalMonType = _CoiOtnFarEndIntervalMonType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 2),
    _CoiOtnFarEndIntervalMonType_Type()
)
coiOtnFarEndIntervalMonType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalMonType.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalMonType.setDescription("This object gives the part of optical network for which far end OTN performance statistics are being monitored.")


class _CoiOtnFarEndIntervalNum_Type(Integer32):
    """Custom type coiOtnFarEndIntervalNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CoiOtnFarEndIntervalNum_Type.__name__ = "Integer32"
_CoiOtnFarEndIntervalNum_Object = MibTableColumn
coiOtnFarEndIntervalNum = _CoiOtnFarEndIntervalNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 3),
    _CoiOtnFarEndIntervalNum_Type()
)
coiOtnFarEndIntervalNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalNum.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalNum.setDescription("This object identifies the interval for which the set of far end OTN performance values for this interface is available. The interval identified by 1 is the most recent 15 minute or 24 hour interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_CoiOtnFarEndIntervalFCs_Type = Counter32
_CoiOtnFarEndIntervalFCs_Object = MibTableColumn
coiOtnFarEndIntervalFCs = _CoiOtnFarEndIntervalFCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 4),
    _CoiOtnFarEndIntervalFCs_Type()
)
coiOtnFarEndIntervalFCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalFCs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalFCs.setReference("ITU - T Recommendation G.826")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalFCs.setDescription("The counter associated with the number of Failures encountered on the far end of interface in the interval identified by coiOtnFarEndIntervalType and coiOtnFarEndIntervalNum.")
_CoiOtnFarEndIntervalESs_Type = Counter32
_CoiOtnFarEndIntervalESs_Object = MibTableColumn
coiOtnFarEndIntervalESs = _CoiOtnFarEndIntervalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 5),
    _CoiOtnFarEndIntervalESs_Type()
)
coiOtnFarEndIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalESs.setReference("ITU - T Recommendation G.826 Section 4.6.1")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalESs.setDescription("The counter associated with the number of Errored Seconds encountered on far end of interface in the interval identified by coiOtnFarEndIntervalType and coiOtnFarEndIntervalNum.")
_CoiOtnFarEndIntervalSESs_Type = Counter32
_CoiOtnFarEndIntervalSESs_Object = MibTableColumn
coiOtnFarEndIntervalSESs = _CoiOtnFarEndIntervalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 6),
    _CoiOtnFarEndIntervalSESs_Type()
)
coiOtnFarEndIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalSESs.setReference("ITU - T Recommendation G.826 Section 4.6.2")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered on far end interface in the interval identified by coiOtnFarEndIntervalType and coiOtnFarEndIntervalNum.")
_CoiOtnFarEndIntervalUASs_Type = Counter32
_CoiOtnFarEndIntervalUASs_Object = MibTableColumn
coiOtnFarEndIntervalUASs = _CoiOtnFarEndIntervalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 7),
    _CoiOtnFarEndIntervalUASs_Type()
)
coiOtnFarEndIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalUASs.setReference("ITU - T Recommendation G.826")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered on far end of interface in the interval identified by coiOtnFarEndIntervalType and coiOtnFarEndIntervalNum.")
_CoiOtnFarEndIntervalBBEs_Type = Counter32
_CoiOtnFarEndIntervalBBEs_Object = MibTableColumn
coiOtnFarEndIntervalBBEs = _CoiOtnFarEndIntervalBBEs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 8),
    _CoiOtnFarEndIntervalBBEs_Type()
)
coiOtnFarEndIntervalBBEs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalBBEs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalBBEs.setReference("ITU - T Recommendation G.826 Section 4.5.4")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalBBEs.setDescription("The counter associated with the number of Background Block Errors encountered on far end of interface in the interval identified by coiOtnFarEndIntervalType and coiOtnFarEndIntervalNum.")
_CoiOtnFarEndIntervalESRs_Type = Counter32
_CoiOtnFarEndIntervalESRs_Object = MibTableColumn
coiOtnFarEndIntervalESRs = _CoiOtnFarEndIntervalESRs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 9),
    _CoiOtnFarEndIntervalESRs_Type()
)
coiOtnFarEndIntervalESRs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalESRs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalESRs.setReference("ITU - T Recommendation G.826 Section 4.7.1")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalESRs.setDescription("The counter associated with the Errored Seconds Ratio on far end of interface in the interval identified by coiOtnFarEndIntervalType and coiOtnFarEndIntervalNum. Display value multiplied by 10^5.")
_CoiOtnFarEndIntervalSESRs_Type = Counter32
_CoiOtnFarEndIntervalSESRs_Object = MibTableColumn
coiOtnFarEndIntervalSESRs = _CoiOtnFarEndIntervalSESRs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 10),
    _CoiOtnFarEndIntervalSESRs_Type()
)
coiOtnFarEndIntervalSESRs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalSESRs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalSESRs.setReference("ITU - T Recommendation G.826 Section 4.7.2")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalSESRs.setDescription("The counter associated with the Severely Errored Seconds ratio on far end of interface in the interval identified by coiOtnFarEndIntervalType and coiOtnFarEndIntervalNum. Display value multiplied by 10^5.")
_CoiOtnFarEndIntervalBBERs_Type = Counter32
_CoiOtnFarEndIntervalBBERs_Object = MibTableColumn
coiOtnFarEndIntervalBBERs = _CoiOtnFarEndIntervalBBERs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 11),
    _CoiOtnFarEndIntervalBBERs_Type()
)
coiOtnFarEndIntervalBBERs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalBBERs.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalBBERs.setReference("ITU - T Recommendation G.826 Section 4.7.3")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalBBERs.setDescription("The counter associated with the Background Block Errors ratio on far end of interface in the interval identified by coiOtnFarEndIntervalType and coiOtnFarEndIntervalNum. Display value multiplied by 10^5.")
_CoiOtnFarEndIntervalValidData_Type = TruthValue
_CoiOtnFarEndIntervalValidData_Object = MibTableColumn
coiOtnFarEndIntervalValidData = _CoiOtnFarEndIntervalValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 6, 1, 12),
    _CoiOtnFarEndIntervalValidData_Type()
)
coiOtnFarEndIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalValidData.setReference("ITU - T Recommendation G.826 Section 4.7.2")
if mibBuilder.loadTexts:
    coiOtnFarEndIntervalValidData.setDescription("This variable indicates if the far end data for the interval identified by coiOtnFarEndIntervalType and coiOtnFarEndIntervalNum is valid.")
_CoiOtnIfNotifEnabled_Type = TruthValue
_CoiOtnIfNotifEnabled_Object = MibScalar
coiOtnIfNotifEnabled = _CoiOtnIfNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 2, 7),
    _CoiOtnIfNotifEnabled_Type()
)
coiOtnIfNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coiOtnIfNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    coiOtnIfNotifEnabled.setDescription("This object controls the generation of coiOtnIfOTUStatusChange and coiOtnIfODUStatusChange notifications. If the value of this object is 'true', then the generation of coiOtnIfOTUStatusChange and coiOtnIfODUStatusChange notifications is enabled. If the value of this object is 'false', then the generation of coiOtnIfOTUStatusChange and coiOtnIfODUStatusChange notifications is disabled.")
_CoiDwdmIfFEC_ObjectIdentity = ObjectIdentity
coiDwdmIfFEC = _CoiDwdmIfFEC_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3)
)
_CoiFECThresholdsTable_Object = MibTable
coiFECThresholdsTable = _CoiFECThresholdsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 1)
)
if mibBuilder.loadTexts:
    coiFECThresholdsTable.setStatus("current")
if mibBuilder.loadTexts:
    coiFECThresholdsTable.setDescription("This table contains the configurable thresholds for FEC ( Forward Error Correction ) statistics.")
_CoiFECThresholdsEntry_Object = MibTableRow
coiFECThresholdsEntry = _CoiFECThresholdsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 1, 1)
)
coiFECThresholdsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OTN-IF-MIB", "coiFECThreshIntervalType"),
    (0, "CISCO-OTN-IF-MIB", "coiFECThreshType"),
)
if mibBuilder.loadTexts:
    coiFECThresholdsEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiFECThresholdsEntry.setDescription("An entry containing management information for configuration of FEC thresholds. Entries can be created for ifIndices with an ifType of opticalChannel(195). Thresholds are created/destroyed, through the entry's RowStatus object semantics. The coiFECThreshIntervalType defines the time interval over which the data being monitored is accumulated for which the threshold is to be applied. The coiFECThreshType defines the specific threshold type value, which the threshold refers to.")
_CoiFECThreshIntervalType_Type = CoiIntervalType
_CoiFECThreshIntervalType_Object = MibTableColumn
coiFECThreshIntervalType = _CoiFECThreshIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 1, 1, 1),
    _CoiFECThreshIntervalType_Type()
)
coiFECThreshIntervalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiFECThreshIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiFECThreshIntervalType.setDescription("This object gives the type of the interval for which the thresholds are being set.")


class _CoiFECThreshType_Type(Integer32):
    """Custom type coiFECThreshType based on Integer32"""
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
        *(("bitErrCor", 1),
          ("byteErrcor", 2),
          ("zeroErrDet", 3),
          ("oneErrDet", 4),
          ("unCorWords", 5))
    )


_CoiFECThreshType_Type.__name__ = "Integer32"
_CoiFECThreshType_Object = MibTableColumn
coiFECThreshType = _CoiFECThreshType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 1, 1, 2),
    _CoiFECThreshType_Type()
)
coiFECThreshType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiFECThreshType.setStatus("current")
if mibBuilder.loadTexts:
    coiFECThreshType.setReference("ITU - T Recommendation G.8201 - Error performance parameters and objectives for multi-operator international paths within the Optical Transport Network (OTN). ITU - T Recommendation M.2140: Transport network event correlation.")
if mibBuilder.loadTexts:
    coiFECThreshType.setDescription("This object gives the type of the FEC Threshold that is being set. Valid values are - bitErrCor(1) : Bit Errors Corrected byteErrcor(2) : Byte Errors Corrected zeroErrDet(3) : Zero Bit Errors Detected oneErrDet(4) : One Bit Errors Detected unCorWords(5) : Un Correctable Words")
_CoiFECThreshValue_Type = Unsigned32
_CoiFECThreshValue_Object = MibTableColumn
coiFECThreshValue = _CoiFECThreshValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 1, 1, 3),
    _CoiFECThreshValue_Type()
)
coiFECThreshValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coiFECThreshValue.setStatus("current")
if mibBuilder.loadTexts:
    coiFECThreshValue.setDescription("This object is used for configuring the FEC threshold value for the given threshold type.")


class _CoiFECThreshStorageType_Type(StorageType):
    """Custom type coiFECThreshStorageType based on StorageType"""
    defaultValue = 3


_CoiFECThreshStorageType_Type.__name__ = "StorageType"
_CoiFECThreshStorageType_Object = MibTableColumn
coiFECThreshStorageType = _CoiFECThreshStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 1, 1, 4),
    _CoiFECThreshStorageType_Type()
)
coiFECThreshStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coiFECThreshStorageType.setStatus("current")
if mibBuilder.loadTexts:
    coiFECThreshStorageType.setDescription("The storage type for this conceptual row.")
_CoiFECThreshStatus_Type = RowStatus
_CoiFECThreshStatus_Object = MibTableColumn
coiFECThreshStatus = _CoiFECThreshStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 1, 1, 5),
    _CoiFECThreshStatus_Type()
)
coiFECThreshStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coiFECThreshStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiFECThreshStatus.setDescription("This object controls the creation and deletion of a conceptual row in this table.The RowStatus TC requires that this DESCRIPTION clause states under which circumstances other objects in this row can be modified. The value of this object has no effect on whether other objects in this conceptual row can be modified. A conceptual row can not be made active until atleast coiFECThreshValueLSB has been set to a valid threshold value.")
_CoiFECCurrentTable_Object = MibTable
coiFECCurrentTable = _CoiFECCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2)
)
if mibBuilder.loadTexts:
    coiFECCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentTable.setDescription("This table contains the cumulative FEC PM stats for the interfaces of ifType opticalChannel(195) for the current interval of interval type identified coiFECCurIntervalType.")
_CoiFECCurrentEntry_Object = MibTableRow
coiFECCurrentEntry = _CoiFECCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1)
)
coiFECCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OTN-IF-MIB", "coiFECCurIntervalType"),
)
if mibBuilder.loadTexts:
    coiFECCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentEntry.setDescription("An entry containing managment information on FEC related error/statistics counters such as Bit Errors Corrected, Byte Errors Corrected etc in the current interval.")
_CoiFECCurIntervalType_Type = CoiIntervalType
_CoiFECCurIntervalType_Object = MibTableColumn
coiFECCurIntervalType = _CoiFECCurIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 1),
    _CoiFECCurIntervalType_Type()
)
coiFECCurIntervalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiFECCurIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurIntervalType.setDescription("This object gives the interval type during which the FEC PM statistics have been collected.")
_CoiFECCurrentCorBitErrs_Type = Counter64
_CoiFECCurrentCorBitErrs_Object = MibTableColumn
coiFECCurrentCorBitErrs = _CoiFECCurrentCorBitErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 2),
    _CoiFECCurrentCorBitErrs_Type()
)
coiFECCurrentCorBitErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentCorBitErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentCorBitErrs.setDescription("The counter associated with the number of Bit Errors Corrected on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentCorByteErrs_Type = Counter64
_CoiFECCurrentCorByteErrs_Object = MibTableColumn
coiFECCurrentCorByteErrs = _CoiFECCurrentCorByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 3),
    _CoiFECCurrentCorByteErrs_Type()
)
coiFECCurrentCorByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentCorByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentCorByteErrs.setDescription("The counter associated with the number of Byte Errors Corrected on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentDetZeroErrs_Type = Counter64
_CoiFECCurrentDetZeroErrs_Object = MibTableColumn
coiFECCurrentDetZeroErrs = _CoiFECCurrentDetZeroErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 4),
    _CoiFECCurrentDetZeroErrs_Type()
)
coiFECCurrentDetZeroErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentDetZeroErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentDetZeroErrs.setDescription("The counter associated with the number of zero bit errors detected on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentDetOneErrs_Type = Counter64
_CoiFECCurrentDetOneErrs_Object = MibTableColumn
coiFECCurrentDetOneErrs = _CoiFECCurrentDetOneErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 5),
    _CoiFECCurrentDetOneErrs_Type()
)
coiFECCurrentDetOneErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentDetOneErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentDetOneErrs.setDescription("The counter associated with the number of one bit errors detected on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentUncorWords_Type = Counter64
_CoiFECCurrentUncorWords_Object = MibTableColumn
coiFECCurrentUncorWords = _CoiFECCurrentUncorWords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 6),
    _CoiFECCurrentUncorWords_Type()
)
coiFECCurrentUncorWords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentUncorWords.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentUncorWords.setDescription("The counter associated with the number of Uncorrectable Words encountered on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentPreFECMin_Type = SnmpAdminString
_CoiFECCurrentPreFECMin_Object = MibTableColumn
coiFECCurrentPreFECMin = _CoiFECCurrentPreFECMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 7),
    _CoiFECCurrentPreFECMin_Type()
)
coiFECCurrentPreFECMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentPreFECMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentPreFECMin.setDescription("The minimum value of PreFEC on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentPreFECMax_Type = SnmpAdminString
_CoiFECCurrentPreFECMax_Object = MibTableColumn
coiFECCurrentPreFECMax = _CoiFECCurrentPreFECMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 8),
    _CoiFECCurrentPreFECMax_Type()
)
coiFECCurrentPreFECMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentPreFECMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentPreFECMax.setDescription("The maximum value of PreFEC on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentPreFECAvg_Type = SnmpAdminString
_CoiFECCurrentPreFECAvg_Object = MibTableColumn
coiFECCurrentPreFECAvg = _CoiFECCurrentPreFECAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 9),
    _CoiFECCurrentPreFECAvg_Type()
)
coiFECCurrentPreFECAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentPreFECAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentPreFECAvg.setDescription("The average value of PreFEC on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentPostFECMin_Type = SnmpAdminString
_CoiFECCurrentPostFECMin_Object = MibTableColumn
coiFECCurrentPostFECMin = _CoiFECCurrentPostFECMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 10),
    _CoiFECCurrentPostFECMin_Type()
)
coiFECCurrentPostFECMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentPostFECMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentPostFECMin.setDescription("The minimum value of PostFEC on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentPostFECMax_Type = SnmpAdminString
_CoiFECCurrentPostFECMax_Object = MibTableColumn
coiFECCurrentPostFECMax = _CoiFECCurrentPostFECMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 11),
    _CoiFECCurrentPostFECMax_Type()
)
coiFECCurrentPostFECMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentPostFECMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentPostFECMax.setDescription("The maximum value of PostFEC on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentPostFECAvg_Type = SnmpAdminString
_CoiFECCurrentPostFECAvg_Object = MibTableColumn
coiFECCurrentPostFECAvg = _CoiFECCurrentPostFECAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 12),
    _CoiFECCurrentPostFECAvg_Type()
)
coiFECCurrentPostFECAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentPostFECAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentPostFECAvg.setDescription("The average value of PostFEC on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentQFactorMin_Type = SnmpAdminString
_CoiFECCurrentQFactorMin_Object = MibTableColumn
coiFECCurrentQFactorMin = _CoiFECCurrentQFactorMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 13),
    _CoiFECCurrentQFactorMin_Type()
)
coiFECCurrentQFactorMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentQFactorMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentQFactorMin.setDescription("The minimum value of QFactor on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentQFactorMax_Type = SnmpAdminString
_CoiFECCurrentQFactorMax_Object = MibTableColumn
coiFECCurrentQFactorMax = _CoiFECCurrentQFactorMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 14),
    _CoiFECCurrentQFactorMax_Type()
)
coiFECCurrentQFactorMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentQFactorMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentQFactorMax.setDescription("The maximum value of QFactor on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentQFactorAvg_Type = SnmpAdminString
_CoiFECCurrentQFactorAvg_Object = MibTableColumn
coiFECCurrentQFactorAvg = _CoiFECCurrentQFactorAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 15),
    _CoiFECCurrentQFactorAvg_Type()
)
coiFECCurrentQFactorAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentQFactorAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentQFactorAvg.setDescription("The average value of QFactor on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentQMarginMin_Type = SnmpAdminString
_CoiFECCurrentQMarginMin_Object = MibTableColumn
coiFECCurrentQMarginMin = _CoiFECCurrentQMarginMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 16),
    _CoiFECCurrentQMarginMin_Type()
)
coiFECCurrentQMarginMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentQMarginMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentQMarginMin.setDescription("The minimum value of QMargin on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentQMarginMax_Type = SnmpAdminString
_CoiFECCurrentQMarginMax_Object = MibTableColumn
coiFECCurrentQMarginMax = _CoiFECCurrentQMarginMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 17),
    _CoiFECCurrentQMarginMax_Type()
)
coiFECCurrentQMarginMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentQMarginMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentQMarginMax.setDescription("The maximum value of QMargin on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECCurrentQMarginAvg_Type = SnmpAdminString
_CoiFECCurrentQMarginAvg_Object = MibTableColumn
coiFECCurrentQMarginAvg = _CoiFECCurrentQMarginAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 2, 1, 18),
    _CoiFECCurrentQMarginAvg_Type()
)
coiFECCurrentQMarginAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECCurrentQMarginAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFECCurrentQMarginAvg.setDescription("The average value of QMargin on this interface in the current interval of type coiFECCurIntervalType.")
_CoiFECIntervalTable_Object = MibTable
coiFECIntervalTable = _CoiFECIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3)
)
if mibBuilder.loadTexts:
    coiFECIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalTable.setDescription("This table contains historical cumulative FEC PM stats for the interfaces of ifType opticalChannel(195), for the interval type identified by the index coiFECIntervalType and the interval number as identified by index coiFECIntervalNum. The PM statistics is the accumlated stats for the time period defined by the interval type in the time interval as defined by interval number.")
_CoiFECIntervalEntry_Object = MibTableRow
coiFECIntervalEntry = _CoiFECIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1)
)
coiFECIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OTN-IF-MIB", "coiFECIntervalType"),
    (0, "CISCO-OTN-IF-MIB", "coiFECIntervalNum"),
)
if mibBuilder.loadTexts:
    coiFECIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalEntry.setDescription("An entry containing managment information on FEC error/statistics counters such as Bit Errors Corrected, Byte Errors Corrected etc in the given interval.")
_CoiFECIntervalType_Type = CoiIntervalType
_CoiFECIntervalType_Object = MibTableColumn
coiFECIntervalType = _CoiFECIntervalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 1),
    _CoiFECIntervalType_Type()
)
coiFECIntervalType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiFECIntervalType.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalType.setDescription("This object gives the type of interval for which the FEC values have been collected.")


class _CoiFECIntervalNum_Type(Integer32):
    """Custom type coiFECIntervalNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CoiFECIntervalNum_Type.__name__ = "Integer32"
_CoiFECIntervalNum_Object = MibTableColumn
coiFECIntervalNum = _CoiFECIntervalNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 2),
    _CoiFECIntervalNum_Type()
)
coiFECIntervalNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coiFECIntervalNum.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalNum.setDescription("This object gives the interval for which the set of FEC PM values are available. The interval identified by 1 is the most recent 15 minute or 24 hour interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_CoiFECIntervalCorBitErrs_Type = Counter64
_CoiFECIntervalCorBitErrs_Object = MibTableColumn
coiFECIntervalCorBitErrs = _CoiFECIntervalCorBitErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 3),
    _CoiFECIntervalCorBitErrs_Type()
)
coiFECIntervalCorBitErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalCorBitErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalCorBitErrs.setDescription("The counter associated with the number of Bit Errors Corrected in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalCorByteErrs_Type = Counter64
_CoiFECIntervalCorByteErrs_Object = MibTableColumn
coiFECIntervalCorByteErrs = _CoiFECIntervalCorByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 4),
    _CoiFECIntervalCorByteErrs_Type()
)
coiFECIntervalCorByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalCorByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalCorByteErrs.setDescription("The counter associated with the number of Byte Errors Corrected on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalDetZeroErrs_Type = Counter64
_CoiFECIntervalDetZeroErrs_Object = MibTableColumn
coiFECIntervalDetZeroErrs = _CoiFECIntervalDetZeroErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 5),
    _CoiFECIntervalDetZeroErrs_Type()
)
coiFECIntervalDetZeroErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalDetZeroErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalDetZeroErrs.setDescription("The counter associated with the number of zero bit errors detected on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalDetOneErrs_Type = Counter64
_CoiFECIntervalDetOneErrs_Object = MibTableColumn
coiFECIntervalDetOneErrs = _CoiFECIntervalDetOneErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 6),
    _CoiFECIntervalDetOneErrs_Type()
)
coiFECIntervalDetOneErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalDetOneErrs.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalDetOneErrs.setDescription("The counter associated with the number of one bit errors detected on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalUncorWords_Type = Counter64
_CoiFECIntervalUncorWords_Object = MibTableColumn
coiFECIntervalUncorWords = _CoiFECIntervalUncorWords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 7),
    _CoiFECIntervalUncorWords_Type()
)
coiFECIntervalUncorWords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalUncorWords.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalUncorWords.setDescription("The counter associated with the number of Uncorrectable Words encountered on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalValidData_Type = TruthValue
_CoiFECIntervalValidData_Object = MibTableColumn
coiFECIntervalValidData = _CoiFECIntervalValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 8),
    _CoiFECIntervalValidData_Type()
)
coiFECIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalValidData.setDescription("This object indicates whether the data for the interval identified by coiFECIntervalType and coiFECIntervalNum is valid.")
_CoiFECIntervalPreFECMin_Type = SnmpAdminString
_CoiFECIntervalPreFECMin_Object = MibTableColumn
coiFECIntervalPreFECMin = _CoiFECIntervalPreFECMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 9),
    _CoiFECIntervalPreFECMin_Type()
)
coiFECIntervalPreFECMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalPreFECMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalPreFECMin.setDescription("The minimum value of PreFEC on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalPreFECMax_Type = SnmpAdminString
_CoiFECIntervalPreFECMax_Object = MibTableColumn
coiFECIntervalPreFECMax = _CoiFECIntervalPreFECMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 10),
    _CoiFECIntervalPreFECMax_Type()
)
coiFECIntervalPreFECMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalPreFECMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalPreFECMax.setDescription("The maximum value of PreFEC on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalPreFECAvg_Type = SnmpAdminString
_CoiFECIntervalPreFECAvg_Object = MibTableColumn
coiFECIntervalPreFECAvg = _CoiFECIntervalPreFECAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 11),
    _CoiFECIntervalPreFECAvg_Type()
)
coiFECIntervalPreFECAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalPreFECAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalPreFECAvg.setDescription("The average value of PreFEC on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalPostFECMin_Type = SnmpAdminString
_CoiFECIntervalPostFECMin_Object = MibTableColumn
coiFECIntervalPostFECMin = _CoiFECIntervalPostFECMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 12),
    _CoiFECIntervalPostFECMin_Type()
)
coiFECIntervalPostFECMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalPostFECMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalPostFECMin.setDescription("The minimum value of PostFEC on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalPostFECMax_Type = SnmpAdminString
_CoiFECIntervalPostFECMax_Object = MibTableColumn
coiFECIntervalPostFECMax = _CoiFECIntervalPostFECMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 13),
    _CoiFECIntervalPostFECMax_Type()
)
coiFECIntervalPostFECMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalPostFECMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalPostFECMax.setDescription("The maximum value of PostFEC on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalPostFECAvg_Type = SnmpAdminString
_CoiFECIntervalPostFECAvg_Object = MibTableColumn
coiFECIntervalPostFECAvg = _CoiFECIntervalPostFECAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 14),
    _CoiFECIntervalPostFECAvg_Type()
)
coiFECIntervalPostFECAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalPostFECAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalPostFECAvg.setDescription("The average value of PostFEC on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalQFactorMin_Type = SnmpAdminString
_CoiFECIntervalQFactorMin_Object = MibTableColumn
coiFECIntervalQFactorMin = _CoiFECIntervalQFactorMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 15),
    _CoiFECIntervalQFactorMin_Type()
)
coiFECIntervalQFactorMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalQFactorMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalQFactorMin.setDescription("The minimum value of QFactor on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalQFactorMax_Type = SnmpAdminString
_CoiFECIntervalQFactorMax_Object = MibTableColumn
coiFECIntervalQFactorMax = _CoiFECIntervalQFactorMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 16),
    _CoiFECIntervalQFactorMax_Type()
)
coiFECIntervalQFactorMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalQFactorMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalQFactorMax.setDescription("The maximum value of QFactor on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalQFactorAvg_Type = SnmpAdminString
_CoiFECIntervalQFactorAvg_Object = MibTableColumn
coiFECIntervalQFactorAvg = _CoiFECIntervalQFactorAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 17),
    _CoiFECIntervalQFactorAvg_Type()
)
coiFECIntervalQFactorAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalQFactorAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalQFactorAvg.setDescription("The average value of QFactor on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalQMarginMin_Type = SnmpAdminString
_CoiFECIntervalQMarginMin_Object = MibTableColumn
coiFECIntervalQMarginMin = _CoiFECIntervalQMarginMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 18),
    _CoiFECIntervalQMarginMin_Type()
)
coiFECIntervalQMarginMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalQMarginMin.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalQMarginMin.setDescription("The minimum value of QMargin on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalQMarginMax_Type = SnmpAdminString
_CoiFECIntervalQMarginMax_Object = MibTableColumn
coiFECIntervalQMarginMax = _CoiFECIntervalQMarginMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 19),
    _CoiFECIntervalQMarginMax_Type()
)
coiFECIntervalQMarginMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalQMarginMax.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalQMarginMax.setDescription("The maximum value of QMargin on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CoiFECIntervalQMarginAvg_Type = SnmpAdminString
_CoiFECIntervalQMarginAvg_Object = MibTableColumn
coiFECIntervalQMarginAvg = _CoiFECIntervalQMarginAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 1, 3, 3, 1, 20),
    _CoiFECIntervalQMarginAvg_Type()
)
coiFECIntervalQMarginAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiFECIntervalQMarginAvg.setStatus("current")
if mibBuilder.loadTexts:
    coiFECIntervalQMarginAvg.setDescription("The average value of QMargin on this interface in the interval identified by coiFECIntervalType and coiFECIntervalNum.")
_CiscoOtnIfMIBConformance_ObjectIdentity = ObjectIdentity
ciscoOtnIfMIBConformance = _CiscoOtnIfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2)
)
_CiscoOtnIfMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoOtnIfMIBCompliances = _CiscoOtnIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 1)
)
_CiscoOtnIfMIBGroups_ObjectIdentity = ObjectIdentity
ciscoOtnIfMIBGroups = _CiscoOtnIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2)
)

# Managed Objects groups

coiIfControllerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 1)
)
coiIfControllerGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiIfControllerLoopback"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerWavelength"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerLaserAdminStatus"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerLaserOperStatus"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerOtnStatus"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerFECMode"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerTDCOperMode"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerTDCOperStatus"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerTDCOperSetting"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerPreFECBERMantissa"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerPreFECBERExponent"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerQFactor"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerQMargin"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerOTNValidIntervals"),
        ("CISCO-OTN-IF-MIB", "coiIfControllerFECValidIntervals"))
)
if mibBuilder.loadTexts:
    coiIfControllerGroup.setStatus("current")
if mibBuilder.loadTexts:
    coiIfControllerGroup.setDescription("The collection of objects to allow configurations and give information related to the physical layer characteristics for interfaces of ifType opticalChannel(195).")

coiIfOtnNearEndCurrentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 3)
)
coiIfOtnNearEndCurrentGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiOtnNearEndThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentFCs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentSESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentUASs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentBBEs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentSESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentBBERs"))
)
if mibBuilder.loadTexts:
    coiIfOtnNearEndCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    coiIfOtnNearEndCurrentGroup.setDescription("The collection of objects used for monitoring the near end OTN error counters in the current interval.")

coiIfOtnNearEndIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 4)
)
coiIfOtnNearEndIntervalGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiOtnNearEndThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalFCs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalSESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalUASs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalBBEs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalSESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalBBERs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalValidData"))
)
if mibBuilder.loadTexts:
    coiIfOtnNearEndIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    coiIfOtnNearEndIntervalGroup.setDescription("The collection of objects used for monitoring the near end OTN error counters in a given interval.")

coiIfOtnFarEndCurrentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 5)
)
coiIfOtnFarEndCurrentGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiOtnFarEndThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentFCs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentSESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentUASs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentBBEs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentSESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentBBERs"))
)
if mibBuilder.loadTexts:
    coiIfOtnFarEndCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    coiIfOtnFarEndCurrentGroup.setDescription("The collection of objects used for monitoring the far end OTN error counters in the current interval.")

coiIfOtnFarEndIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 6)
)
coiIfOtnFarEndIntervalGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiOtnFarEndThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalFCs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalSESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalUASs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalBBEs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalSESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalBBERs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalValidData"))
)
if mibBuilder.loadTexts:
    coiIfOtnFarEndIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    coiIfOtnFarEndIntervalGroup.setDescription("The collection of objects used for monitoring the far end OTN error counters in a given interval.")

coiIfOtnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 7)
)
coiIfOtnGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiOtnNearEndThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentFCs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentSESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentUASs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentBBEs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentSESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndCurrentBBERs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalFCs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalSESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalUASs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalBBEs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalSESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalBBERs"),
        ("CISCO-OTN-IF-MIB", "coiOtnNearEndIntervalValidData"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentFCs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentSESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentUASs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentBBEs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentSESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndCurrentBBERs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalFCs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalSESs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalUASs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalBBEs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalSESRs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalBBERs"),
        ("CISCO-OTN-IF-MIB", "coiOtnFarEndIntervalValidData"))
)
if mibBuilder.loadTexts:
    coiIfOtnGroup.setStatus("current")
if mibBuilder.loadTexts:
    coiIfOtnGroup.setDescription("The collection of objects used for monitoring the OTN error counters.")

coiIfFECGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 8)
)
coiIfFECGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiFECThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentCorBitErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentCorByteErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentDetZeroErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentDetOneErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentUncorWords"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalCorBitErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalCorByteErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalDetZeroErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalDetOneErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalUncorWords"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalValidData"))
)
if mibBuilder.loadTexts:
    coiIfFECGroup.setStatus("current")
if mibBuilder.loadTexts:
    coiIfFECGroup.setDescription("The collection objects used for monitoring the FEC error counters.")

coiIfFECCurrentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 9)
)
coiIfFECCurrentGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiFECThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentCorBitErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentCorByteErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentDetZeroErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentDetOneErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentUncorWords"))
)
if mibBuilder.loadTexts:
    coiIfFECCurrentGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    coiIfFECCurrentGroup.setDescription("The collection of objects used for monitoring the FEC error counters in the current interval.coiIfFECCurrentGroup object is superseded by coiIfFECCurrentGroup1.")

coiIfFECIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 10)
)
coiIfFECIntervalGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiFECThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalCorBitErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalCorByteErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalDetZeroErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalDetOneErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalUncorWords"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalValidData"))
)
if mibBuilder.loadTexts:
    coiIfFECIntervalGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    coiIfFECIntervalGroup.setDescription("The collection of objects used for monitoring the FEC error counters in a given interval . coiIfFECIntervalGroup object is superseded by coiIfFECIntervalGroup1.")

coiIfOtnNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 11)
)
coiIfOtnNotifEnableGroup.setObjects(
    ("CISCO-OTN-IF-MIB", "coiOtnIfNotifEnabled")
)
if mibBuilder.loadTexts:
    coiIfOtnNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    coiIfOtnNotifEnableGroup.setDescription("The collection of objects to enable the notification generations upon an OTN interface's defect status change on OTU and ODU layer.")

coiIfOtnNotifStatusObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 12)
)
coiIfOtnNotifStatusObjectGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiOtnIfOTUStatus"),
        ("CISCO-OTN-IF-MIB", "coiOtnIfODUStatus"))
)
if mibBuilder.loadTexts:
    coiIfOtnNotifStatusObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    coiIfOtnNotifStatusObjectGroup.setDescription("The collection of objects used to monitor the defect status of OTU and ODU layer on an OTN interface.")

coiIfFECCurrentGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 14)
)
coiIfFECCurrentGroup1.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiFECThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentCorBitErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentCorByteErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentDetZeroErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentDetOneErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentUncorWords"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentPreFECMin"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentPreFECMax"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentPreFECAvg"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentPostFECMin"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentPostFECMax"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentPostFECAvg"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentQFactorMin"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentQFactorMax"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentQFactorAvg"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentQMarginMin"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentQMarginMax"),
        ("CISCO-OTN-IF-MIB", "coiFECCurrentQMarginAvg"))
)
if mibBuilder.loadTexts:
    coiIfFECCurrentGroup1.setStatus("current")
if mibBuilder.loadTexts:
    coiIfFECCurrentGroup1.setDescription("The collection of objects used for monitoring the FEC error counters in the current interval.")

coiIfFECIntervalGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 15)
)
coiIfFECIntervalGroup1.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiFECThreshValue"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStorageType"),
        ("CISCO-OTN-IF-MIB", "coiFECThreshStatus"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalCorBitErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalCorByteErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalDetZeroErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalDetOneErrs"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalUncorWords"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalValidData"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalPreFECMin"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalPreFECMax"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalPreFECAvg"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalPostFECMin"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalPostFECMax"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalPostFECAvg"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalQFactorMin"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalQFactorMax"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalQFactorAvg"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalQMarginMin"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalQMarginMax"),
        ("CISCO-OTN-IF-MIB", "coiFECIntervalQMarginAvg"))
)
if mibBuilder.loadTexts:
    coiIfFECIntervalGroup1.setStatus("current")
if mibBuilder.loadTexts:
    coiIfFECIntervalGroup1.setDescription("The collection of objects used for monitoring the FEC error counters in a given interval .")


# Notification objects

coiOtnIfOTUStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 0, 1)
)
coiOtnIfOTUStatusChange.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-OTN-IF-MIB", "coiOtnIfOTUStatus"))
)
if mibBuilder.loadTexts:
    coiOtnIfOTUStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coiOtnIfOTUStatusChange.setDescription("This notification is generated whenever the defect status of OTU layer on an interface changes. Varbind 'ifName' indicates the interface whose defect status of the OTU layer has just changed. Varbind 'coiOtnIfOTUStatus' indicates the current defect status of the OTU layer on the interface.")

coiOtnIfODUStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 0, 2)
)
coiOtnIfODUStatusChange.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-OTN-IF-MIB", "coiOtnIfODUStatus"))
)
if mibBuilder.loadTexts:
    coiOtnIfODUStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coiOtnIfODUStatusChange.setDescription("This notification is generated whenever the defect status of ODU layer on an interface changes. Varbind 'ifName' indicates the interface whose defect status of the ODU layer has just changed. Varbind 'coiOtnIfODUStatus' indicates the current defect status of the ODU layer on the interface.")


# Notifications groups

coiIfOtnNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 2, 13)
)
coiIfOtnNotifGroup.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiOtnIfOTUStatusChange"),
        ("CISCO-OTN-IF-MIB", "coiOtnIfODUStatusChange"))
)
if mibBuilder.loadTexts:
    coiIfOtnNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coiIfOtnNotifGroup.setDescription("The collection of OTN status change notifications whenever the defect status of OTU and ODU layer on an OTN interface changes.")


# Agent capabilities


# Module compliance

ciscoOtnIfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 1, 1)
)
ciscoOtnIfMIBCompliance.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiIfControllerGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfFECGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNearEndCurrentGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNearEndIntervalGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnFarEndCurrentGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnFarEndIntervalGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfFECCurrentGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfFECIntervalGroup"))
)
if mibBuilder.loadTexts:
    ciscoOtnIfMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoOtnIfMIBCompliance.setDescription("The compliance statement for platforms that monitor the operating status and FEC/OTN with respect to error counters, for the physical layer.")

ciscoOtnIfMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 1, 2)
)
ciscoOtnIfMIBCompliance1.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiIfControllerGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfFECGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNearEndCurrentGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNearEndIntervalGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnFarEndCurrentGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnFarEndIntervalGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfFECCurrentGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfFECIntervalGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNotifGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNotifEnableGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNotifStatusObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoOtnIfMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoOtnIfMIBCompliance1.setDescription("The compliance statement for platforms that monitor the operating status and FEC/OTN with respect to error counters, for the physical layer.")

ciscoOtnIfMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 639, 2, 1, 3)
)
ciscoOtnIfMIBCompliance2.setObjects(
      *(("CISCO-OTN-IF-MIB", "coiIfControllerGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfFECGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNearEndCurrentGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNearEndIntervalGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnFarEndCurrentGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnFarEndIntervalGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfFECCurrentGroup1"),
        ("CISCO-OTN-IF-MIB", "coiIfFECIntervalGroup1"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNotifGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNotifEnableGroup"),
        ("CISCO-OTN-IF-MIB", "coiIfOtnNotifStatusObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoOtnIfMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoOtnIfMIBCompliance2.setDescription("The compliance statement for platforms that monitor the operating status and FEC/OTN with respect to error counters, for the physical layer.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OTN-IF-MIB",
    **{"CoiIntervalType": CoiIntervalType,
       "CoiMonitorType": CoiMonitorType,
       "CoiOtnThresholdType": CoiOtnThresholdType,
       "CoiOpticalWavelength": CoiOpticalWavelength,
       "ciscoOtnIfMIB": ciscoOtnIfMIB,
       "ciscoOtnIfMIBNotifs": ciscoOtnIfMIBNotifs,
       "coiOtnIfOTUStatusChange": coiOtnIfOTUStatusChange,
       "coiOtnIfODUStatusChange": coiOtnIfODUStatusChange,
       "ciscoOtnIfMIBObjects": ciscoOtnIfMIBObjects,
       "coiDwdmInterface": coiDwdmInterface,
       "coiIfControllerTable": coiIfControllerTable,
       "coiIfControllerEntry": coiIfControllerEntry,
       "coiIfControllerLoopback": coiIfControllerLoopback,
       "coiIfControllerWavelength": coiIfControllerWavelength,
       "coiIfControllerLaserAdminStatus": coiIfControllerLaserAdminStatus,
       "coiIfControllerLaserOperStatus": coiIfControllerLaserOperStatus,
       "coiIfControllerOtnStatus": coiIfControllerOtnStatus,
       "coiIfControllerFECMode": coiIfControllerFECMode,
       "coiIfControllerTDCOperMode": coiIfControllerTDCOperMode,
       "coiIfControllerTDCOperStatus": coiIfControllerTDCOperStatus,
       "coiIfControllerTDCOperSetting": coiIfControllerTDCOperSetting,
       "coiIfControllerPreFECBERMantissa": coiIfControllerPreFECBERMantissa,
       "coiIfControllerPreFECBERExponent": coiIfControllerPreFECBERExponent,
       "coiIfControllerQFactor": coiIfControllerQFactor,
       "coiIfControllerQMargin": coiIfControllerQMargin,
       "coiIfControllerOTNValidIntervals": coiIfControllerOTNValidIntervals,
       "coiIfControllerFECValidIntervals": coiIfControllerFECValidIntervals,
       "coiOtnIfOTUStatus": coiOtnIfOTUStatus,
       "coiOtnIfODUStatus": coiOtnIfODUStatus,
       "coiDwdmIfOtn": coiDwdmIfOtn,
       "coiOtnNearEndThresholdsTable": coiOtnNearEndThresholdsTable,
       "coiOtnNearEndThresholdsEntry": coiOtnNearEndThresholdsEntry,
       "coiOtnNearEndThreshIntervalType": coiOtnNearEndThreshIntervalType,
       "coiOtnNearEndThreshMonType": coiOtnNearEndThreshMonType,
       "coiOtnNearEndThresholdType": coiOtnNearEndThresholdType,
       "coiOtnNearEndThreshValue": coiOtnNearEndThreshValue,
       "coiOtnNearEndThreshStorageType": coiOtnNearEndThreshStorageType,
       "coiOtnNearEndThreshStatus": coiOtnNearEndThreshStatus,
       "coiOtnFarEndThresholdsTable": coiOtnFarEndThresholdsTable,
       "coiOtnFarEndThresholdsEntry": coiOtnFarEndThresholdsEntry,
       "coiOtnFarEndThreshIntervalType": coiOtnFarEndThreshIntervalType,
       "coiOtnFarEndThreshMonType": coiOtnFarEndThreshMonType,
       "coiOtnFarEndThresholdType": coiOtnFarEndThresholdType,
       "coiOtnFarEndThreshValue": coiOtnFarEndThreshValue,
       "coiOtnFarEndThreshStorageType": coiOtnFarEndThreshStorageType,
       "coiOtnFarEndThreshStatus": coiOtnFarEndThreshStatus,
       "coiOtnNearEndCurrentTable": coiOtnNearEndCurrentTable,
       "coiOtnNearEndCurrentEntry": coiOtnNearEndCurrentEntry,
       "coiOtnNearEndCurIntervalType": coiOtnNearEndCurIntervalType,
       "coiOtnNearEndCurrentMonType": coiOtnNearEndCurrentMonType,
       "coiOtnNearEndCurrentFCs": coiOtnNearEndCurrentFCs,
       "coiOtnNearEndCurrentESs": coiOtnNearEndCurrentESs,
       "coiOtnNearEndCurrentSESs": coiOtnNearEndCurrentSESs,
       "coiOtnNearEndCurrentUASs": coiOtnNearEndCurrentUASs,
       "coiOtnNearEndCurrentBBEs": coiOtnNearEndCurrentBBEs,
       "coiOtnNearEndCurrentESRs": coiOtnNearEndCurrentESRs,
       "coiOtnNearEndCurrentSESRs": coiOtnNearEndCurrentSESRs,
       "coiOtnNearEndCurrentBBERs": coiOtnNearEndCurrentBBERs,
       "coiOtnFarEndCurrentTable": coiOtnFarEndCurrentTable,
       "coiOtnFarEndCurrentEntry": coiOtnFarEndCurrentEntry,
       "coiOtnFarEndCurIntervalType": coiOtnFarEndCurIntervalType,
       "coiOtnFarEndCurrentMonType": coiOtnFarEndCurrentMonType,
       "coiOtnFarEndCurrentFCs": coiOtnFarEndCurrentFCs,
       "coiOtnFarEndCurrentESs": coiOtnFarEndCurrentESs,
       "coiOtnFarEndCurrentSESs": coiOtnFarEndCurrentSESs,
       "coiOtnFarEndCurrentUASs": coiOtnFarEndCurrentUASs,
       "coiOtnFarEndCurrentBBEs": coiOtnFarEndCurrentBBEs,
       "coiOtnFarEndCurrentESRs": coiOtnFarEndCurrentESRs,
       "coiOtnFarEndCurrentSESRs": coiOtnFarEndCurrentSESRs,
       "coiOtnFarEndCurrentBBERs": coiOtnFarEndCurrentBBERs,
       "coiOtnNearEndIntervalTable": coiOtnNearEndIntervalTable,
       "coiOtnNearEndIntervalEntry": coiOtnNearEndIntervalEntry,
       "coiOtnNearEndIntervalType": coiOtnNearEndIntervalType,
       "coiOtnNearEndIntervalMonType": coiOtnNearEndIntervalMonType,
       "coiOtnNearEndIntervalNum": coiOtnNearEndIntervalNum,
       "coiOtnNearEndIntervalFCs": coiOtnNearEndIntervalFCs,
       "coiOtnNearEndIntervalESs": coiOtnNearEndIntervalESs,
       "coiOtnNearEndIntervalSESs": coiOtnNearEndIntervalSESs,
       "coiOtnNearEndIntervalUASs": coiOtnNearEndIntervalUASs,
       "coiOtnNearEndIntervalBBEs": coiOtnNearEndIntervalBBEs,
       "coiOtnNearEndIntervalESRs": coiOtnNearEndIntervalESRs,
       "coiOtnNearEndIntervalSESRs": coiOtnNearEndIntervalSESRs,
       "coiOtnNearEndIntervalBBERs": coiOtnNearEndIntervalBBERs,
       "coiOtnNearEndIntervalValidData": coiOtnNearEndIntervalValidData,
       "coiOtnFarEndIntervalTable": coiOtnFarEndIntervalTable,
       "coiOtnFarEndIntervalEntry": coiOtnFarEndIntervalEntry,
       "coiOtnFarEndIntervalType": coiOtnFarEndIntervalType,
       "coiOtnFarEndIntervalMonType": coiOtnFarEndIntervalMonType,
       "coiOtnFarEndIntervalNum": coiOtnFarEndIntervalNum,
       "coiOtnFarEndIntervalFCs": coiOtnFarEndIntervalFCs,
       "coiOtnFarEndIntervalESs": coiOtnFarEndIntervalESs,
       "coiOtnFarEndIntervalSESs": coiOtnFarEndIntervalSESs,
       "coiOtnFarEndIntervalUASs": coiOtnFarEndIntervalUASs,
       "coiOtnFarEndIntervalBBEs": coiOtnFarEndIntervalBBEs,
       "coiOtnFarEndIntervalESRs": coiOtnFarEndIntervalESRs,
       "coiOtnFarEndIntervalSESRs": coiOtnFarEndIntervalSESRs,
       "coiOtnFarEndIntervalBBERs": coiOtnFarEndIntervalBBERs,
       "coiOtnFarEndIntervalValidData": coiOtnFarEndIntervalValidData,
       "coiOtnIfNotifEnabled": coiOtnIfNotifEnabled,
       "coiDwdmIfFEC": coiDwdmIfFEC,
       "coiFECThresholdsTable": coiFECThresholdsTable,
       "coiFECThresholdsEntry": coiFECThresholdsEntry,
       "coiFECThreshIntervalType": coiFECThreshIntervalType,
       "coiFECThreshType": coiFECThreshType,
       "coiFECThreshValue": coiFECThreshValue,
       "coiFECThreshStorageType": coiFECThreshStorageType,
       "coiFECThreshStatus": coiFECThreshStatus,
       "coiFECCurrentTable": coiFECCurrentTable,
       "coiFECCurrentEntry": coiFECCurrentEntry,
       "coiFECCurIntervalType": coiFECCurIntervalType,
       "coiFECCurrentCorBitErrs": coiFECCurrentCorBitErrs,
       "coiFECCurrentCorByteErrs": coiFECCurrentCorByteErrs,
       "coiFECCurrentDetZeroErrs": coiFECCurrentDetZeroErrs,
       "coiFECCurrentDetOneErrs": coiFECCurrentDetOneErrs,
       "coiFECCurrentUncorWords": coiFECCurrentUncorWords,
       "coiFECCurrentPreFECMin": coiFECCurrentPreFECMin,
       "coiFECCurrentPreFECMax": coiFECCurrentPreFECMax,
       "coiFECCurrentPreFECAvg": coiFECCurrentPreFECAvg,
       "coiFECCurrentPostFECMin": coiFECCurrentPostFECMin,
       "coiFECCurrentPostFECMax": coiFECCurrentPostFECMax,
       "coiFECCurrentPostFECAvg": coiFECCurrentPostFECAvg,
       "coiFECCurrentQFactorMin": coiFECCurrentQFactorMin,
       "coiFECCurrentQFactorMax": coiFECCurrentQFactorMax,
       "coiFECCurrentQFactorAvg": coiFECCurrentQFactorAvg,
       "coiFECCurrentQMarginMin": coiFECCurrentQMarginMin,
       "coiFECCurrentQMarginMax": coiFECCurrentQMarginMax,
       "coiFECCurrentQMarginAvg": coiFECCurrentQMarginAvg,
       "coiFECIntervalTable": coiFECIntervalTable,
       "coiFECIntervalEntry": coiFECIntervalEntry,
       "coiFECIntervalType": coiFECIntervalType,
       "coiFECIntervalNum": coiFECIntervalNum,
       "coiFECIntervalCorBitErrs": coiFECIntervalCorBitErrs,
       "coiFECIntervalCorByteErrs": coiFECIntervalCorByteErrs,
       "coiFECIntervalDetZeroErrs": coiFECIntervalDetZeroErrs,
       "coiFECIntervalDetOneErrs": coiFECIntervalDetOneErrs,
       "coiFECIntervalUncorWords": coiFECIntervalUncorWords,
       "coiFECIntervalValidData": coiFECIntervalValidData,
       "coiFECIntervalPreFECMin": coiFECIntervalPreFECMin,
       "coiFECIntervalPreFECMax": coiFECIntervalPreFECMax,
       "coiFECIntervalPreFECAvg": coiFECIntervalPreFECAvg,
       "coiFECIntervalPostFECMin": coiFECIntervalPostFECMin,
       "coiFECIntervalPostFECMax": coiFECIntervalPostFECMax,
       "coiFECIntervalPostFECAvg": coiFECIntervalPostFECAvg,
       "coiFECIntervalQFactorMin": coiFECIntervalQFactorMin,
       "coiFECIntervalQFactorMax": coiFECIntervalQFactorMax,
       "coiFECIntervalQFactorAvg": coiFECIntervalQFactorAvg,
       "coiFECIntervalQMarginMin": coiFECIntervalQMarginMin,
       "coiFECIntervalQMarginMax": coiFECIntervalQMarginMax,
       "coiFECIntervalQMarginAvg": coiFECIntervalQMarginAvg,
       "ciscoOtnIfMIBConformance": ciscoOtnIfMIBConformance,
       "ciscoOtnIfMIBCompliances": ciscoOtnIfMIBCompliances,
       "ciscoOtnIfMIBCompliance": ciscoOtnIfMIBCompliance,
       "ciscoOtnIfMIBCompliance1": ciscoOtnIfMIBCompliance1,
       "ciscoOtnIfMIBCompliance2": ciscoOtnIfMIBCompliance2,
       "ciscoOtnIfMIBGroups": ciscoOtnIfMIBGroups,
       "coiIfControllerGroup": coiIfControllerGroup,
       "coiIfOtnNearEndCurrentGroup": coiIfOtnNearEndCurrentGroup,
       "coiIfOtnNearEndIntervalGroup": coiIfOtnNearEndIntervalGroup,
       "coiIfOtnFarEndCurrentGroup": coiIfOtnFarEndCurrentGroup,
       "coiIfOtnFarEndIntervalGroup": coiIfOtnFarEndIntervalGroup,
       "coiIfOtnGroup": coiIfOtnGroup,
       "coiIfFECGroup": coiIfFECGroup,
       "coiIfFECCurrentGroup": coiIfFECCurrentGroup,
       "coiIfFECIntervalGroup": coiIfFECIntervalGroup,
       "coiIfOtnNotifEnableGroup": coiIfOtnNotifEnableGroup,
       "coiIfOtnNotifStatusObjectGroup": coiIfOtnNotifStatusObjectGroup,
       "coiIfOtnNotifGroup": coiIfOtnNotifGroup,
       "coiIfFECCurrentGroup1": coiIfFECCurrentGroup1,
       "coiIfFECIntervalGroup1": coiIfFECIntervalGroup1}
)
