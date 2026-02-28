# SNMP MIB module (CISCO-ADSL-CAP-LINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ADSL-CAP-LINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:19 2026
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

(adslAtucIntervalNumber,
 adslLineConfProfileName) = mibBuilder.importSymbols(
    "ADSL-LINE-MIB",
    "adslAtucIntervalNumber",
    "adslLineConfProfileName")

(AdslPerfCurrDayCount,
 AdslPerfPrevDayCount) = mibBuilder.importSymbols(
    "ADSL-TC-MIB",
    "AdslPerfCurrDayCount",
    "AdslPerfPrevDayCount")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(PerfCurrentCount,
 PerfIntervalCount) = mibBuilder.importSymbols(
    "PerfHist-TC-MIB",
    "PerfCurrentCount",
    "PerfIntervalCount")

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

ciscoAdslLineCapMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 149)
)
if mibBuilder.loadTexts:
    ciscoAdslLineCapMIB.setRevisions(
        ("2001-03-01 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAdslLineCapMIB.setLastUpdated("200103010000Z")
if mibBuilder.loadTexts:
    ciscoAdslLineCapMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAdslLineCapMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dslam.com")
if mibBuilder.loadTexts:
    ciscoAdslLineCapMIB.setDescription("This MIB module serves as an enterprise-specific extension of the ADSL-LINE-MIB. The structure of this MIB module shadows the structure of the ADSL-LINE-MIB, table for table. The tables defined by this MIB module contain managed objects that meet the following criteria: 1) A managed object represents an attribute or characteristic specific to CAP (Carrierless AM/PM) modems. 2) The ADSL-CAP-LINE-MIB does not already contain a managed object representing the same information as this managed object. Observe that entries contained by the tables in this MIB module do not augment the corresponding entries in the ADSL-LINE-MIB, as every modem represented by the ADSL-LINE-MIB is not necessarily a CAP modem. Also observe that entries contained by the tables in this MIB module do not augment the corresponding entries in the ADSL-CAP-LINE-MIB, as this assumes that the ADSL-CAP-LINE-MIB defines tables that correspond to every table defined by the ADSL-LINE-MIB. At this time, this assumption does not hold true. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** ADSL - Asymmetric Digital Subscriber Line. ATM - Asynchronous Transfer Mode. ATU-C - ADSL Transceiver Unit, Central Office end. ATU-R - ADSL Transceiver Unit, Remote terminal end. BER - Bit Error Ratio. CAP - Carrierless Amplitude Modulation / Pulse Modulation. DSL - Digital Subscriber Line. SNR - Signal-to-Noise Ratio. STM - Synchronous Transfer Mode. *** DEFINITIONS *** DOWNSTREAM The flow of data in the direction from the ATU-C to ATU-R. MARGIN (also referred to as 'SNR margin') The difference between the SNR of the received signal and the SNR required to provide a BER of 10E-7. SYMBOL The number of bits the transmitter is capable of multiplexing and modulating in a single signalling interval. SYMBOL RATE The rate at which all symbols are transmitted. UPSTREAM The flow of data in the direction from the ATU-R to ATU-C.")


# Types definitions


# TEXTUAL-CONVENTIONS



class AdslLineCapDownstreamRate(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(7168000, 7168000),
        ValueRangeConstraint(6272000, 6272000),
        ValueRangeConstraint(5120000, 5120000),
        ValueRangeConstraint(4480000, 4480000),
        ValueRangeConstraint(3200000, 3200000),
        ValueRangeConstraint(2688000, 2688000),
        ValueRangeConstraint(2560000, 2560000),
        ValueRangeConstraint(2240000, 2240000),
        ValueRangeConstraint(1920000, 1920000),
        ValueRangeConstraint(1600000, 1600000),
        ValueRangeConstraint(1280000, 1280000),
        ValueRangeConstraint(1024000, 1024000),
        ValueRangeConstraint(960000, 960000),
        ValueRangeConstraint(896000, 896000),
        ValueRangeConstraint(768000, 768000),
        ValueRangeConstraint(640000, 640000),
        ValueRangeConstraint(512000, 512000),
        ValueRangeConstraint(384000, 384000),
        ValueRangeConstraint(256000, 256000),
        ValueRangeConstraint(0, 0),
    )

    if mibBuilder.loadTexts:
        description = "The downstream line rate at which an ADSL line can train at, given an ATU-C and ATU-R implementing the CAP line code."


class AdslLineCapUpstreamRate(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1088000, 1088000),
        ValueRangeConstraint(952000, 952000),
        ValueRangeConstraint(816000, 816000),
        ValueRangeConstraint(680000, 680000),
        ValueRangeConstraint(544000, 544000),
        ValueRangeConstraint(408000, 408000),
        ValueRangeConstraint(272000, 272000),
        ValueRangeConstraint(91000, 91000),
        ValueRangeConstraint(0, 0),
    )

    if mibBuilder.loadTexts:
        description = "The upstream line rate at which an ADSL line can train at, given an ATU-C and ATU-R implementing the CAP line code."


# MIB Managed Objects in the order of their OIDs

_CiscoAdslLineCapMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAdslLineCapMIBObjects = _CiscoAdslLineCapMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1)
)
_CAdslAtucCapPhysTable_Object = MibTable
cAdslAtucCapPhysTable = _CAdslAtucCapPhysTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 2)
)
if mibBuilder.loadTexts:
    cAdslAtucCapPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPhysTable.setDescription("This table extends the adslAtucPhysTable and contains enterprise-specific physical layer parameters for the ATU-C class devices supported by the system.")
