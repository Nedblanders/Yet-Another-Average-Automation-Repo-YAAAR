# SNMP MIB module (SONET-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\SONET-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:02 2026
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
 iso,
 transmission) = mibBuilder.importSymbols(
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
    "iso",
    "transmission")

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

sonetMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39)
)
if mibBuilder.loadTexts:
    sonetMIB.setRevisions(
        ("2003-08-11 00:00",
         "1998-10-19 00:00",
         "1994-01-03 00:00")
    )
if mibBuilder.loadTexts:
    sonetMIB.setLastUpdated("200308110000Z")
if mibBuilder.loadTexts:
    sonetMIB.setOrganization("IETF AToM MIB Working Group")
if mibBuilder.loadTexts:
    sonetMIB.setContactInfo("WG charter: http://www.ietf.org/html.charters/atommib-charter.html Mailing Lists: General Discussion: atommib@research.telcordia.com To Subscribe: atommib-request@research.telcordia.com Kaj Tesink Telcordia Technologies Tel: (732) 758-5254 Fax: (732) 758-2269 E-mail: kaj@research.telcordia.com.")
if mibBuilder.loadTexts:
    sonetMIB.setDescription("The MIB module to describe SONET/SDH interface objects. Copyright (C) The Internet Society (2003). This version of this MIB module is part of RFC 3592; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_SonetObjects_ObjectIdentity = ObjectIdentity
sonetObjects = _SonetObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 1)
)
_SonetMedium_ObjectIdentity = ObjectIdentity
sonetMedium = _SonetMedium_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1)
)
_SonetMediumTable_Object = MibTable
sonetMediumTable = _SonetMediumTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1)
)
if mibBuilder.loadTexts:
    sonetMediumTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumTable.setDescription("The SONET/SDH Medium table.")
_SonetMediumEntry_Object = MibTableRow
sonetMediumEntry = _SonetMediumEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1, 1)
)
sonetMediumEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    sonetMediumEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumEntry.setDescription("An entry in the SONET/SDH Medium table.")


class _SonetMediumType_Type(Integer32):
    """Custom type sonetMediumType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sonet", 1),
          ("sdh", 2))
    )


_SonetMediumType_Type.__name__ = "Integer32"
_SonetMediumType_Object = MibTableColumn
sonetMediumType = _SonetMediumType_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1, 1, 1),
    _SonetMediumType_Type()
)
sonetMediumType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sonetMediumType.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumType.setDescription("This variable identifies whether a SONET or a SDH signal is used across this interface.")


class _SonetMediumTimeElapsed_Type(Integer32):
    """Custom type sonetMediumTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 900),
    )


_SonetMediumTimeElapsed_Type.__name__ = "Integer32"
_SonetMediumTimeElapsed_Object = MibTableColumn
sonetMediumTimeElapsed = _SonetMediumTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1, 1, 2),
    _SonetMediumTimeElapsed_Type()
)
sonetMediumTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetMediumTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumTimeElapsed.setDescription("The number of seconds, including partial seconds, that have elapsed since the beginning of the current measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _SonetMediumValidIntervals_Type(Integer32):
    """Custom type sonetMediumValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_SonetMediumValidIntervals_Type.__name__ = "Integer32"
_SonetMediumValidIntervals_Object = MibTableColumn
sonetMediumValidIntervals = _SonetMediumValidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1, 1, 3),
    _SonetMediumValidIntervals_Type()
)
sonetMediumValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetMediumValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumValidIntervals.setDescription("The number of previous 15-minute intervals for which data was collected. A SONET/SDH interface must be capable of supporting at least n intervals. The minimum value of n is 4. The default of n is 32. The maximum value of n is 96. The value will be <n> unless the measurement was (re-)started within the last (<n>*15) minutes, in which case the value will be the number of complete 15 minute intervals for which the agent has at least some data. In certain cases (e.g., in the case where the agent is a proxy) it is possible that some intervals are unavailable. In this case, this interval is the maximum interval number for which data is available. ")


class _SonetMediumLineCoding_Type(Integer32):
    """Custom type sonetMediumLineCoding based on Integer32"""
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
        *(("sonetMediumOther", 1),
          ("sonetMediumB3ZS", 2),
          ("sonetMediumCMI", 3),
          ("sonetMediumNRZ", 4),
          ("sonetMediumRZ", 5))
    )


_SonetMediumLineCoding_Type.__name__ = "Integer32"
_SonetMediumLineCoding_Object = MibTableColumn
sonetMediumLineCoding = _SonetMediumLineCoding_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1, 1, 4),
    _SonetMediumLineCoding_Type()
)
sonetMediumLineCoding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sonetMediumLineCoding.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumLineCoding.setDescription("This variable describes the line coding for this interface. The B3ZS and CMI are used for electrical SONET/SDH signals (STS-1 and STS-3). The Non-Return to Zero (NRZ) and the Return to Zero are used for optical SONET/SDH signals.")


class _SonetMediumLineType_Type(Integer32):
    """Custom type sonetMediumLineType based on Integer32"""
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
        *(("sonetOther", 1),
          ("sonetShortSingleMode", 2),
          ("sonetLongSingleMode", 3),
          ("sonetMultiMode", 4),
          ("sonetCoax", 5),
          ("sonetUTP", 6))
    )


_SonetMediumLineType_Type.__name__ = "Integer32"
_SonetMediumLineType_Object = MibTableColumn
sonetMediumLineType = _SonetMediumLineType_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1, 1, 5),
    _SonetMediumLineType_Type()
)
sonetMediumLineType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sonetMediumLineType.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumLineType.setDescription("This variable describes the line type for this interface. The line types are Short and Long Range Single Mode fiber or Multi-Mode fiber interfaces, and coax and UTP for electrical interfaces. The value sonetOther should be used when the Line Type is not one of the listed values.")


class _SonetMediumCircuitIdentifier_Type(DisplayString):
    """Custom type sonetMediumCircuitIdentifier based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_SonetMediumCircuitIdentifier_Type.__name__ = "DisplayString"
_SonetMediumCircuitIdentifier_Object = MibTableColumn
sonetMediumCircuitIdentifier = _SonetMediumCircuitIdentifier_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1, 1, 6),
    _SonetMediumCircuitIdentifier_Type()
)
sonetMediumCircuitIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sonetMediumCircuitIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumCircuitIdentifier.setDescription("This variable contains the transmission vendor's circuit identifier, for the purpose of facilitating troubleshooting. Note that the circuit identifier, if available, is also represented by ifPhysAddress.")


class _SonetMediumInvalidIntervals_Type(Integer32):
    """Custom type sonetMediumInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_SonetMediumInvalidIntervals_Type.__name__ = "Integer32"
_SonetMediumInvalidIntervals_Object = MibTableColumn
sonetMediumInvalidIntervals = _SonetMediumInvalidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1, 1, 7),
    _SonetMediumInvalidIntervals_Type()
)
sonetMediumInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetMediumInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumInvalidIntervals.setDescription("The number of intervals in the range from 0 to sonetMediumValidIntervals for which no data is available. This object will typically be zero except in cases where the data for some intervals are not available (e.g., in proxy situations).")


class _SonetMediumLoopbackConfig_Type(Bits):
    """Custom type sonetMediumLoopbackConfig based on Bits"""
    namedValues = NamedValues(
        *(("sonetNoLoop", 0),
          ("sonetFacilityLoop", 1),
          ("sonetTerminalLoop", 2),
          ("sonetOtherLoop", 3))
    )

_SonetMediumLoopbackConfig_Type.__name__ = "Bits"
_SonetMediumLoopbackConfig_Object = MibTableColumn
sonetMediumLoopbackConfig = _SonetMediumLoopbackConfig_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 1, 1, 8),
    _SonetMediumLoopbackConfig_Type()
)
sonetMediumLoopbackConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sonetMediumLoopbackConfig.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumLoopbackConfig.setDescription("The current loopback state of the SONET/SDH interface. The values mean: sonetNoLoop Not in the loopback state. A device that is not capable of performing a loopback on this interface shall always return this value. sonetFacilityLoop The received signal at this interface is looped back out through the corresponding transmitter in the return direction. sonetTerminalLoop The signal that is about to be transmitted is connected to the associated incoming receiver. sonetOtherLoop Loopbacks that are not defined here.")


class _SonetSESthresholdSet_Type(Integer32):
    """Custom type sonetSESthresholdSet based on Integer32"""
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
        *(("other", 1),
          ("bellcore1991", 2),
          ("ansi1993", 3),
          ("itu1995", 4),
          ("ansi1997", 5))
    )


_SonetSESthresholdSet_Type.__name__ = "Integer32"
_SonetSESthresholdSet_Object = MibScalar
sonetSESthresholdSet = _SonetSESthresholdSet_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 1, 2),
    _SonetSESthresholdSet_Type()
)
sonetSESthresholdSet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sonetSESthresholdSet.setStatus("current")
if mibBuilder.loadTexts:
    sonetSESthresholdSet.setDescription("An enumerated integer indicating which recognized set of SES thresholds that the agent uses for determining severely errored seconds and unavailable time. other(1) None of the following. bellcore1991(2) Bellcore TR-NWT-000253, 1991 [TR253], or ANSI T1M1.3/93-005R2, 1993 [T1M1.3]. See also Appendix B. ansi1993(3) ANSI T1.231, 1993 [T1.231a], or Bellcore GR-253-CORE, Issue 2, 1995 [GR253] itu1995(4) ITU Recommendation G.826, 1995 [G.826] ansi1997(5) ANSI T1.231, 1997 [T1.231b] If a manager changes the value of this object then the SES statistics collected prior to this change must be invalidated.")
_SonetSection_ObjectIdentity = ObjectIdentity
sonetSection = _SonetSection_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2)
)
_SonetSectionCurrentTable_Object = MibTable
sonetSectionCurrentTable = _SonetSectionCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 1)
)
if mibBuilder.loadTexts:
    sonetSectionCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionCurrentTable.setDescription("The SONET/SDH Section Current table.")
_SonetSectionCurrentEntry_Object = MibTableRow
sonetSectionCurrentEntry = _SonetSectionCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 1, 1)
)
sonetSectionCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    sonetSectionCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionCurrentEntry.setDescription("An entry in the SONET/SDH Section Current table.")


class _SonetSectionCurrentStatus_Type(Integer32):
    """Custom type sonetSectionCurrentStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6),
    )