_CAdslAtucCapPhysEntry_Object = MibTableRow
cAdslAtucCapPhysEntry = _CAdslAtucCapPhysEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 2, 1)
)
cAdslAtucCapPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cAdslAtucCapPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPhysEntry.setDescription("A set of enterprise-specific physical-layer parameters for an ATU-C class device supported by the system. There exists an entry for each ifEntry with an ifType of adsl(94) and an adslLineCoding of cap(3).")


class _CAdslAtucCapCurrState_Type(Integer32):
    """Custom type cAdslAtucCapCurrState based on Integer32"""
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
        *(("other", 1),
          ("idle", 2),
          ("training", 3),
          ("steadyState", 4),
          ("downloading", 5),
          ("downloadFailed", 6),
          ("testing", 7))
    )


_CAdslAtucCapCurrState_Type.__name__ = "Integer32"
_CAdslAtucCapCurrState_Object = MibTableColumn
cAdslAtucCapCurrState = _CAdslAtucCapCurrState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 2, 1, 1),
    _CAdslAtucCapCurrState_Type()
)
cAdslAtucCapCurrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucCapCurrState.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapCurrState.setDescription("This object specifies the state of the ATU-C transceiver. The value of this managed is 'idle' for an ATU-C that has been provisioned, but is not physically present in the system.")
_CAdslAtucCapCurrRxGain_Type = Gauge32
_CAdslAtucCapCurrRxGain_Object = MibTableColumn
cAdslAtucCapCurrRxGain = _CAdslAtucCapCurrRxGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 2, 1, 2),
    _CAdslAtucCapCurrRxGain_Type()
)
cAdslAtucCapCurrRxGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucCapCurrRxGain.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapCurrRxGain.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cAdslAtucCapCurrRxGain.setDescription("This managed object represents the gain applied to the ATU-C receiver. The value of this managed object is '0' for an ATU-C that has been provisioned, but is not physically present in the system.")
_CAdslAtucCapCurrRxSnr_Type = Gauge32
_CAdslAtucCapCurrRxSnr_Object = MibTableColumn
cAdslAtucCapCurrRxSnr = _CAdslAtucCapCurrRxSnr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 2, 1, 3),
    _CAdslAtucCapCurrRxSnr_Type()
)
cAdslAtucCapCurrRxSnr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucCapCurrRxSnr.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapCurrRxSnr.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cAdslAtucCapCurrRxSnr.setDescription("This managed object represents the signal-to-noise ratio measured across the the ATU-C receive pair. The value of this managed object is '0' for an ATU-C that has been provisioned, but is not physically present in the system.")
_CAdslAturCapPhysTable_Object = MibTable
cAdslAturCapPhysTable = _CAdslAturCapPhysTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 3)
)
if mibBuilder.loadTexts:
    cAdslAturCapPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturCapPhysTable.setDescription("This table extends the adslAturPhysTable and contains enterprise-specific physical layer parameters for the ATU-R class devices supported by the system.")
_CAdslAturCapPhysEntry_Object = MibTableRow
cAdslAturCapPhysEntry = _CAdslAturCapPhysEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 3, 1)
)
cAdslAturCapPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cAdslAturCapPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturCapPhysEntry.setDescription("A set of enterprise-specific physical-layer parameters for an ATU-R class device supported by the system. There exists an entry for each ifEntry with an ifType of adsl(94) and an adslLineCoding of cap(3).")
_CAdslAturCapCurrRxGain_Type = Gauge32
_CAdslAturCapCurrRxGain_Object = MibTableColumn
cAdslAturCapCurrRxGain = _CAdslAturCapCurrRxGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 3, 1, 1),
    _CAdslAturCapCurrRxGain_Type()
)
cAdslAturCapCurrRxGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAturCapCurrRxGain.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturCapCurrRxGain.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cAdslAturCapCurrRxGain.setDescription("This managed object represents the gain applied to the ATU-R receiver. The value of this managed object is '0' if the corresponding ATU-C has been provisioned, but is not physically present in the system.")
_CAdslAtucCapPerfDataTable_Object = MibTable
cAdslAtucCapPerfDataTable = _CAdslAtucCapPerfDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 6)
)
if mibBuilder.loadTexts:
    cAdslAtucCapPerfDataTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfDataTable.setDescription("This table extends the adslAtucPerfDataTable and contains enterprise-specific physical layer statistics for the ATU-C class devices supported by the system.")
_CAdslAtucCapPerfDataEntry_Object = MibTableRow
cAdslAtucCapPerfDataEntry = _CAdslAtucCapPerfDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 6, 1)
)
cAdslAtucCapPerfDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cAdslAtucCapPerfDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfDataEntry.setDescription("A set of enterprise-specific physical-layer statistics for an ATU-C class device supported by the system. There exists an entry for each ifEntry with an ifType of adsl(94) and an adslLineCoding of cap(3).")
_CAdslAtucCapPerfInitFailures_Type = Counter32
_CAdslAtucCapPerfInitFailures_Object = MibTableColumn
cAdslAtucCapPerfInitFailures = _CAdslAtucCapPerfInitFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 6, 1, 1),
    _CAdslAtucCapPerfInitFailures_Type()
)
cAdslAtucCapPerfInitFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfInitFailures.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfInitFailures.setDescription("This object specifies the number of line initialization failures relative to sysUpTime.")
_CAdslAtucCapPerfCurr15MinInitFailures_Type = PerfCurrentCount
_CAdslAtucCapPerfCurr15MinInitFailures_Object = MibTableColumn
cAdslAtucCapPerfCurr15MinInitFailures = _CAdslAtucCapPerfCurr15MinInitFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 6, 1, 2),
    _CAdslAtucCapPerfCurr15MinInitFailures_Type()
)
cAdslAtucCapPerfCurr15MinInitFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfCurr15MinInitFailures.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfCurr15MinInitFailures.setDescription("This object specifies the number of line initialization failures in the current 15-minute interval.")
_CAdslAtucCapPerfCurr1DayInitFailures_Type = AdslPerfCurrDayCount
_CAdslAtucCapPerfCurr1DayInitFailures_Object = MibTableColumn
cAdslAtucCapPerfCurr1DayInitFailures = _CAdslAtucCapPerfCurr1DayInitFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 6, 1, 3),
    _CAdslAtucCapPerfCurr1DayInitFailures_Type()
)
cAdslAtucCapPerfCurr1DayInitFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfCurr1DayInitFailures.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfCurr1DayInitFailures.setDescription("This object specifies the number of line initialization failures in the current 1-day interval.")
_CAdslAtucCapPerfPrev1DayInitFailures_Type = AdslPerfPrevDayCount
_CAdslAtucCapPerfPrev1DayInitFailures_Object = MibTableColumn
cAdslAtucCapPerfPrev1DayInitFailures = _CAdslAtucCapPerfPrev1DayInitFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 6, 1, 4),
    _CAdslAtucCapPerfPrev1DayInitFailures_Type()
)
cAdslAtucCapPerfPrev1DayInitFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfPrev1DayInitFailures.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPerfPrev1DayInitFailures.setDescription("This object specifies the number of line initialization failures in the previous 1-day interval.")
_CAdslAtucCapIntervalTable_Object = MibTable
cAdslAtucCapIntervalTable = _CAdslAtucCapIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 8)
)
if mibBuilder.loadTexts:
    cAdslAtucCapIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapIntervalTable.setDescription("This table extends the adslAtucIntervalTable and contains enterprise-specific physical layer statistics intervals for the ATU-C class devices supported by the system.")
_CAdslAtucCapIntervalEntry_Object = MibTableRow
cAdslAtucCapIntervalEntry = _CAdslAtucCapIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 8, 1)
)
cAdslAtucCapIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ADSL-LINE-MIB", "adslAtucIntervalNumber"),
)
if mibBuilder.loadTexts:
    cAdslAtucCapIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapIntervalEntry.setDescription("A 15-minute interval of enterprise-specific physical-layer statistics for an ATU-C class device supported by the system. There exists up to 96 entries for each ifEntry with an ifType of adsl(94) and an adslLineCoding of cap(3).")
_CAdslAtucCapIntervalInitFailures_Type = PerfIntervalCount
_CAdslAtucCapIntervalInitFailures_Object = MibTableColumn
cAdslAtucCapIntervalInitFailures = _CAdslAtucCapIntervalInitFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 8, 1, 1),
    _CAdslAtucCapIntervalInitFailures_Type()
)
cAdslAtucCapIntervalInitFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucCapIntervalInitFailures.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapIntervalInitFailures.setDescription("This object specifies the number of line initialization failures in the interval.")
_CAdslLineCapConfProfileTable_Object = MibTable
cAdslLineCapConfProfileTable = _CAdslLineCapConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14)
)
if mibBuilder.loadTexts:
    cAdslLineCapConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslLineCapConfProfileTable.setDescription("This table extends the adslLineConfProfileTable and contains enterprise-specific ADSL line configuration information.")
_CAdslLineCapConfProfileEntry_Object = MibTableRow
cAdslLineCapConfProfileEntry = _CAdslLineCapConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1)
)
cAdslLineCapConfProfileEntry.setIndexNames(
    (1, "ADSL-LINE-MIB", "adslLineConfProfileName"),
)
if mibBuilder.loadTexts:
    cAdslLineCapConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslLineCapConfProfileEntry.setDescription("A configuration profile containing enterprise-specific ADSL line configuration information.")