_SonetSectionCurrentStatus_Type.__name__ = "Integer32"
_SonetSectionCurrentStatus_Object = MibTableColumn
sonetSectionCurrentStatus = _SonetSectionCurrentStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 1, 1, 1),
    _SonetSectionCurrentStatus_Type()
)
sonetSectionCurrentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionCurrentStatus.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionCurrentStatus.setDescription("This variable indicates the status of the interface. The sonetSectionCurrentStatus is a bit map represented as a sum, therefore, it can represent multiple defects simultaneously. The sonetSectionNoDefect should be set if and only if no other flag is set. The various bit positions are: 1 sonetSectionNoDefect 2 sonetSectionLOS 4 sonetSectionLOF")
_SonetSectionCurrentESs_Type = PerfCurrentCount
_SonetSectionCurrentESs_Object = MibTableColumn
sonetSectionCurrentESs = _SonetSectionCurrentESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 1, 1, 2),
    _SonetSectionCurrentESs_Type()
)
sonetSectionCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionCurrentESs.setDescription("The counter associated with the number of Errored Seconds encountered by a SONET/SDH Section in the current 15 minute interval.")
_SonetSectionCurrentSESs_Type = PerfCurrentCount
_SonetSectionCurrentSESs_Object = MibTableColumn
sonetSectionCurrentSESs = _SonetSectionCurrentSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 1, 1, 3),
    _SonetSectionCurrentSESs_Type()
)
sonetSectionCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionCurrentSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered by a SONET/SDH Section in the current 15 minute interval.")
_SonetSectionCurrentSEFSs_Type = PerfCurrentCount
_SonetSectionCurrentSEFSs_Object = MibTableColumn
sonetSectionCurrentSEFSs = _SonetSectionCurrentSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 1, 1, 4),
    _SonetSectionCurrentSEFSs_Type()
)
sonetSectionCurrentSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionCurrentSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionCurrentSEFSs.setDescription("The counter associated with the number of Severely Errored Framing Seconds encountered by a SONET/SDH Section in the current 15 minute interval.")
_SonetSectionCurrentCVs_Type = PerfCurrentCount
_SonetSectionCurrentCVs_Object = MibTableColumn
sonetSectionCurrentCVs = _SonetSectionCurrentCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 1, 1, 5),
    _SonetSectionCurrentCVs_Type()
)
sonetSectionCurrentCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionCurrentCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionCurrentCVs.setDescription("The counter associated with the number of Coding Violations encountered by a SONET/SDH Section in the current 15 minute interval.")
_SonetSectionIntervalTable_Object = MibTable
sonetSectionIntervalTable = _SonetSectionIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 2)
)
if mibBuilder.loadTexts:
    sonetSectionIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionIntervalTable.setDescription("The SONET/SDH Section Interval table.")
_SonetSectionIntervalEntry_Object = MibTableRow
sonetSectionIntervalEntry = _SonetSectionIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 2, 1)
)
sonetSectionIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "SONET-MIB", "sonetSectionIntervalNumber"),
)
if mibBuilder.loadTexts:
    sonetSectionIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionIntervalEntry.setDescription("An entry in the SONET/SDH Section Interval table.")


class _SonetSectionIntervalNumber_Type(Integer32):
    """Custom type sonetSectionIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SonetSectionIntervalNumber_Type.__name__ = "Integer32"
_SonetSectionIntervalNumber_Object = MibTableColumn
sonetSectionIntervalNumber = _SonetSectionIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 2, 1, 1),
    _SonetSectionIntervalNumber_Type()
)
sonetSectionIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sonetSectionIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_SonetSectionIntervalESs_Type = PerfIntervalCount
_SonetSectionIntervalESs_Object = MibTableColumn
sonetSectionIntervalESs = _SonetSectionIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 2, 1, 2),
    _SonetSectionIntervalESs_Type()
)
sonetSectionIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionIntervalESs.setDescription("The counter associated with the number of Errored Seconds encountered by a SONET/SDH Section in a particular 15-minute interval in the past 24 hours.")
_SonetSectionIntervalSESs_Type = PerfIntervalCount
_SonetSectionIntervalSESs_Object = MibTableColumn
sonetSectionIntervalSESs = _SonetSectionIntervalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 2, 1, 3),
    _SonetSectionIntervalSESs_Type()
)
sonetSectionIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionIntervalSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered by a SONET/SDH Section in a particular 15-minute interval in the past 24 hours.")
_SonetSectionIntervalSEFSs_Type = PerfIntervalCount
_SonetSectionIntervalSEFSs_Object = MibTableColumn
sonetSectionIntervalSEFSs = _SonetSectionIntervalSEFSs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 2, 1, 4),
    _SonetSectionIntervalSEFSs_Type()
)
sonetSectionIntervalSEFSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionIntervalSEFSs.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionIntervalSEFSs.setDescription("The counter associated with the number of Severely Errored Framing Seconds encountered by a SONET/SDH Section in a particular 15-minute interval in the past 24 hours.")
_SonetSectionIntervalCVs_Type = PerfIntervalCount
_SonetSectionIntervalCVs_Object = MibTableColumn
sonetSectionIntervalCVs = _SonetSectionIntervalCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 2, 1, 5),
    _SonetSectionIntervalCVs_Type()
)
sonetSectionIntervalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionIntervalCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionIntervalCVs.setDescription("The counter associated with the number of Coding Violations encountered by a SONET/SDH Section in a particular 15-minute interval in the past 24 hours.")
_SonetSectionIntervalValidData_Type = TruthValue
_SonetSectionIntervalValidData_Object = MibTableColumn
sonetSectionIntervalValidData = _SonetSectionIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 2, 2, 1, 6),
    _SonetSectionIntervalValidData_Type()
)
sonetSectionIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetSectionIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_SonetLine_ObjectIdentity = ObjectIdentity
sonetLine = _SonetLine_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3)
)
_SonetLineCurrentTable_Object = MibTable
sonetLineCurrentTable = _SonetLineCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 1)
)
if mibBuilder.loadTexts:
    sonetLineCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineCurrentTable.setDescription("The SONET/SDH Line Current table.")
_SonetLineCurrentEntry_Object = MibTableRow
sonetLineCurrentEntry = _SonetLineCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 1, 1)
)
sonetLineCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    sonetLineCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineCurrentEntry.setDescription("An entry in the SONET/SDH Line Current table.")


class _SonetLineCurrentStatus_Type(Integer32):
    """Custom type sonetLineCurrentStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6),
    )


_SonetLineCurrentStatus_Type.__name__ = "Integer32"
_SonetLineCurrentStatus_Object = MibTableColumn
sonetLineCurrentStatus = _SonetLineCurrentStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 1, 1, 1),
    _SonetLineCurrentStatus_Type()
)
sonetLineCurrentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineCurrentStatus.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineCurrentStatus.setDescription("This variable indicates the status of the interface. The sonetLineCurrentStatus is a bit map represented as a sum, therefore, it can represent multiple defects simultaneously. The sonetLineNoDefect should be set if and only if no other flag is set. The various bit positions are: 1 sonetLineNoDefect 2 sonetLineAIS 4 sonetLineRDI")
_SonetLineCurrentESs_Type = PerfCurrentCount
_SonetLineCurrentESs_Object = MibTableColumn
sonetLineCurrentESs = _SonetLineCurrentESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 1, 1, 2),
    _SonetLineCurrentESs_Type()
)
sonetLineCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineCurrentESs.setDescription("The counter associated with the number of Errored Seconds encountered by a SONET/SDH Line in the current 15 minute interval.")
_SonetLineCurrentSESs_Type = PerfCurrentCount
_SonetLineCurrentSESs_Object = MibTableColumn
sonetLineCurrentSESs = _SonetLineCurrentSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 1, 1, 3),
    _SonetLineCurrentSESs_Type()
)
sonetLineCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineCurrentSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered by a SONET/SDH Line in the current 15 minute interval.")
_SonetLineCurrentCVs_Type = PerfCurrentCount
_SonetLineCurrentCVs_Object = MibTableColumn
sonetLineCurrentCVs = _SonetLineCurrentCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 1, 1, 4),
    _SonetLineCurrentCVs_Type()
)
sonetLineCurrentCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineCurrentCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineCurrentCVs.setDescription("The counter associated with the number of Coding Violations encountered by a SONET/SDH Line in the current 15 minute interval.")
_SonetLineCurrentUASs_Type = PerfCurrentCount
_SonetLineCurrentUASs_Object = MibTableColumn
sonetLineCurrentUASs = _SonetLineCurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 1, 1, 5),
    _SonetLineCurrentUASs_Type()
)
sonetLineCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineCurrentUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered by a SONET/SDH Line in the current 15 minute interval.")
_SonetLineIntervalTable_Object = MibTable
sonetLineIntervalTable = _SonetLineIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 2)
)
if mibBuilder.loadTexts:
    sonetLineIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineIntervalTable.setDescription("The SONET/SDH Line Interval table.")
_SonetLineIntervalEntry_Object = MibTableRow
sonetLineIntervalEntry = _SonetLineIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 2, 1)
)
sonetLineIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "SONET-MIB", "sonetLineIntervalNumber"),
)
if mibBuilder.loadTexts:
    sonetLineIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineIntervalEntry.setDescription("An entry in the SONET/SDH Line Interval table.")