class _CAdslLineCapConfTrainingMode_Type(Integer32):
    """Custom type cAdslLineCapConfTrainingMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("standard", 1),
          ("fast", 2))
    )


_CAdslLineCapConfTrainingMode_Type.__name__ = "Integer32"
_CAdslLineCapConfTrainingMode_Object = MibTableColumn
cAdslLineCapConfTrainingMode = _CAdslLineCapConfTrainingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 1),
    _CAdslLineCapConfTrainingMode_Type()
)
cAdslLineCapConfTrainingMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslLineCapConfTrainingMode.setStatus("current")
if mibBuilder.loadTexts:
    cAdslLineCapConfTrainingMode.setReference("ANSI T1E1.4/99-161R3, Single-Carrier Rate Adaptive Digital Subscriber Line (RADSL).")
if mibBuilder.loadTexts:
    cAdslLineCapConfTrainingMode.setDescription("This object specifies the mode employed by the ATU-C and ATU-R when training against each other. One of two training modes can be employed: - Standard An ATU-C initiates a training sequence using the method defined by T1E1.4/99-161R3. This training mode is the default for ADSL modems employing the CAP line code. - Fast An ATU-C initiates a vendor-specific training sequence that can possibly provide a shorter training sequence.")


class _CAdslLineCapConfInterleaveDelay_Type(Integer32):
    """Custom type cAdslLineCapConfInterleaveDelay based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("short", 2),
          ("long", 3))
    )


_CAdslLineCapConfInterleaveDelay_Type.__name__ = "Integer32"
_CAdslLineCapConfInterleaveDelay_Object = MibTableColumn
cAdslLineCapConfInterleaveDelay = _CAdslLineCapConfInterleaveDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 2),
    _CAdslLineCapConfInterleaveDelay_Type()
)
cAdslLineCapConfInterleaveDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslLineCapConfInterleaveDelay.setStatus("current")
if mibBuilder.loadTexts:
    cAdslLineCapConfInterleaveDelay.setReference("ANSI T1E1.4/99-161R3, Single-Carrier Rate Adaptive Digital Subscriber Line (RADSL).")
if mibBuilder.loadTexts:
    cAdslLineCapConfInterleaveDelay.setDescription("This object specifies the interleave delay for the downstream channel. The value of this object specifies the mapping (relative spacing) between subsequent input bytes at the interleaver input and their placement in the bit stream at the interleaver output. The value 'long' provides greater separation between consecutive input bytes in the output bit stream, thereby allowing for improved impulse noise immunity at the expense of payload latency.")


class _CAdslLineCapConfCpeSignature_Type(Integer32):
    """Custom type cAdslLineCapConfCpeSignature based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )


_CAdslLineCapConfCpeSignature_Type.__name__ = "Integer32"
_CAdslLineCapConfCpeSignature_Object = MibTableColumn
cAdslLineCapConfCpeSignature = _CAdslLineCapConfCpeSignature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 3),
    _CAdslLineCapConfCpeSignature_Type()
)
cAdslLineCapConfCpeSignature.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslLineCapConfCpeSignature.setStatus("current")
if mibBuilder.loadTexts:
    cAdslLineCapConfCpeSignature.setDescription("This object specifies the value of the minimum CPE signature expected from ATU-R during training. The value of the CPE signature corresponds to the software version of the ATU-R. If the CPE signature advertised by an ATU-R is less than the value of this object, then the ATU-C will be placed into an idle state, thereby preventing the line from training. In addition, the agent increments the value of the cAdslAtucCapPerfInitFailures object for each attempt to train by an ATU-R advertising a CPE signature less than the value of this object. When a management client observes the value of cAdslAtucCapPerfInitFailures increasing, it should retrieve the value of the adslAturInvSerialNumber object (for more details, see the ADSL-LINE-MIB) . This value of this object reflects the CPE signature advertised by an ATU-R implementing the CAP line code. If the CPE signature of the ATU-R is not known, the value of the adslAturInvSerialNumber object should be a zero-length string.")


class _CAdslAtucCapConfTargetSnrMgn_Type(Integer32):
    """Custom type cAdslAtucCapConfTargetSnrMgn based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CAdslAtucCapConfTargetSnrMgn_Type.__name__ = "Integer32"
_CAdslAtucCapConfTargetSnrMgn_Object = MibTableColumn
cAdslAtucCapConfTargetSnrMgn = _CAdslAtucCapConfTargetSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 4),
    _CAdslAtucCapConfTargetSnrMgn_Type()
)
cAdslAtucCapConfTargetSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucCapConfTargetSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapConfTargetSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cAdslAtucCapConfTargetSnrMgn.setDescription("This object specifies the target SNR margin. This is the desired noise margin the ATU-C must achieve with a BER of 10-7 or better to successfully complete training.")