class _SonetLineIntervalNumber_Type(Integer32):
    """Custom type sonetLineIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SonetLineIntervalNumber_Type.__name__ = "Integer32"
_SonetLineIntervalNumber_Object = MibTableColumn
sonetLineIntervalNumber = _SonetLineIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 2, 1, 1),
    _SonetLineIntervalNumber_Type()
)
sonetLineIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sonetLineIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_SonetLineIntervalESs_Type = PerfIntervalCount
_SonetLineIntervalESs_Object = MibTableColumn
sonetLineIntervalESs = _SonetLineIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 2, 1, 2),
    _SonetLineIntervalESs_Type()
)
sonetLineIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineIntervalESs.setDescription("The counter associated with the number of Errored Seconds encountered by a SONET/SDH Line in a particular 15-minute interval in the past 24 hours.")
_SonetLineIntervalSESs_Type = PerfIntervalCount
_SonetLineIntervalSESs_Object = MibTableColumn
sonetLineIntervalSESs = _SonetLineIntervalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 2, 1, 3),
    _SonetLineIntervalSESs_Type()
)
sonetLineIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineIntervalSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered by a SONET/SDH Line in a particular 15-minute interval in the past 24 hours.")
_SonetLineIntervalCVs_Type = PerfIntervalCount
_SonetLineIntervalCVs_Object = MibTableColumn
sonetLineIntervalCVs = _SonetLineIntervalCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 2, 1, 4),
    _SonetLineIntervalCVs_Type()
)
sonetLineIntervalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineIntervalCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineIntervalCVs.setDescription("The counter associated with the number of Coding Violations encountered by a SONET/SDH Line in a particular 15-minute interval in the past 24 hours.")
_SonetLineIntervalUASs_Type = PerfIntervalCount
_SonetLineIntervalUASs_Object = MibTableColumn
sonetLineIntervalUASs = _SonetLineIntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 2, 1, 5),
    _SonetLineIntervalUASs_Type()
)
sonetLineIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineIntervalUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered by a SONET/SDH Line in a particular 15-minute interval in the past 24 hours.")
_SonetLineIntervalValidData_Type = TruthValue
_SonetLineIntervalValidData_Object = MibTableColumn
sonetLineIntervalValidData = _SonetLineIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 3, 2, 1, 6),
    _SonetLineIntervalValidData_Type()
)
sonetLineIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetLineIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_SonetFarEndLine_ObjectIdentity = ObjectIdentity
sonetFarEndLine = _SonetFarEndLine_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4)
)
_SonetFarEndLineCurrentTable_Object = MibTable
sonetFarEndLineCurrentTable = _SonetFarEndLineCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 1)
)
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentTable.setDescription("The SONET/SDH Far End Line Current table.")
_SonetFarEndLineCurrentEntry_Object = MibTableRow
sonetFarEndLineCurrentEntry = _SonetFarEndLineCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 1, 1)
)
sonetFarEndLineCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentEntry.setDescription("An entry in the SONET/SDH Far End Line Current table.")
_SonetFarEndLineCurrentESs_Type = PerfCurrentCount
_SonetFarEndLineCurrentESs_Object = MibTableColumn
sonetFarEndLineCurrentESs = _SonetFarEndLineCurrentESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 1, 1, 1),
    _SonetFarEndLineCurrentESs_Type()
)
sonetFarEndLineCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentESs.setDescription("The counter associated with the number of Far End Errored Seconds encountered by a SONET/SDH interface in the current 15 minute interval.")
_SonetFarEndLineCurrentSESs_Type = PerfCurrentCount
_SonetFarEndLineCurrentSESs_Object = MibTableColumn
sonetFarEndLineCurrentSESs = _SonetFarEndLineCurrentSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 1, 1, 2),
    _SonetFarEndLineCurrentSESs_Type()
)
sonetFarEndLineCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentSESs.setDescription("The counter associated with the number of Far End Severely Errored Seconds encountered by a SONET/SDH Medium/Section/Line interface in the current 15 minute interval.")
_SonetFarEndLineCurrentCVs_Type = PerfCurrentCount
_SonetFarEndLineCurrentCVs_Object = MibTableColumn
sonetFarEndLineCurrentCVs = _SonetFarEndLineCurrentCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 1, 1, 3),
    _SonetFarEndLineCurrentCVs_Type()
)
sonetFarEndLineCurrentCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentCVs.setDescription("The counter associated with the number of Far End Coding Violations reported via the far end block error count encountered by a SONET/SDH Medium/Section/Line interface in the current 15 minute interval.")
_SonetFarEndLineCurrentUASs_Type = PerfCurrentCount
_SonetFarEndLineCurrentUASs_Object = MibTableColumn
sonetFarEndLineCurrentUASs = _SonetFarEndLineCurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 1, 1, 4),
    _SonetFarEndLineCurrentUASs_Type()
)
sonetFarEndLineCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineCurrentUASs.setDescription("The counter associated with the number of Far End Unavailable Seconds encountered by a SONET/SDH Medium/Section/Line interface in the current 15 minute interval.")
_SonetFarEndLineIntervalTable_Object = MibTable
sonetFarEndLineIntervalTable = _SonetFarEndLineIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 2)
)
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalTable.setDescription("The SONET/SDH Far End Line Interval table.")
_SonetFarEndLineIntervalEntry_Object = MibTableRow
sonetFarEndLineIntervalEntry = _SonetFarEndLineIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 2, 1)
)
sonetFarEndLineIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "SONET-MIB", "sonetFarEndLineIntervalNumber"),
)
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalEntry.setDescription("An entry in the SONET/SDH Far End Line Interval table.")


class _SonetFarEndLineIntervalNumber_Type(Integer32):
    """Custom type sonetFarEndLineIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SonetFarEndLineIntervalNumber_Type.__name__ = "Integer32"
_SonetFarEndLineIntervalNumber_Object = MibTableColumn
sonetFarEndLineIntervalNumber = _SonetFarEndLineIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 2, 1, 1),
    _SonetFarEndLineIntervalNumber_Type()
)
sonetFarEndLineIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_SonetFarEndLineIntervalESs_Type = PerfIntervalCount
_SonetFarEndLineIntervalESs_Object = MibTableColumn
sonetFarEndLineIntervalESs = _SonetFarEndLineIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 2, 1, 2),
    _SonetFarEndLineIntervalESs_Type()
)
sonetFarEndLineIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalESs.setDescription("The counter associated with the number of Far End Errored Seconds encountered by a SONET/SDH Line interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndLineIntervalSESs_Type = PerfIntervalCount
_SonetFarEndLineIntervalSESs_Object = MibTableColumn
sonetFarEndLineIntervalSESs = _SonetFarEndLineIntervalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 2, 1, 3),
    _SonetFarEndLineIntervalSESs_Type()
)
sonetFarEndLineIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalSESs.setDescription("The counter associated with the number of Far End Severely Errored Seconds encountered by a SONET/SDH Line interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndLineIntervalCVs_Type = PerfIntervalCount
_SonetFarEndLineIntervalCVs_Object = MibTableColumn
sonetFarEndLineIntervalCVs = _SonetFarEndLineIntervalCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 2, 1, 4),
    _SonetFarEndLineIntervalCVs_Type()
)
sonetFarEndLineIntervalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalCVs.setDescription("The counter associated with the number of Far End Coding Violations reported via the far end block error count encountered by a SONET/SDH Line interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndLineIntervalUASs_Type = PerfIntervalCount
_SonetFarEndLineIntervalUASs_Object = MibTableColumn
sonetFarEndLineIntervalUASs = _SonetFarEndLineIntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 2, 1, 5),
    _SonetFarEndLineIntervalUASs_Type()
)
sonetFarEndLineIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalUASs.setDescription("The counter associated with the number of Far End Unavailable Seconds encountered by a SONET/SDH Line interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndLineIntervalValidData_Type = TruthValue
_SonetFarEndLineIntervalValidData_Object = MibTableColumn
sonetFarEndLineIntervalValidData = _SonetFarEndLineIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 1, 4, 2, 1, 6),
    _SonetFarEndLineIntervalValidData_Type()
)
sonetFarEndLineIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_SonetObjectsPath_ObjectIdentity = ObjectIdentity
sonetObjectsPath = _SonetObjectsPath_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 2)
)
_SonetPath_ObjectIdentity = ObjectIdentity
sonetPath = _SonetPath_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1)
)
_SonetPathCurrentTable_Object = MibTable
sonetPathCurrentTable = _SonetPathCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 1)
)
if mibBuilder.loadTexts:
    sonetPathCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathCurrentTable.setDescription("The SONET/SDH Path Current table.")
_SonetPathCurrentEntry_Object = MibTableRow
sonetPathCurrentEntry = _SonetPathCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 1, 1)
)
sonetPathCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    sonetPathCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathCurrentEntry.setDescription("An entry in the SONET/SDH Path Current table.")


class _SonetPathCurrentWidth_Type(Integer32):
    """Custom type sonetPathCurrentWidth based on Integer32"""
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
        *(("sts1", 1),
          ("sts3cSTM1", 2),
          ("sts12cSTM4", 3),
          ("sts24c", 4),
          ("sts48cSTM16", 5),
          ("sts192cSTM64", 6),
          ("sts768cSTM256", 7))
    )


_SonetPathCurrentWidth_Type.__name__ = "Integer32"
_SonetPathCurrentWidth_Object = MibTableColumn
sonetPathCurrentWidth = _SonetPathCurrentWidth_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 1, 1, 1),
    _SonetPathCurrentWidth_Type()
)
sonetPathCurrentWidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sonetPathCurrentWidth.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathCurrentWidth.setDescription("A value that indicates the type of the SONET/SDH Path. For SONET, the assigned types are the STS-Nc SPEs, where N = 1, 3, 12, 24, 48, 192 and 768. STS-1 is equal to 51.84 Mbps. For SDH, the assigned types are the STM-Nc VCs, where N = 1, 4, 16, 64 and 256.")


class _SonetPathCurrentStatus_Type(Integer32):
    """Custom type sonetPathCurrentStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 62),
    )


_SonetPathCurrentStatus_Type.__name__ = "Integer32"
_SonetPathCurrentStatus_Object = MibTableColumn
sonetPathCurrentStatus = _SonetPathCurrentStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 1, 1, 2),
    _SonetPathCurrentStatus_Type()
)
sonetPathCurrentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathCurrentStatus.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathCurrentStatus.setDescription("This variable indicates the status of the interface. The sonetPathCurrentStatus is a bit map represented as a sum, therefore, it can represent multiple defects simultaneously. The sonetPathNoDefect should be set if and only if no other flag is set. The various bit positions are: 1 sonetPathNoDefect 2 sonetPathSTSLOP 4 sonetPathSTSAIS 8 sonetPathSTSRDI 16 sonetPathUnequipped 32 sonetPathSignalLabelMismatch")
_SonetPathCurrentESs_Type = PerfCurrentCount
_SonetPathCurrentESs_Object = MibTableColumn
sonetPathCurrentESs = _SonetPathCurrentESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 1, 1, 3),
    _SonetPathCurrentESs_Type()
)
sonetPathCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathCurrentESs.setDescription("The counter associated with the number of Errored Seconds encountered by a SONET/SDH Path in the current 15 minute interval.")
_SonetPathCurrentSESs_Type = PerfCurrentCount
_SonetPathCurrentSESs_Object = MibTableColumn
sonetPathCurrentSESs = _SonetPathCurrentSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 1, 1, 4),
    _SonetPathCurrentSESs_Type()
)
sonetPathCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathCurrentSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered by a SONET/SDH Path in the current 15 minute interval.")
_SonetPathCurrentCVs_Type = PerfCurrentCount
_SonetPathCurrentCVs_Object = MibTableColumn
sonetPathCurrentCVs = _SonetPathCurrentCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 1, 1, 5),
    _SonetPathCurrentCVs_Type()
)
sonetPathCurrentCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathCurrentCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathCurrentCVs.setDescription("The counter associated with the number of Coding Violations encountered by a SONET/SDH Path in the current 15 minute interval.")
_SonetPathCurrentUASs_Type = PerfCurrentCount
_SonetPathCurrentUASs_Object = MibTableColumn
sonetPathCurrentUASs = _SonetPathCurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 1, 1, 6),
    _SonetPathCurrentUASs_Type()
)
sonetPathCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathCurrentUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered by a Path in the current 15 minute interval.")
_SonetPathIntervalTable_Object = MibTable
sonetPathIntervalTable = _SonetPathIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 2)
)
if mibBuilder.loadTexts:
    sonetPathIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathIntervalTable.setDescription("The SONET/SDH Path Interval table.")
_SonetPathIntervalEntry_Object = MibTableRow
sonetPathIntervalEntry = _SonetPathIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 2, 1)
)
sonetPathIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "SONET-MIB", "sonetPathIntervalNumber"),
)
if mibBuilder.loadTexts:
    sonetPathIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathIntervalEntry.setDescription("An entry in the SONET/SDH Path Interval table.")


class _SonetPathIntervalNumber_Type(Integer32):
    """Custom type sonetPathIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SonetPathIntervalNumber_Type.__name__ = "Integer32"
_SonetPathIntervalNumber_Object = MibTableColumn
sonetPathIntervalNumber = _SonetPathIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 2, 1, 1),
    _SonetPathIntervalNumber_Type()
)
sonetPathIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sonetPathIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_SonetPathIntervalESs_Type = PerfIntervalCount
_SonetPathIntervalESs_Object = MibTableColumn
sonetPathIntervalESs = _SonetPathIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 2, 1, 2),
    _SonetPathIntervalESs_Type()
)
sonetPathIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathIntervalESs.setDescription("The counter associated with the number of Errored Seconds encountered by a SONET/SDH Path in a particular 15-minute interval in the past 24 hours.")
_SonetPathIntervalSESs_Type = PerfIntervalCount
_SonetPathIntervalSESs_Object = MibTableColumn
sonetPathIntervalSESs = _SonetPathIntervalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 2, 1, 3),
    _SonetPathIntervalSESs_Type()
)
sonetPathIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathIntervalSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered by a SONET/SDH Path in a particular 15-minute interval in the past 24 hours.")
_SonetPathIntervalCVs_Type = PerfIntervalCount
_SonetPathIntervalCVs_Object = MibTableColumn
sonetPathIntervalCVs = _SonetPathIntervalCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 2, 1, 4),
    _SonetPathIntervalCVs_Type()
)
sonetPathIntervalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathIntervalCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathIntervalCVs.setDescription("The counter associated with the number of Coding Violations encountered by a SONET/SDH Path in a particular 15-minute interval in the past 24 hours.")
_SonetPathIntervalUASs_Type = PerfIntervalCount
_SonetPathIntervalUASs_Object = MibTableColumn
sonetPathIntervalUASs = _SonetPathIntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 2, 1, 5),
    _SonetPathIntervalUASs_Type()
)
sonetPathIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathIntervalUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered by a Path in a particular 15-minute interval in the past 24 hours.")
_SonetPathIntervalValidData_Type = TruthValue
_SonetPathIntervalValidData_Object = MibTableColumn
sonetPathIntervalValidData = _SonetPathIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 1, 2, 1, 6),
    _SonetPathIntervalValidData_Type()
)
sonetPathIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetPathIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_SonetFarEndPath_ObjectIdentity = ObjectIdentity
sonetFarEndPath = _SonetFarEndPath_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2)
)
_SonetFarEndPathCurrentTable_Object = MibTable
sonetFarEndPathCurrentTable = _SonetFarEndPathCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 1)
)
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentTable.setDescription("The SONET/SDH Far End Path Current table.")
_SonetFarEndPathCurrentEntry_Object = MibTableRow
sonetFarEndPathCurrentEntry = _SonetFarEndPathCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 1, 1)
)
sonetFarEndPathCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentEntry.setDescription("An entry in the SONET/SDH Far End Path Current table.")
_SonetFarEndPathCurrentESs_Type = PerfCurrentCount
_SonetFarEndPathCurrentESs_Object = MibTableColumn
sonetFarEndPathCurrentESs = _SonetFarEndPathCurrentESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 1, 1, 1),
    _SonetFarEndPathCurrentESs_Type()
)
sonetFarEndPathCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentESs.setDescription("The counter associated with the number of Far End Errored Seconds encountered by a SONET/SDH interface in the current 15 minute interval.")
_SonetFarEndPathCurrentSESs_Type = PerfCurrentCount
_SonetFarEndPathCurrentSESs_Object = MibTableColumn
sonetFarEndPathCurrentSESs = _SonetFarEndPathCurrentSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 1, 1, 2),
    _SonetFarEndPathCurrentSESs_Type()
)
sonetFarEndPathCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentSESs.setDescription("The counter associated with the number of Far End Severely Errored Seconds encountered by a SONET/SDH Path interface in the current 15 minute interval.")
_SonetFarEndPathCurrentCVs_Type = PerfCurrentCount
_SonetFarEndPathCurrentCVs_Object = MibTableColumn
sonetFarEndPathCurrentCVs = _SonetFarEndPathCurrentCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 1, 1, 3),
    _SonetFarEndPathCurrentCVs_Type()
)
sonetFarEndPathCurrentCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentCVs.setDescription("The counter associated with the number of Far End Coding Violations reported via the far end block error count encountered by a SONET/SDH Path interface in the current 15 minute interval.")
_SonetFarEndPathCurrentUASs_Type = PerfCurrentCount
_SonetFarEndPathCurrentUASs_Object = MibTableColumn
sonetFarEndPathCurrentUASs = _SonetFarEndPathCurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 1, 1, 4),
    _SonetFarEndPathCurrentUASs_Type()
)
sonetFarEndPathCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathCurrentUASs.setDescription("The counter associated with the number of Far End Unavailable Seconds encountered by a SONET/SDH Path interface in the current 15 minute interval.")
_SonetFarEndPathIntervalTable_Object = MibTable
sonetFarEndPathIntervalTable = _SonetFarEndPathIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 2)
)
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalTable.setDescription("The SONET/SDH Far End Path Interval table.")
_SonetFarEndPathIntervalEntry_Object = MibTableRow
sonetFarEndPathIntervalEntry = _SonetFarEndPathIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 2, 1)
)
sonetFarEndPathIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "SONET-MIB", "sonetFarEndPathIntervalNumber"),
)
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalEntry.setDescription("An entry in the SONET/SDH Far End Path Interval table.")


class _SonetFarEndPathIntervalNumber_Type(Integer32):
    """Custom type sonetFarEndPathIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SonetFarEndPathIntervalNumber_Type.__name__ = "Integer32"
_SonetFarEndPathIntervalNumber_Object = MibTableColumn
sonetFarEndPathIntervalNumber = _SonetFarEndPathIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 2, 1, 1),
    _SonetFarEndPathIntervalNumber_Type()
)
sonetFarEndPathIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_SonetFarEndPathIntervalESs_Type = PerfIntervalCount
_SonetFarEndPathIntervalESs_Object = MibTableColumn
sonetFarEndPathIntervalESs = _SonetFarEndPathIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 2, 1, 2),
    _SonetFarEndPathIntervalESs_Type()
)
sonetFarEndPathIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalESs.setDescription("The counter associated with the number of Far End Errored Seconds encountered by a SONET/SDH Path interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndPathIntervalSESs_Type = PerfIntervalCount
_SonetFarEndPathIntervalSESs_Object = MibTableColumn
sonetFarEndPathIntervalSESs = _SonetFarEndPathIntervalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 2, 1, 3),
    _SonetFarEndPathIntervalSESs_Type()
)
sonetFarEndPathIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalSESs.setDescription("The counter associated with the number of Far End Severely Errored Seconds encountered by a SONET/SDH Path interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndPathIntervalCVs_Type = PerfIntervalCount
_SonetFarEndPathIntervalCVs_Object = MibTableColumn
sonetFarEndPathIntervalCVs = _SonetFarEndPathIntervalCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 2, 1, 4),
    _SonetFarEndPathIntervalCVs_Type()
)
sonetFarEndPathIntervalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalCVs.setDescription("The counter associated with the number of Far End Coding Violations reported via the far end block error count encountered by a SONET/SDH Path interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndPathIntervalUASs_Type = PerfIntervalCount
_SonetFarEndPathIntervalUASs_Object = MibTableColumn
sonetFarEndPathIntervalUASs = _SonetFarEndPathIntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 2, 1, 5),
    _SonetFarEndPathIntervalUASs_Type()
)
sonetFarEndPathIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalUASs.setDescription("The counter associated with the number of Far End Unavailable Seconds encountered by a SONET/SDH Path interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndPathIntervalValidData_Type = TruthValue
_SonetFarEndPathIntervalValidData_Object = MibTableColumn
sonetFarEndPathIntervalValidData = _SonetFarEndPathIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 2, 2, 2, 1, 6),
    _SonetFarEndPathIntervalValidData_Type()
)
sonetFarEndPathIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_SonetObjectsVT_ObjectIdentity = ObjectIdentity
sonetObjectsVT = _SonetObjectsVT_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 3)
)
_SonetVT_ObjectIdentity = ObjectIdentity
sonetVT = _SonetVT_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1)
)
_SonetVTCurrentTable_Object = MibTable
sonetVTCurrentTable = _SonetVTCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 1)
)
if mibBuilder.loadTexts:
    sonetVTCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTCurrentTable.setDescription("The SONET/SDH VT Current table.")
_SonetVTCurrentEntry_Object = MibTableRow
sonetVTCurrentEntry = _SonetVTCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 1, 1)
)
sonetVTCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    sonetVTCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTCurrentEntry.setDescription("An entry in the SONET/SDH VT Current table.")


class _SonetVTCurrentWidth_Type(Integer32):
    """Custom type sonetVTCurrentWidth based on Integer32"""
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
        *(("vtWidth15VC11", 1),
          ("vtWidth2VC12", 2),
          ("vtWidth3", 3),
          ("vtWidth6VC2", 4),
          ("vtWidth6c", 5))
    )


_SonetVTCurrentWidth_Type.__name__ = "Integer32"
_SonetVTCurrentWidth_Object = MibTableColumn
sonetVTCurrentWidth = _SonetVTCurrentWidth_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 1, 1, 1),
    _SonetVTCurrentWidth_Type()
)
sonetVTCurrentWidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sonetVTCurrentWidth.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTCurrentWidth.setDescription("A value that indicates the type of the SONET VT and SDH VC. Assigned widths are VT1.5/VC11, VT2/VC12, VT3, VT6/VC2, and VT6c.")


class _SonetVTCurrentStatus_Type(Integer32):
    """Custom type sonetVTCurrentStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 126),
    )