class _CAdslAtucCapConfMinTxRate_Type(AdslLineCapDownstreamRate):
    """Custom type cAdslAtucCapConfMinTxRate based on AdslLineCapDownstreamRate"""
    defaultValue = 0


_CAdslAtucCapConfMinTxRate_Type.__name__ = "AdslLineCapDownstreamRate"
_CAdslAtucCapConfMinTxRate_Object = MibTableColumn
cAdslAtucCapConfMinTxRate = _CAdslAtucCapConfMinTxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 5),
    _CAdslAtucCapConfMinTxRate_Type()
)
cAdslAtucCapConfMinTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucCapConfMinTxRate.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapConfMinTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    cAdslAtucCapConfMinTxRate.setDescription("This object specifies the minimum acceptable downstream line rate.")


class _CAdslAtucCapConfMaxTxRate_Type(AdslLineCapDownstreamRate):
    """Custom type cAdslAtucCapConfMaxTxRate based on AdslLineCapDownstreamRate"""
    defaultValue = 640000


_CAdslAtucCapConfMaxTxRate_Type.__name__ = "AdslLineCapDownstreamRate"
_CAdslAtucCapConfMaxTxRate_Object = MibTableColumn
cAdslAtucCapConfMaxTxRate = _CAdslAtucCapConfMaxTxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 6),
    _CAdslAtucCapConfMaxTxRate_Type()
)
cAdslAtucCapConfMaxTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucCapConfMaxTxRate.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapConfMaxTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    cAdslAtucCapConfMaxTxRate.setDescription("This object specifies the desired line rate which the ATU-C will attempt to train at.")


class _CAdslAtucCapConfDown136KBaudEnable_Type(TruthValue):
    """Custom type cAdslAtucCapConfDown136KBaudEnable based on TruthValue"""
    defaultValue = 1


_CAdslAtucCapConfDown136KBaudEnable_Type.__name__ = "TruthValue"
_CAdslAtucCapConfDown136KBaudEnable_Object = MibTableColumn
cAdslAtucCapConfDown136KBaudEnable = _CAdslAtucCapConfDown136KBaudEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 7),
    _CAdslAtucCapConfDown136KBaudEnable_Type()
)
cAdslAtucCapConfDown136KBaudEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucCapConfDown136KBaudEnable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapConfDown136KBaudEnable.setReference("ANSI T1E1.4/99-161R3, Single-Carrier Rate Adaptive Digital Subscriber Line (RADSL).")
if mibBuilder.loadTexts:
    cAdslAtucCapConfDown136KBaudEnable.setDescription("This object specifies whether the modem can train the downstream channel using a symbol rate of 136K symbols per second.")


class _CAdslAtucCapConfUp68KBaudEnable_Type(TruthValue):
    """Custom type cAdslAtucCapConfUp68KBaudEnable based on TruthValue"""
    defaultValue = 1


_CAdslAtucCapConfUp68KBaudEnable_Type.__name__ = "TruthValue"
_CAdslAtucCapConfUp68KBaudEnable_Object = MibTableColumn
cAdslAtucCapConfUp68KBaudEnable = _CAdslAtucCapConfUp68KBaudEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 8),
    _CAdslAtucCapConfUp68KBaudEnable_Type()
)
cAdslAtucCapConfUp68KBaudEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucCapConfUp68KBaudEnable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapConfUp68KBaudEnable.setReference("ANSI T1E1.4/99-161R3, Single-Carrier Rate Adaptive Digital Subscriber Line (RADSL).")
if mibBuilder.loadTexts:
    cAdslAtucCapConfUp68KBaudEnable.setDescription("This object specifies whether the modem can train the upstream channel using a symbol rate of 68K symbols per second. The value of this object does not effect whether the modem can train at any other symbol rate; that is, the values of this object and cAdslAtucCapConfUp17KBaudEnable are not mutually exclusive.")


class _CAdslAtucCapConfUp17KBaudEnable_Type(TruthValue):
    """Custom type cAdslAtucCapConfUp17KBaudEnable based on TruthValue"""
    defaultValue = 1


_CAdslAtucCapConfUp17KBaudEnable_Type.__name__ = "TruthValue"
_CAdslAtucCapConfUp17KBaudEnable_Object = MibTableColumn
cAdslAtucCapConfUp17KBaudEnable = _CAdslAtucCapConfUp17KBaudEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 9),
    _CAdslAtucCapConfUp17KBaudEnable_Type()
)
cAdslAtucCapConfUp17KBaudEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucCapConfUp17KBaudEnable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapConfUp17KBaudEnable.setReference("ANSI T1E1.4/99-161R3, Single-Carrier Rate Adaptive Digital Subscriber Line (RADSL).")
if mibBuilder.loadTexts:
    cAdslAtucCapConfUp17KBaudEnable.setDescription("This object specifies whether the modem can train the upstream channel using a symbol rate of 17K symbols per second. The value of this object does not effect whether the modem can train at any other symbol rate; that is, the values of this object and cAdslAtucCapConfUp68KBaudEnable are not mutually exclusive.")


class _CAdslAtucCapConfPsdmLevel_Type(Integer32):
    """Custom type cAdslAtucCapConfPsdmLevel based on Integer32"""
    defaultValue = -40

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-52, -52),
        ValueRangeConstraint(-49, -49),
        ValueRangeConstraint(-46, -46),
        ValueRangeConstraint(-43, -43),
        ValueRangeConstraint(-40, -40),
        ValueRangeConstraint(-37, -37),
    )


_CAdslAtucCapConfPsdmLevel_Type.__name__ = "Integer32"
_CAdslAtucCapConfPsdmLevel_Object = MibTableColumn
cAdslAtucCapConfPsdmLevel = _CAdslAtucCapConfPsdmLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 10),
    _CAdslAtucCapConfPsdmLevel_Type()
)
cAdslAtucCapConfPsdmLevel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucCapConfPsdmLevel.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapConfPsdmLevel.setUnits("dBm/Hz")
if mibBuilder.loadTexts:
    cAdslAtucCapConfPsdmLevel.setReference("ANSI T1E1.4/99-161R3, Single-Carrier Rate Adaptive Digital Subscriber Line (RADSL).")
if mibBuilder.loadTexts:
    cAdslAtucCapConfPsdmLevel.setDescription("This managed object specifies the nominal power output of the ATU-C across the entire transmit spectrum. Observe that this implies the attenuation of the signal for some data rates. This value does not take effect until the modem has retrained against the ATU-C to which the ATU-R has a connection.")