_SonetVTCurrentStatus_Type.__name__ = "Integer32"
_SonetVTCurrentStatus_Object = MibTableColumn
sonetVTCurrentStatus = _SonetVTCurrentStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 1, 1, 2),
    _SonetVTCurrentStatus_Type()
)
sonetVTCurrentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTCurrentStatus.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTCurrentStatus.setDescription("This variable indicates the status of the interface. The sonetVTCurrentStatus is a bit map represented as a sum, therefore, it can represent multiple defects and failures simultaneously. The sonetVTNoDefect should be set if and only if no other flag is set. The various bit positions are: 1 sonetVTNoDefect 2 sonetVTLOP 4 sonetVTPathAIS 8 sonetVTPathRDI 16 sonetVTPathRFI 32 sonetVTUnequipped 64 sonetVTSignalLabelMismatch")
_SonetVTCurrentESs_Type = PerfCurrentCount
_SonetVTCurrentESs_Object = MibTableColumn
sonetVTCurrentESs = _SonetVTCurrentESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 1, 1, 3),
    _SonetVTCurrentESs_Type()
)
sonetVTCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTCurrentESs.setDescription("The counter associated with the number of Errored Seconds encountered by a SONET/SDH VT in the current 15 minute interval.")
_SonetVTCurrentSESs_Type = PerfCurrentCount
_SonetVTCurrentSESs_Object = MibTableColumn
sonetVTCurrentSESs = _SonetVTCurrentSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 1, 1, 4),
    _SonetVTCurrentSESs_Type()
)
sonetVTCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTCurrentSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered by a SONET/SDH VT in the current 15 minute interval.")
_SonetVTCurrentCVs_Type = PerfCurrentCount
_SonetVTCurrentCVs_Object = MibTableColumn
sonetVTCurrentCVs = _SonetVTCurrentCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 1, 1, 5),
    _SonetVTCurrentCVs_Type()
)
sonetVTCurrentCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTCurrentCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTCurrentCVs.setDescription("The counter associated with the number of Coding Violations encountered by a SONET/SDH VT in the current 15 minute interval.")
_SonetVTCurrentUASs_Type = PerfCurrentCount
_SonetVTCurrentUASs_Object = MibTableColumn
sonetVTCurrentUASs = _SonetVTCurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 1, 1, 6),
    _SonetVTCurrentUASs_Type()
)
sonetVTCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTCurrentUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered by a VT in the current 15 minute interval.")
_SonetVTIntervalTable_Object = MibTable
sonetVTIntervalTable = _SonetVTIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 2)
)
if mibBuilder.loadTexts:
    sonetVTIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTIntervalTable.setDescription("The SONET/SDH VT Interval table.")
_SonetVTIntervalEntry_Object = MibTableRow
sonetVTIntervalEntry = _SonetVTIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 2, 1)
)
sonetVTIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "SONET-MIB", "sonetVTIntervalNumber"),
)
if mibBuilder.loadTexts:
    sonetVTIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTIntervalEntry.setDescription("An entry in the SONET/SDH VT Interval table.")


class _SonetVTIntervalNumber_Type(Integer32):
    """Custom type sonetVTIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SonetVTIntervalNumber_Type.__name__ = "Integer32"
_SonetVTIntervalNumber_Object = MibTableColumn
sonetVTIntervalNumber = _SonetVTIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 2, 1, 1),
    _SonetVTIntervalNumber_Type()
)
sonetVTIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sonetVTIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_SonetVTIntervalESs_Type = PerfIntervalCount
_SonetVTIntervalESs_Object = MibTableColumn
sonetVTIntervalESs = _SonetVTIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 2, 1, 2),
    _SonetVTIntervalESs_Type()
)
sonetVTIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTIntervalESs.setDescription("The counter associated with the number of Errored Seconds encountered by a SONET/SDH VT in a particular 15-minute interval in the past 24 hours.")
_SonetVTIntervalSESs_Type = PerfIntervalCount
_SonetVTIntervalSESs_Object = MibTableColumn
sonetVTIntervalSESs = _SonetVTIntervalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 2, 1, 3),
    _SonetVTIntervalSESs_Type()
)
sonetVTIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTIntervalSESs.setDescription("The counter associated with the number of Severely Errored Seconds encountered by a SONET/SDH VT in a particular 15-minute interval in the past 24 hours.")
_SonetVTIntervalCVs_Type = PerfIntervalCount
_SonetVTIntervalCVs_Object = MibTableColumn
sonetVTIntervalCVs = _SonetVTIntervalCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 2, 1, 4),
    _SonetVTIntervalCVs_Type()
)
sonetVTIntervalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTIntervalCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTIntervalCVs.setDescription("The counter associated with the number of Coding Violations encountered by a SONET/SDH VT in a particular 15-minute interval in the past 24 hours.")
_SonetVTIntervalUASs_Type = PerfIntervalCount
_SonetVTIntervalUASs_Object = MibTableColumn
sonetVTIntervalUASs = _SonetVTIntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 2, 1, 5),
    _SonetVTIntervalUASs_Type()
)
sonetVTIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTIntervalUASs.setDescription("The counter associated with the number of Unavailable Seconds encountered by a VT in a particular 15-minute interval in the past 24 hours.")
_SonetVTIntervalValidData_Type = TruthValue
_SonetVTIntervalValidData_Object = MibTableColumn
sonetVTIntervalValidData = _SonetVTIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 1, 2, 1, 6),
    _SonetVTIntervalValidData_Type()
)
sonetVTIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetVTIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_SonetFarEndVT_ObjectIdentity = ObjectIdentity
sonetFarEndVT = _SonetFarEndVT_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2)
)
_SonetFarEndVTCurrentTable_Object = MibTable
sonetFarEndVTCurrentTable = _SonetFarEndVTCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 1)
)
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentTable.setDescription("The SONET/SDH Far End VT Current table.")
_SonetFarEndVTCurrentEntry_Object = MibTableRow
sonetFarEndVTCurrentEntry = _SonetFarEndVTCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 1, 1)
)
sonetFarEndVTCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentEntry.setDescription("An entry in the SONET/SDH Far End VT Current table.")
_SonetFarEndVTCurrentESs_Type = PerfCurrentCount
_SonetFarEndVTCurrentESs_Object = MibTableColumn
sonetFarEndVTCurrentESs = _SonetFarEndVTCurrentESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 1, 1, 1),
    _SonetFarEndVTCurrentESs_Type()
)
sonetFarEndVTCurrentESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentESs.setDescription("The counter associated with the number of Far End Errored Seconds encountered by a SONET/SDH interface in the current 15 minute interval.")
_SonetFarEndVTCurrentSESs_Type = PerfCurrentCount
_SonetFarEndVTCurrentSESs_Object = MibTableColumn
sonetFarEndVTCurrentSESs = _SonetFarEndVTCurrentSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 1, 1, 2),
    _SonetFarEndVTCurrentSESs_Type()
)
sonetFarEndVTCurrentSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentSESs.setDescription("The counter associated with the number of Far End Severely Errored Seconds encountered by a SONET/SDH VT interface in the current 15 minute interval.")
_SonetFarEndVTCurrentCVs_Type = PerfCurrentCount
_SonetFarEndVTCurrentCVs_Object = MibTableColumn
sonetFarEndVTCurrentCVs = _SonetFarEndVTCurrentCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 1, 1, 3),
    _SonetFarEndVTCurrentCVs_Type()
)
sonetFarEndVTCurrentCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentCVs.setDescription("The counter associated with the number of Far End Coding Violations reported via the far end block error count encountered by a SONET/SDH VT interface in the current 15 minute interval.")
_SonetFarEndVTCurrentUASs_Type = PerfCurrentCount
_SonetFarEndVTCurrentUASs_Object = MibTableColumn
sonetFarEndVTCurrentUASs = _SonetFarEndVTCurrentUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 1, 1, 4),
    _SonetFarEndVTCurrentUASs_Type()
)
sonetFarEndVTCurrentUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTCurrentUASs.setDescription("The counter associated with the number of Far End Unavailable Seconds encountered by a SONET/SDH VT interface in the current 15 minute interval.")
_SonetFarEndVTIntervalTable_Object = MibTable
sonetFarEndVTIntervalTable = _SonetFarEndVTIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 2)
)
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalTable.setDescription("The SONET/SDH Far End VT Interval table.")
_SonetFarEndVTIntervalEntry_Object = MibTableRow
sonetFarEndVTIntervalEntry = _SonetFarEndVTIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 2, 1)
)
sonetFarEndVTIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "SONET-MIB", "sonetFarEndVTIntervalNumber"),
)
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalEntry.setDescription("An entry in the SONET/SDH Far End VT Interval table.")


class _SonetFarEndVTIntervalNumber_Type(Integer32):
    """Custom type sonetFarEndVTIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SonetFarEndVTIntervalNumber_Type.__name__ = "Integer32"
_SonetFarEndVTIntervalNumber_Object = MibTableColumn
sonetFarEndVTIntervalNumber = _SonetFarEndVTIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 2, 1, 1),
    _SonetFarEndVTIntervalNumber_Type()
)
sonetFarEndVTIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and the interval identified by N is the interval immediately preceding the one identified by N-1.")
_SonetFarEndVTIntervalESs_Type = PerfIntervalCount
_SonetFarEndVTIntervalESs_Object = MibTableColumn
sonetFarEndVTIntervalESs = _SonetFarEndVTIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 2, 1, 2),
    _SonetFarEndVTIntervalESs_Type()
)
sonetFarEndVTIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalESs.setDescription("The counter associated with the number of Far End Errored Seconds encountered by a SONET/SDH VT interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndVTIntervalSESs_Type = PerfIntervalCount
_SonetFarEndVTIntervalSESs_Object = MibTableColumn
sonetFarEndVTIntervalSESs = _SonetFarEndVTIntervalSESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 2, 1, 3),
    _SonetFarEndVTIntervalSESs_Type()
)
sonetFarEndVTIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalSESs.setDescription("The counter associated with the number of Far End Severely Errored Seconds encountered by a SONET/SDH VT interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndVTIntervalCVs_Type = PerfIntervalCount
_SonetFarEndVTIntervalCVs_Object = MibTableColumn
sonetFarEndVTIntervalCVs = _SonetFarEndVTIntervalCVs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 2, 1, 4),
    _SonetFarEndVTIntervalCVs_Type()
)
sonetFarEndVTIntervalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalCVs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalCVs.setDescription("The counter associated with the number of Far End Coding Violations reported via the far end block error count encountered by a SONET/SDH VT interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndVTIntervalUASs_Type = PerfIntervalCount
_SonetFarEndVTIntervalUASs_Object = MibTableColumn
sonetFarEndVTIntervalUASs = _SonetFarEndVTIntervalUASs_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 2, 1, 5),
    _SonetFarEndVTIntervalUASs_Type()
)
sonetFarEndVTIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalUASs.setDescription("The counter associated with the number of Far End Unavailable Seconds encountered by a SONET/SDH VT interface in a particular 15-minute interval in the past 24 hours.")
_SonetFarEndVTIntervalValidData_Type = TruthValue
_SonetFarEndVTIntervalValidData_Object = MibTableColumn
sonetFarEndVTIntervalValidData = _SonetFarEndVTIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 39, 3, 2, 2, 1, 6),
    _SonetFarEndVTIntervalValidData_Type()
)
sonetFarEndVTIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_SonetConformance_ObjectIdentity = ObjectIdentity
sonetConformance = _SonetConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 4)
)
_SonetGroups_ObjectIdentity = ObjectIdentity
sonetGroups = _SonetGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1)
)
_SonetCompliances_ObjectIdentity = ObjectIdentity
sonetCompliances = _SonetCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 2)
)

# Managed Objects groups

sonetMediumStuff = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 1)
)
sonetMediumStuff.setObjects(
      *(("SONET-MIB", "sonetMediumType"),
        ("SONET-MIB", "sonetMediumTimeElapsed"),
        ("SONET-MIB", "sonetMediumValidIntervals"),
        ("SONET-MIB", "sonetMediumLineCoding"),
        ("SONET-MIB", "sonetMediumLineType"),
        ("SONET-MIB", "sonetMediumCircuitIdentifier"))
)
if mibBuilder.loadTexts:
    sonetMediumStuff.setStatus("deprecated")
if mibBuilder.loadTexts:
    sonetMediumStuff.setDescription("A collection of objects providing configuration information applicable to all SONET/SDH interfaces.")

sonetSectionStuff = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 2)
)
sonetSectionStuff.setObjects(
      *(("SONET-MIB", "sonetSectionCurrentStatus"),
        ("SONET-MIB", "sonetSectionCurrentESs"),
        ("SONET-MIB", "sonetSectionCurrentSESs"),
        ("SONET-MIB", "sonetSectionCurrentSEFSs"),
        ("SONET-MIB", "sonetSectionCurrentCVs"),
        ("SONET-MIB", "sonetSectionIntervalESs"),
        ("SONET-MIB", "sonetSectionIntervalSESs"),
        ("SONET-MIB", "sonetSectionIntervalSEFSs"),
        ("SONET-MIB", "sonetSectionIntervalCVs"))
)
if mibBuilder.loadTexts:
    sonetSectionStuff.setStatus("deprecated")
if mibBuilder.loadTexts:
    sonetSectionStuff.setDescription("A collection of objects providing information specific to SONET/SDH Section interfaces.")

sonetLineStuff = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 3)
)
sonetLineStuff.setObjects(
      *(("SONET-MIB", "sonetLineCurrentStatus"),
        ("SONET-MIB", "sonetLineCurrentESs"),
        ("SONET-MIB", "sonetLineCurrentSESs"),
        ("SONET-MIB", "sonetLineCurrentCVs"),
        ("SONET-MIB", "sonetLineCurrentUASs"),
        ("SONET-MIB", "sonetLineIntervalESs"),
        ("SONET-MIB", "sonetLineIntervalSESs"),
        ("SONET-MIB", "sonetLineIntervalCVs"),
        ("SONET-MIB", "sonetLineIntervalUASs"))
)
if mibBuilder.loadTexts:
    sonetLineStuff.setStatus("deprecated")
if mibBuilder.loadTexts:
    sonetLineStuff.setDescription("A collection of objects providing information specific to SONET/SDH Line interfaces.")

sonetFarEndLineStuff = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 4)
)
sonetFarEndLineStuff.setObjects(
      *(("SONET-MIB", "sonetFarEndLineCurrentESs"),
        ("SONET-MIB", "sonetFarEndLineCurrentSESs"),
        ("SONET-MIB", "sonetFarEndLineCurrentCVs"),
        ("SONET-MIB", "sonetFarEndLineCurrentUASs"),
        ("SONET-MIB", "sonetFarEndLineIntervalESs"),
        ("SONET-MIB", "sonetFarEndLineIntervalSESs"),
        ("SONET-MIB", "sonetFarEndLineIntervalCVs"),
        ("SONET-MIB", "sonetFarEndLineIntervalUASs"))
)
if mibBuilder.loadTexts:
    sonetFarEndLineStuff.setStatus("deprecated")
if mibBuilder.loadTexts:
    sonetFarEndLineStuff.setDescription("A collection of objects providing information specific to SONET/SDH Line interfaces, and maintaining Line Far End information.")

sonetPathStuff = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 5)
)
sonetPathStuff.setObjects(
      *(("SONET-MIB", "sonetPathCurrentWidth"),
        ("SONET-MIB", "sonetPathCurrentStatus"),
        ("SONET-MIB", "sonetPathCurrentESs"),
        ("SONET-MIB", "sonetPathCurrentSESs"),
        ("SONET-MIB", "sonetPathCurrentCVs"),
        ("SONET-MIB", "sonetPathCurrentUASs"),
        ("SONET-MIB", "sonetPathIntervalESs"),
        ("SONET-MIB", "sonetPathIntervalSESs"),
        ("SONET-MIB", "sonetPathIntervalCVs"),
        ("SONET-MIB", "sonetPathIntervalUASs"))
)
if mibBuilder.loadTexts:
    sonetPathStuff.setStatus("deprecated")
if mibBuilder.loadTexts:
    sonetPathStuff.setDescription("A collection of objects providing information specific to SONET/SDH Path interfaces.")

sonetFarEndPathStuff = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 6)
)
sonetFarEndPathStuff.setObjects(
      *(("SONET-MIB", "sonetFarEndPathCurrentESs"),
        ("SONET-MIB", "sonetFarEndPathCurrentSESs"),
        ("SONET-MIB", "sonetFarEndPathCurrentCVs"),
        ("SONET-MIB", "sonetFarEndPathCurrentUASs"),
        ("SONET-MIB", "sonetFarEndPathIntervalESs"),
        ("SONET-MIB", "sonetFarEndPathIntervalSESs"),
        ("SONET-MIB", "sonetFarEndPathIntervalCVs"),
        ("SONET-MIB", "sonetFarEndPathIntervalUASs"))
)
if mibBuilder.loadTexts:
    sonetFarEndPathStuff.setStatus("deprecated")
if mibBuilder.loadTexts:
    sonetFarEndPathStuff.setDescription("A collection of objects providing information specific to SONET/SDH Path interfaces, and maintaining Path Far End information.")

sonetVTStuff = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 7)
)
sonetVTStuff.setObjects(
      *(("SONET-MIB", "sonetVTCurrentWidth"),
        ("SONET-MIB", "sonetVTCurrentStatus"),
        ("SONET-MIB", "sonetVTCurrentESs"),
        ("SONET-MIB", "sonetVTCurrentSESs"),
        ("SONET-MIB", "sonetVTCurrentCVs"),
        ("SONET-MIB", "sonetVTCurrentUASs"),
        ("SONET-MIB", "sonetVTIntervalESs"),
        ("SONET-MIB", "sonetVTIntervalSESs"),
        ("SONET-MIB", "sonetVTIntervalCVs"),
        ("SONET-MIB", "sonetVTIntervalUASs"))
)
if mibBuilder.loadTexts:
    sonetVTStuff.setStatus("deprecated")
if mibBuilder.loadTexts:
    sonetVTStuff.setDescription("A collection of objects providing information specific to SONET/SDH VT interfaces.")

sonetFarEndVTStuff = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 8)
)
sonetFarEndVTStuff.setObjects(
      *(("SONET-MIB", "sonetFarEndVTCurrentESs"),
        ("SONET-MIB", "sonetFarEndVTCurrentSESs"),
        ("SONET-MIB", "sonetFarEndVTCurrentCVs"),
        ("SONET-MIB", "sonetFarEndVTCurrentUASs"),
        ("SONET-MIB", "sonetFarEndVTIntervalESs"),
        ("SONET-MIB", "sonetFarEndVTIntervalSESs"),
        ("SONET-MIB", "sonetFarEndVTIntervalCVs"),
        ("SONET-MIB", "sonetFarEndVTIntervalUASs"))
)
if mibBuilder.loadTexts:
    sonetFarEndVTStuff.setStatus("deprecated")