class _CAdslAturCapConfTargetSnrMgn_Type(Integer32):
    """Custom type cAdslAturCapConfTargetSnrMgn based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CAdslAturCapConfTargetSnrMgn_Type.__name__ = "Integer32"
_CAdslAturCapConfTargetSnrMgn_Object = MibTableColumn
cAdslAturCapConfTargetSnrMgn = _CAdslAturCapConfTargetSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 11),
    _CAdslAturCapConfTargetSnrMgn_Type()
)
cAdslAturCapConfTargetSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAturCapConfTargetSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturCapConfTargetSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cAdslAturCapConfTargetSnrMgn.setDescription("This object specifies the target SNR margin. This is the desired noise margin the ATU-R must achieve with a BER of 10-7 or better to successfully complete training.")


class _CAdslAturCapConfMinTxRate_Type(AdslLineCapUpstreamRate):
    """Custom type cAdslAturCapConfMinTxRate based on AdslLineCapUpstreamRate"""
    defaultValue = 0


_CAdslAturCapConfMinTxRate_Type.__name__ = "AdslLineCapUpstreamRate"
_CAdslAturCapConfMinTxRate_Object = MibTableColumn
cAdslAturCapConfMinTxRate = _CAdslAturCapConfMinTxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 12),
    _CAdslAturCapConfMinTxRate_Type()
)
cAdslAturCapConfMinTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAturCapConfMinTxRate.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturCapConfMinTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    cAdslAturCapConfMinTxRate.setDescription("This object specifies the minimum acceptable upstream line rate.")


class _CAdslAturCapConfMaxTxRate_Type(AdslLineCapUpstreamRate):
    """Custom type cAdslAturCapConfMaxTxRate based on AdslLineCapUpstreamRate"""
    defaultValue = 91000


_CAdslAturCapConfMaxTxRate_Type.__name__ = "AdslLineCapUpstreamRate"
_CAdslAturCapConfMaxTxRate_Object = MibTableColumn
cAdslAturCapConfMaxTxRate = _CAdslAturCapConfMaxTxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 13),
    _CAdslAturCapConfMaxTxRate_Type()
)
cAdslAturCapConfMaxTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAturCapConfMaxTxRate.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturCapConfMaxTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    cAdslAturCapConfMaxTxRate.setDescription("This object specifies the desired line rate which the ATU-R will attempt to train at.")


class _CAdslAturCapConfPsdmLevel_Type(Integer32):
    """Custom type cAdslAturCapConfPsdmLevel based on Integer32"""
    defaultValue = -38

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-53, -53),
        ValueRangeConstraint(-50, -50),
        ValueRangeConstraint(-47, -47),
        ValueRangeConstraint(-44, -44),
        ValueRangeConstraint(-41, -41),
        ValueRangeConstraint(-38, -38),
    )


_CAdslAturCapConfPsdmLevel_Type.__name__ = "Integer32"
_CAdslAturCapConfPsdmLevel_Object = MibTableColumn
cAdslAturCapConfPsdmLevel = _CAdslAturCapConfPsdmLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 1, 14, 1, 14),
    _CAdslAturCapConfPsdmLevel_Type()
)
cAdslAturCapConfPsdmLevel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAturCapConfPsdmLevel.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturCapConfPsdmLevel.setUnits("dBm/Hz")
if mibBuilder.loadTexts:
    cAdslAturCapConfPsdmLevel.setReference("ANSI T1E1.4/99-161R3, Single-Carrier Rate Adaptive Digital Subscriber Line (RADSL).")
if mibBuilder.loadTexts:
    cAdslAturCapConfPsdmLevel.setDescription("This managed object specifies the nominal power output of the ATU-R across the entire transmit spectrum. Observe that this implies the attenuation of the signal for some data rates. This value does not take effect until the modem has retrained against the ATU-C to which the ATU-R has a connection.")
_CAdslLineCapMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
cAdslLineCapMIBNotificationsPrefix = _CAdslLineCapMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 2)
)
_CAdslLineCapMIBNotifications_ObjectIdentity = ObjectIdentity
cAdslLineCapMIBNotifications = _CAdslLineCapMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 2, 0)
)
_CiscoAdslLineCapMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAdslLineCapMIBConformance = _CiscoAdslLineCapMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3)
)
_CiscoAdslLineCapMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAdslLineCapMIBCompliances = _CiscoAdslLineCapMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3, 1)
)
_CiscoAdslLineCapMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAdslLineCapMIBGroups = _CiscoAdslLineCapMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3, 2)
)

# Managed Objects groups

cAdslAtucCapBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3, 2, 1)
)
cAdslAtucCapBasicGroup.setObjects(
      *(("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapCurrState"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapCurrRxGain"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapCurrRxSnr"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapPerfInitFailures"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslLineCapConfTrainingMode"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslLineCapConfInterleaveDelay"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslLineCapConfCpeSignature"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapConfTargetSnrMgn"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapConfMinTxRate"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapConfMaxTxRate"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapConfDown136KBaudEnable"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapConfUp68KBaudEnable"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapConfUp17KBaudEnable"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapConfPsdmLevel"))
)
if mibBuilder.loadTexts:
    cAdslAtucCapBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapBasicGroup.setDescription("A collection of managed objects defining the basic operation of an ATU-C implementing the CAP line code.")

cAdslAturBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3, 2, 2)
)
cAdslAturBasicGroup.setObjects(
      *(("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapCurrRxGain"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslLineCapConfTrainingMode"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapConfTargetSnrMgn"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapConfMinTxRate"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapConfMaxTxRate"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapConfPsdmLevel"))
)
if mibBuilder.loadTexts:
    cAdslAturBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturBasicGroup.setDescription("A collection of managed objects defining the basic operation of an ATU-R implementing the CAP line code.")

cAdslAturCapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3, 2, 3)
)
cAdslAturCapGroup.setObjects(
      *(("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapCurrRxGain"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapConfTargetSnrMgn"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapConfMinTxRate"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapConfMaxTxRate"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapConfPsdmLevel"))
)
if mibBuilder.loadTexts:
    cAdslAturCapGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturCapGroup.setDescription("A collection of managed objects defining the capability to remotely manage a ATU-R.")

cAdslAtucCapPM15MinIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3, 2, 4)
)
cAdslAtucCapPM15MinIntervalGroup.setObjects(
      *(("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapPerfCurr15MinInitFailures"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapIntervalInitFailures"))
)
if mibBuilder.loadTexts:
    cAdslAtucCapPM15MinIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPM15MinIntervalGroup.setDescription("A collection of managed objects defining near-end performance data collection capability using 15-minute intervals.")

cAdslAtucCapPM1DayIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3, 2, 5)
)
cAdslAtucCapPM1DayIntervalGroup.setObjects(
      *(("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapPerfCurr1DayInitFailures"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapPerfPrev1DayInitFailures"))
)
if mibBuilder.loadTexts:
    cAdslAtucCapPM1DayIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucCapPM1DayIntervalGroup.setDescription("A collection of managed objects defining near-end performance data collection capability using 1-day intervals.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAdslLineCapMIBAtucCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3, 1, 1)
)
ciscoAdslLineCapMIBAtucCompliance.setObjects(
      *(("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapBasicGroup"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturCapGroup"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapPM15MinIntervalGroup"),
        ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAtucCapPM1DayIntervalGroup"))
)
if mibBuilder.loadTexts:
    ciscoAdslLineCapMIBAtucCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAdslLineCapMIBAtucCompliance.setDescription("The compliance statement for entities that implement the CISCO-ADSL-CAP-LINE-MIB. Implementation of this MIB is mandatory for any platform that supports one or more ADSL line interfaces that implement the CAP line code.")

ciscoAdslLineCapMIBAturCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 149, 3, 1, 2)
)
ciscoAdslLineCapMIBAturCompliance.setObjects(
    ("CISCO-ADSL-CAP-LINE-MIB", "cAdslAturBasicGroup")
)
if mibBuilder.loadTexts:
    ciscoAdslLineCapMIBAturCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAdslLineCapMIBAturCompliance.setDescription("The compliance statement for entities that implement the CISCO-ADSL-CAP-LINE-MIB and manage ADSL ATU-R class devices. Implementation of this MIB is mandatory for any platform that supports one or more ADSL line interfaces that implement the CAP line code.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ADSL-CAP-LINE-MIB",
    **{"AdslLineCapDownstreamRate": AdslLineCapDownstreamRate,
       "AdslLineCapUpstreamRate": AdslLineCapUpstreamRate,
       "ciscoAdslLineCapMIB": ciscoAdslLineCapMIB,
       "ciscoAdslLineCapMIBObjects": ciscoAdslLineCapMIBObjects,
       "cAdslAtucCapPhysTable": cAdslAtucCapPhysTable,
       "cAdslAtucCapPhysEntry": cAdslAtucCapPhysEntry,
       "cAdslAtucCapCurrState": cAdslAtucCapCurrState,
       "cAdslAtucCapCurrRxGain": cAdslAtucCapCurrRxGain,
       "cAdslAtucCapCurrRxSnr": cAdslAtucCapCurrRxSnr,
       "cAdslAturCapPhysTable": cAdslAturCapPhysTable,
       "cAdslAturCapPhysEntry": cAdslAturCapPhysEntry,
       "cAdslAturCapCurrRxGain": cAdslAturCapCurrRxGain,
       "cAdslAtucCapPerfDataTable": cAdslAtucCapPerfDataTable,
       "cAdslAtucCapPerfDataEntry": cAdslAtucCapPerfDataEntry,
       "cAdslAtucCapPerfInitFailures": cAdslAtucCapPerfInitFailures,
       "cAdslAtucCapPerfCurr15MinInitFailures": cAdslAtucCapPerfCurr15MinInitFailures,
       "cAdslAtucCapPerfCurr1DayInitFailures": cAdslAtucCapPerfCurr1DayInitFailures,
       "cAdslAtucCapPerfPrev1DayInitFailures": cAdslAtucCapPerfPrev1DayInitFailures,
       "cAdslAtucCapIntervalTable": cAdslAtucCapIntervalTable,
       "cAdslAtucCapIntervalEntry": cAdslAtucCapIntervalEntry,
       "cAdslAtucCapIntervalInitFailures": cAdslAtucCapIntervalInitFailures,
       "cAdslLineCapConfProfileTable": cAdslLineCapConfProfileTable,
       "cAdslLineCapConfProfileEntry": cAdslLineCapConfProfileEntry,
       "cAdslLineCapConfTrainingMode": cAdslLineCapConfTrainingMode,
       "cAdslLineCapConfInterleaveDelay": cAdslLineCapConfInterleaveDelay,
       "cAdslLineCapConfCpeSignature": cAdslLineCapConfCpeSignature,
       "cAdslAtucCapConfTargetSnrMgn": cAdslAtucCapConfTargetSnrMgn,
       "cAdslAtucCapConfMinTxRate": cAdslAtucCapConfMinTxRate,
       "cAdslAtucCapConfMaxTxRate": cAdslAtucCapConfMaxTxRate,
       "cAdslAtucCapConfDown136KBaudEnable": cAdslAtucCapConfDown136KBaudEnable,
       "cAdslAtucCapConfUp68KBaudEnable": cAdslAtucCapConfUp68KBaudEnable,
       "cAdslAtucCapConfUp17KBaudEnable": cAdslAtucCapConfUp17KBaudEnable,
       "cAdslAtucCapConfPsdmLevel": cAdslAtucCapConfPsdmLevel,
       "cAdslAturCapConfTargetSnrMgn": cAdslAturCapConfTargetSnrMgn,
       "cAdslAturCapConfMinTxRate": cAdslAturCapConfMinTxRate,
       "cAdslAturCapConfMaxTxRate": cAdslAturCapConfMaxTxRate,
       "cAdslAturCapConfPsdmLevel": cAdslAturCapConfPsdmLevel,
       "cAdslLineCapMIBNotificationsPrefix": cAdslLineCapMIBNotificationsPrefix,
       "cAdslLineCapMIBNotifications": cAdslLineCapMIBNotifications,
       "ciscoAdslLineCapMIBConformance": ciscoAdslLineCapMIBConformance,
       "ciscoAdslLineCapMIBCompliances": ciscoAdslLineCapMIBCompliances,
       "ciscoAdslLineCapMIBAtucCompliance": ciscoAdslLineCapMIBAtucCompliance,
       "ciscoAdslLineCapMIBAturCompliance": ciscoAdslLineCapMIBAturCompliance,
       "ciscoAdslLineCapMIBGroups": ciscoAdslLineCapMIBGroups,
       "cAdslAtucCapBasicGroup": cAdslAtucCapBasicGroup,
       "cAdslAturBasicGroup": cAdslAturBasicGroup,
       "cAdslAturCapGroup": cAdslAturCapGroup,
       "cAdslAtucCapPM15MinIntervalGroup": cAdslAtucCapPM15MinIntervalGroup,
       "cAdslAtucCapPM1DayIntervalGroup": cAdslAtucCapPM1DayIntervalGroup}
)