if mibBuilder.loadTexts:
    sonetFarEndVTStuff.setDescription("A collection of objects providing information specific to SONET/SDH VT interfaces, and maintaining VT Far End information.")

sonetMediumStuff2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 9)
)
sonetMediumStuff2.setObjects(
      *(("SONET-MIB", "sonetMediumType"),
        ("SONET-MIB", "sonetMediumTimeElapsed"),
        ("SONET-MIB", "sonetMediumValidIntervals"),
        ("SONET-MIB", "sonetMediumLineCoding"),
        ("SONET-MIB", "sonetMediumLineType"),
        ("SONET-MIB", "sonetMediumCircuitIdentifier"),
        ("SONET-MIB", "sonetMediumInvalidIntervals"),
        ("SONET-MIB", "sonetMediumLoopbackConfig"),
        ("SONET-MIB", "sonetSESthresholdSet"))
)
if mibBuilder.loadTexts:
    sonetMediumStuff2.setStatus("current")
if mibBuilder.loadTexts:
    sonetMediumStuff2.setDescription("A collection of objects providing configuration information applicable to all SONET/SDH interfaces.")

sonetSectionStuff2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 10)
)
sonetSectionStuff2.setObjects(
      *(("SONET-MIB", "sonetSectionCurrentStatus"),
        ("SONET-MIB", "sonetSectionCurrentESs"),
        ("SONET-MIB", "sonetSectionCurrentSESs"),
        ("SONET-MIB", "sonetSectionCurrentSEFSs"),
        ("SONET-MIB", "sonetSectionCurrentCVs"),
        ("SONET-MIB", "sonetSectionIntervalESs"),
        ("SONET-MIB", "sonetSectionIntervalSESs"),
        ("SONET-MIB", "sonetSectionIntervalSEFSs"),
        ("SONET-MIB", "sonetSectionIntervalCVs"),
        ("SONET-MIB", "sonetSectionIntervalValidData"))
)
if mibBuilder.loadTexts:
    sonetSectionStuff2.setStatus("current")
if mibBuilder.loadTexts:
    sonetSectionStuff2.setDescription("A collection of objects providing information specific to SONET/SDH Section interfaces.")

sonetLineStuff2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 11)
)
sonetLineStuff2.setObjects(
      *(("SONET-MIB", "sonetLineCurrentStatus"),
        ("SONET-MIB", "sonetLineCurrentESs"),
        ("SONET-MIB", "sonetLineCurrentSESs"),
        ("SONET-MIB", "sonetLineCurrentCVs"),
        ("SONET-MIB", "sonetLineCurrentUASs"),
        ("SONET-MIB", "sonetLineIntervalESs"),
        ("SONET-MIB", "sonetLineIntervalSESs"),
        ("SONET-MIB", "sonetLineIntervalCVs"),
        ("SONET-MIB", "sonetLineIntervalUASs"),
        ("SONET-MIB", "sonetLineIntervalValidData"))
)
if mibBuilder.loadTexts:
    sonetLineStuff2.setStatus("current")
if mibBuilder.loadTexts:
    sonetLineStuff2.setDescription("A collection of objects providing information specific to SONET/SDH Line interfaces.")

sonetPathStuff2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 12)
)
sonetPathStuff2.setObjects(
      *(("SONET-MIB", "sonetPathCurrentWidth"),
        ("SONET-MIB", "sonetPathCurrentStatus"),
        ("SONET-MIB", "sonetPathCurrentESs"),
        ("SONET-MIB", "sonetPathCurrentSESs"),
        ("SONET-MIB", "sonetPathCurrentCVs"),
        ("SONET-MIB", "sonetPathCurrentUASs"),
        ("SONET-MIB", "sonetPathIntervalESs"),
        ("SONET-MIB", "sonetPathIntervalSESs"),
        ("SONET-MIB", "sonetPathIntervalCVs"),
        ("SONET-MIB", "sonetPathIntervalUASs"),
        ("SONET-MIB", "sonetPathIntervalValidData"))
)
if mibBuilder.loadTexts:
    sonetPathStuff2.setStatus("current")
if mibBuilder.loadTexts:
    sonetPathStuff2.setDescription("A collection of objects providing information specific to SONET/SDH Path interfaces.")

sonetVTStuff2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 13)
)
sonetVTStuff2.setObjects(
      *(("SONET-MIB", "sonetVTCurrentWidth"),
        ("SONET-MIB", "sonetVTCurrentStatus"),
        ("SONET-MIB", "sonetVTCurrentESs"),
        ("SONET-MIB", "sonetVTCurrentSESs"),
        ("SONET-MIB", "sonetVTCurrentCVs"),
        ("SONET-MIB", "sonetVTCurrentUASs"),
        ("SONET-MIB", "sonetVTIntervalESs"),
        ("SONET-MIB", "sonetVTIntervalSESs"),
        ("SONET-MIB", "sonetVTIntervalCVs"),
        ("SONET-MIB", "sonetVTIntervalUASs"),
        ("SONET-MIB", "sonetVTIntervalValidData"))
)
if mibBuilder.loadTexts:
    sonetVTStuff2.setStatus("current")
if mibBuilder.loadTexts:
    sonetVTStuff2.setDescription("A collection of objects providing information specific to SONET/SDH VT interfaces.")

sonetFarEndLineStuff2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 14)
)
sonetFarEndLineStuff2.setObjects(
      *(("SONET-MIB", "sonetFarEndLineCurrentESs"),
        ("SONET-MIB", "sonetFarEndLineCurrentSESs"),
        ("SONET-MIB", "sonetFarEndLineCurrentCVs"),
        ("SONET-MIB", "sonetFarEndLineCurrentUASs"),
        ("SONET-MIB", "sonetFarEndLineIntervalESs"),
        ("SONET-MIB", "sonetFarEndLineIntervalSESs"),
        ("SONET-MIB", "sonetFarEndLineIntervalCVs"),
        ("SONET-MIB", "sonetFarEndLineIntervalUASs"),
        ("SONET-MIB", "sonetFarEndLineIntervalValidData"))
)
if mibBuilder.loadTexts:
    sonetFarEndLineStuff2.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndLineStuff2.setDescription("A collection of objects providing information specific to SONET/SDH Line interfaces, and maintaining Line Far End information.")

sonetFarEndPathStuff2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 15)
)
sonetFarEndPathStuff2.setObjects(
      *(("SONET-MIB", "sonetFarEndPathCurrentESs"),
        ("SONET-MIB", "sonetFarEndPathCurrentSESs"),
        ("SONET-MIB", "sonetFarEndPathCurrentCVs"),
        ("SONET-MIB", "sonetFarEndPathCurrentUASs"),
        ("SONET-MIB", "sonetFarEndPathIntervalESs"),
        ("SONET-MIB", "sonetFarEndPathIntervalSESs"),
        ("SONET-MIB", "sonetFarEndPathIntervalCVs"),
        ("SONET-MIB", "sonetFarEndPathIntervalUASs"),
        ("SONET-MIB", "sonetFarEndPathIntervalValidData"))
)
if mibBuilder.loadTexts:
    sonetFarEndPathStuff2.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndPathStuff2.setDescription("A collection of objects providing information specific to SONET/SDH Path interfaces, and maintaining Path Far End information.")

sonetFarEndVTStuff2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 1, 16)
)
sonetFarEndVTStuff2.setObjects(
      *(("SONET-MIB", "sonetFarEndVTCurrentESs"),
        ("SONET-MIB", "sonetFarEndVTCurrentSESs"),
        ("SONET-MIB", "sonetFarEndVTCurrentCVs"),
        ("SONET-MIB", "sonetFarEndVTCurrentUASs"),
        ("SONET-MIB", "sonetFarEndVTIntervalESs"),
        ("SONET-MIB", "sonetFarEndVTIntervalSESs"),
        ("SONET-MIB", "sonetFarEndVTIntervalCVs"),
        ("SONET-MIB", "sonetFarEndVTIntervalUASs"),
        ("SONET-MIB", "sonetFarEndVTIntervalValidData"))
)
if mibBuilder.loadTexts:
    sonetFarEndVTStuff2.setStatus("current")
if mibBuilder.loadTexts:
    sonetFarEndVTStuff2.setDescription("A collection of objects providing information specific to SONET/SDH VT interfaces, and maintaining VT Far End information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

sonetCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 2, 1)
)
sonetCompliance.setObjects(
      *(("SONET-MIB", "sonetMediumStuff"),
        ("SONET-MIB", "sonetSectionStuff"),
        ("SONET-MIB", "sonetLineStuff"),
        ("SONET-MIB", "sonetFarEndLineStuff"),
        ("SONET-MIB", "sonetPathStuff"),
        ("SONET-MIB", "sonetFarEndPathStuff"),
        ("SONET-MIB", "sonetVTStuff"),
        ("SONET-MIB", "sonetFarEndVTStuff"))
)
if mibBuilder.loadTexts:
    sonetCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    sonetCompliance.setDescription("The compliance statement for SONET/SDH interfaces.")

sonetCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 39, 4, 2, 2)
)
sonetCompliance2.setObjects(
      *(("SONET-MIB", "sonetMediumStuff2"),
        ("SONET-MIB", "sonetSectionStuff2"))
)
if mibBuilder.loadTexts:
    sonetCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    sonetCompliance2.setDescription("The compliance statement for SONET/SDH interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "SONET-MIB",
    **{"sonetMIB": sonetMIB,
       "sonetObjects": sonetObjects,
       "sonetMedium": sonetMedium,
       "sonetMediumTable": sonetMediumTable,
       "sonetMediumEntry": sonetMediumEntry,
       "sonetMediumType": sonetMediumType,
       "sonetMediumTimeElapsed": sonetMediumTimeElapsed,
       "sonetMediumValidIntervals": sonetMediumValidIntervals,
       "sonetMediumLineCoding": sonetMediumLineCoding,
       "sonetMediumLineType": sonetMediumLineType,
       "sonetMediumCircuitIdentifier": sonetMediumCircuitIdentifier,
       "sonetMediumInvalidIntervals": sonetMediumInvalidIntervals,
       "sonetMediumLoopbackConfig": sonetMediumLoopbackConfig,
       "sonetSESthresholdSet": sonetSESthresholdSet,
       "sonetSection": sonetSection,
       "sonetSectionCurrentTable": sonetSectionCurrentTable,
       "sonetSectionCurrentEntry": sonetSectionCurrentEntry,
       "sonetSectionCurrentStatus": sonetSectionCurrentStatus,
       "sonetSectionCurrentESs": sonetSectionCurrentESs,
       "sonetSectionCurrentSESs": sonetSectionCurrentSESs,
       "sonetSectionCurrentSEFSs": sonetSectionCurrentSEFSs,
       "sonetSectionCurrentCVs": sonetSectionCurrentCVs,
       "sonetSectionIntervalTable": sonetSectionIntervalTable,
       "sonetSectionIntervalEntry": sonetSectionIntervalEntry,
       "sonetSectionIntervalNumber": sonetSectionIntervalNumber,
       "sonetSectionIntervalESs": sonetSectionIntervalESs,
       "sonetSectionIntervalSESs": sonetSectionIntervalSESs,
       "sonetSectionIntervalSEFSs": sonetSectionIntervalSEFSs,
       "sonetSectionIntervalCVs": sonetSectionIntervalCVs,
       "sonetSectionIntervalValidData": sonetSectionIntervalValidData,
       "sonetLine": sonetLine,
       "sonetLineCurrentTable": sonetLineCurrentTable,
       "sonetLineCurrentEntry": sonetLineCurrentEntry,
       "sonetLineCurrentStatus": sonetLineCurrentStatus,
       "sonetLineCurrentESs": sonetLineCurrentESs,
       "sonetLineCurrentSESs": sonetLineCurrentSESs,
       "sonetLineCurrentCVs": sonetLineCurrentCVs,
       "sonetLineCurrentUASs": sonetLineCurrentUASs,
       "sonetLineIntervalTable": sonetLineIntervalTable,
       "sonetLineIntervalEntry": sonetLineIntervalEntry,
       "sonetLineIntervalNumber": sonetLineIntervalNumber,
       "sonetLineIntervalESs": sonetLineIntervalESs,
       "sonetLineIntervalSESs": sonetLineIntervalSESs,
       "sonetLineIntervalCVs": sonetLineIntervalCVs,
       "sonetLineIntervalUASs": sonetLineIntervalUASs,
       "sonetLineIntervalValidData": sonetLineIntervalValidData,
       "sonetFarEndLine": sonetFarEndLine,
       "sonetFarEndLineCurrentTable": sonetFarEndLineCurrentTable,
       "sonetFarEndLineCurrentEntry": sonetFarEndLineCurrentEntry,
       "sonetFarEndLineCurrentESs": sonetFarEndLineCurrentESs,
       "sonetFarEndLineCurrentSESs": sonetFarEndLineCurrentSESs,
       "sonetFarEndLineCurrentCVs": sonetFarEndLineCurrentCVs,
       "sonetFarEndLineCurrentUASs": sonetFarEndLineCurrentUASs,
       "sonetFarEndLineIntervalTable": sonetFarEndLineIntervalTable,
       "sonetFarEndLineIntervalEntry": sonetFarEndLineIntervalEntry,
       "sonetFarEndLineIntervalNumber": sonetFarEndLineIntervalNumber,
       "sonetFarEndLineIntervalESs": sonetFarEndLineIntervalESs,
       "sonetFarEndLineIntervalSESs": sonetFarEndLineIntervalSESs,
       "sonetFarEndLineIntervalCVs": sonetFarEndLineIntervalCVs,
       "sonetFarEndLineIntervalUASs": sonetFarEndLineIntervalUASs,
       "sonetFarEndLineIntervalValidData": sonetFarEndLineIntervalValidData,
       "sonetObjectsPath": sonetObjectsPath,
       "sonetPath": sonetPath,
       "sonetPathCurrentTable": sonetPathCurrentTable,
       "sonetPathCurrentEntry": sonetPathCurrentEntry,
       "sonetPathCurrentWidth": sonetPathCurrentWidth,
       "sonetPathCurrentStatus": sonetPathCurrentStatus,
       "sonetPathCurrentESs": sonetPathCurrentESs,
       "sonetPathCurrentSESs": sonetPathCurrentSESs,
       "sonetPathCurrentCVs": sonetPathCurrentCVs,
       "sonetPathCurrentUASs": sonetPathCurrentUASs,
       "sonetPathIntervalTable": sonetPathIntervalTable,
       "sonetPathIntervalEntry": sonetPathIntervalEntry,
       "sonetPathIntervalNumber": sonetPathIntervalNumber,
       "sonetPathIntervalESs": sonetPathIntervalESs,
       "sonetPathIntervalSESs": sonetPathIntervalSESs,
       "sonetPathIntervalCVs": sonetPathIntervalCVs,
       "sonetPathIntervalUASs": sonetPathIntervalUASs,
       "sonetPathIntervalValidData": sonetPathIntervalValidData,
       "sonetFarEndPath": sonetFarEndPath,
       "sonetFarEndPathCurrentTable": sonetFarEndPathCurrentTable,
       "sonetFarEndPathCurrentEntry": sonetFarEndPathCurrentEntry,
       "sonetFarEndPathCurrentESs": sonetFarEndPathCurrentESs,
       "sonetFarEndPathCurrentSESs": sonetFarEndPathCurrentSESs,
       "sonetFarEndPathCurrentCVs": sonetFarEndPathCurrentCVs,
       "sonetFarEndPathCurrentUASs": sonetFarEndPathCurrentUASs,
       "sonetFarEndPathIntervalTable": sonetFarEndPathIntervalTable,
       "sonetFarEndPathIntervalEntry": sonetFarEndPathIntervalEntry,
       "sonetFarEndPathIntervalNumber": sonetFarEndPathIntervalNumber,
       "sonetFarEndPathIntervalESs": sonetFarEndPathIntervalESs,
       "sonetFarEndPathIntervalSESs": sonetFarEndPathIntervalSESs,
       "sonetFarEndPathIntervalCVs": sonetFarEndPathIntervalCVs,
       "sonetFarEndPathIntervalUASs": sonetFarEndPathIntervalUASs,
       "sonetFarEndPathIntervalValidData": sonetFarEndPathIntervalValidData,
       "sonetObjectsVT": sonetObjectsVT,
       "sonetVT": sonetVT,
       "sonetVTCurrentTable": sonetVTCurrentTable,
       "sonetVTCurrentEntry": sonetVTCurrentEntry,
       "sonetVTCurrentWidth": sonetVTCurrentWidth,
       "sonetVTCurrentStatus": sonetVTCurrentStatus,
       "sonetVTCurrentESs": sonetVTCurrentESs,
       "sonetVTCurrentSESs": sonetVTCurrentSESs,
       "sonetVTCurrentCVs": sonetVTCurrentCVs,
       "sonetVTCurrentUASs": sonetVTCurrentUASs,
       "sonetVTIntervalTable": sonetVTIntervalTable,
       "sonetVTIntervalEntry": sonetVTIntervalEntry,
       "sonetVTIntervalNumber": sonetVTIntervalNumber,
       "sonetVTIntervalESs": sonetVTIntervalESs,
       "sonetVTIntervalSESs": sonetVTIntervalSESs,
       "sonetVTIntervalCVs": sonetVTIntervalCVs,
       "sonetVTIntervalUASs": sonetVTIntervalUASs,
       "sonetVTIntervalValidData": sonetVTIntervalValidData,
       "sonetFarEndVT": sonetFarEndVT,
       "sonetFarEndVTCurrentTable": sonetFarEndVTCurrentTable,
       "sonetFarEndVTCurrentEntry": sonetFarEndVTCurrentEntry,
       "sonetFarEndVTCurrentESs": sonetFarEndVTCurrentESs,
       "sonetFarEndVTCurrentSESs": sonetFarEndVTCurrentSESs,
       "sonetFarEndVTCurrentCVs": sonetFarEndVTCurrentCVs,
       "sonetFarEndVTCurrentUASs": sonetFarEndVTCurrentUASs,
       "sonetFarEndVTIntervalTable": sonetFarEndVTIntervalTable,
       "sonetFarEndVTIntervalEntry": sonetFarEndVTIntervalEntry,
       "sonetFarEndVTIntervalNumber": sonetFarEndVTIntervalNumber,
       "sonetFarEndVTIntervalESs": sonetFarEndVTIntervalESs,
       "sonetFarEndVTIntervalSESs": sonetFarEndVTIntervalSESs,
       "sonetFarEndVTIntervalCVs": sonetFarEndVTIntervalCVs,
       "sonetFarEndVTIntervalUASs": sonetFarEndVTIntervalUASs,
       "sonetFarEndVTIntervalValidData": sonetFarEndVTIntervalValidData,
       "sonetConformance": sonetConformance,
       "sonetGroups": sonetGroups,
       "sonetMediumStuff": sonetMediumStuff,
       "sonetSectionStuff": sonetSectionStuff,
       "sonetLineStuff": sonetLineStuff,
       "sonetFarEndLineStuff": sonetFarEndLineStuff,
       "sonetPathStuff": sonetPathStuff,
       "sonetFarEndPathStuff": sonetFarEndPathStuff,
       "sonetVTStuff": sonetVTStuff,
       "sonetFarEndVTStuff": sonetFarEndVTStuff,
       "sonetMediumStuff2": sonetMediumStuff2,
       "sonetSectionStuff2": sonetSectionStuff2,
       "sonetLineStuff2": sonetLineStuff2,
       "sonetPathStuff2": sonetPathStuff2,
       "sonetVTStuff2": sonetVTStuff2,
       "sonetFarEndLineStuff2": sonetFarEndLineStuff2,
       "sonetFarEndPathStuff2": sonetFarEndPathStuff2,
       "sonetFarEndVTStuff2": sonetFarEndVTStuff2,
       "sonetCompliances": sonetCompliances,
       "sonetCompliance": sonetCompliance,
       "sonetCompliance2": sonetCompliance2}
)
