# SNMP MIB module (CISCO-SDSL-LINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SDSL-LINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:21 2026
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

(AdslLineProfileName,
 adslLineAlarmConfProfileName,
 adslLineConfProfileName) = mibBuilder.importSymbols(
    "ADSL-LINE-MIB",
    "AdslLineProfileName",
    "adslLineAlarmConfProfileName",
    "adslLineConfProfileName")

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
 TruthValue,
 VariablePointer) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue",
    "VariablePointer")


# MODULE-IDENTITY

ciscoSdslLineMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 155)
)
if mibBuilder.loadTexts:
    ciscoSdslLineMIB.setRevisions(
        ("2001-08-20 10:00",
         "2001-04-09 10:13",
         "2001-01-30 16:00")
    )
if mibBuilder.loadTexts:
    ciscoSdslLineMIB.setLastUpdated("200108201000Z")
if mibBuilder.loadTexts:
    ciscoSdslLineMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSdslLineMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dslam@cisco.com")
if mibBuilder.loadTexts:
    ciscoSdslLineMIB.setDescription("This MIB module describes all variations of the symmetric DSL line interfaces. The structure of this module resembles and maintains consistency with the ADSL-LINE-MIB, ADSL-DMT-LINE-MIB, CISCO-ADSL-DMT-LINE-MIB, and CISCO-ADSL-CAP-LINE-MIB. Observe that the tables in this module do not necessarily extend the tables defined by the these mibs. Currently, only those tables that contain configuration information extend the profile tables defined by the above modules. This allows the management client to define DSL configuration profiles that apply across all DSL modems, independent of the technology being utilized by the modem. *** DEFINITIONS *** ATTENUATION Attenuation is a decrease in the strength of a signal over the length of a cable. CODING VIOLATION A coding violation occurs when the incoming signal exhibits a CRC anomaly. DOWNSTREAM The flow of data in the direction from the ATU-C to ATU-R. ERRORED SECOND A second with one or more coding violations or one or more incoming defects (e.g., LOS or LOSQ). LINE RATE The total data rate supported by a line. Observe that the payload rate is equal the line rate for the earliest implementations of SDSL. However, the payload rate maybe less than the line rate for future implementations. LOSS OF SYNC DEFECT A Loss of Sync Defect is defined as 3 consecutive received frames which contain one or more errors in the framing bits. A Loss of Sync Defect shall be cleared when at least 2 consecutive received frames contain no errors in the framing bits. LOSS OF SYNC FAILURE A LOSW Failure is defined as at least 2 consecutive seconds of LOSW Defect. The LOSW Failure should be cleared when the LOSW defect is absent for 20 seconds or less. (i.e. clear within 20 seconds ). MARGIN (also referred to as 'SNR margin') The difference between the SNR of the received signal and the SNR required to provide a BER of 10E-7. SEVERELY ERRORED SECOND A one second interval during which or more LOSW or CV defects are declared. UNAVAILABLE SECOND A Unavailable Second is defined as a one second interval during which LOSW Failure ( at least 2 seconds of LOSW Defect ). UPSTREAM The flow of data in the direction from the ATU-R to ATU-C. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** ADSL - Asymmetric Digital Subscriber Line. ATM - Asynchronous Transfer Mode. BER - Bit Error Ratio. CV - Coding Violation. DSL - Digital Subscriber Line. ES - Errored Second. LOS - Loss Of Sync. LOSQ - Loss Of Signal Quality. LOSW - Loss of Sync Word Failure PSD - Power Spectral Density. SES - Severely Errored Second. SNR - Signal-to-Noise Ratio. STM - Synchronous Transfer Mode. STU-C - SDSL Transceiver Unit, Central Office end. STU-R - ADSL Transceiver Unit, Remote terminal end. UAS - UnAvailable Second.")


# Types definitions


# TEXTUAL-CONVENTIONS



class SdslPerfTimeElapsed(TextualConvention, Gauge32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The number of seconds that have elapsed since the beginning of the current measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value."


class SdslPerfCurrDayCount(TextualConvention, Gauge32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A counter associated with interval performance measurements in a current 1-day (24 hour) measurement interval. The value of this counter starts at zero at the beginning of an interval and increases when associated events occur, until the end of the 1-day interval. At that time, the agent stores the value of the counter in the previous 1-day history interval, if available, and resets the value of the counter to zero. In the case where the agent has no valid data available for this interval, the corresponding object instance is not available. In this case, the agent will respond with the appropriate error indicating that the instance does not exist; that is, 'noSuchName' in response to a SNMPv1 get request, and 'noSuchInstance' in response to a SNMPv2 get request."


class SdslPerfPrevDayCount(TextualConvention, Gauge32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A counter associated with interval performance measurements during the most previous 1-day (24 hour) measurement interval. The value of this counter is equal to the current day counter at the end of its most recent interval. In the case where the agent has no valid data available for this interval, the corresponding object instance is not available. In this case, the agent will respond with the appropriate error indicating that the instance does not exist; that is, 'noSuchName' in response to a SNMPv1 get request, and 'noSuchInstance' in response to a SNMPv2 get request."


class SdslStuxDefect(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("lossOfSignal", 0),
          ("lossOfSignalQuality", 1),
          ("noPeerStuPresent", 2),
          ("lossOfSyncFailure", 3))
    )
    if mibBuilder.loadTexts:
        description = "This object specifies any possible defects currently being exhibited by the STU-x. The value of this object is a bitmap of possible defects. The following list summarizes the meaning of each bit in the bitmap 0 lossOfSignal The STU-x is not receiving signal. 1 lossOfSignalQuality The upstream SNR margin has fallen below the SNR margin required to maintain a minimum BER of 10^-7. 2 noPeerStuPresent The STU-x can not initialize due to the absence of a peer STU-x. 3 lossOfSyncFailure The STU-x has suffered from at least 2 consecutive seconds of LOSW defect."


# MIB Managed Objects in the order of their OIDs

_CiscoSdslLineMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSdslLineMIBObjects = _CiscoSdslLineMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1)
)
_CSdslLineTable_Object = MibTable
cSdslLineTable = _CSdslLineTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 1)
)
if mibBuilder.loadTexts:
    cSdslLineTable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineTable.setDescription("This table contains the enterprise-specific common attributes describing both ends of SDSL lines supported by the system.")
_CSdslLineEntry_Object = MibTableRow
cSdslLineEntry = _CSdslLineEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 1, 1)
)
cSdslLineEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cSdslLineEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineEntry.setDescription("A set of enterprise-specific common attributes describing both ends of an SDSL line supported by the system. There exists an entry for each ifEntry with an ifType of sdsl(96).")


class _CSdslLineCoding_Type(Integer32):
    """Custom type cSdslLineCoding based on Integer32"""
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
          ("base2b1q", 2),
          ("tcPam", 3),
          ("optis", 4),
          ("cap", 5))
    )


_CSdslLineCoding_Type.__name__ = "Integer32"
_CSdslLineCoding_Object = MibTableColumn
cSdslLineCoding = _CSdslLineCoding_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 1, 1, 1),
    _CSdslLineCoding_Type()
)
cSdslLineCoding.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslLineCoding.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineCoding.setReference("ITU Draft G.Shdsl, Single-Pair High Speed Digital Subscriber Line(SHDSL) Transceivers, T1E1.4, Draft for HDSL2 Standard, Default Letter Ballot, ITU-T G991.1, High-Bit-Rate Digital Subscriber Transceivers(HDSL)")
if mibBuilder.loadTexts:
    cSdslLineCoding.setDescription("Specifies encoding of signal used by this line. Other types may be added in the future.")


class _CSdslLineFraming_Type(Integer32):
    """Custom type cSdslLineFraming based on Integer32"""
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
        *(("none", 1),
          ("other", 2),
          ("hdsl", 3),
          ("gShdsl", 4),
          ("hdsl2", 5),
          ("ds1", 6))
    )


_CSdslLineFraming_Type.__name__ = "Integer32"
_CSdslLineFraming_Object = MibTableColumn
cSdslLineFraming = _CSdslLineFraming_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 1, 1, 2),
    _CSdslLineFraming_Type()
)
cSdslLineFraming.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslLineFraming.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineFraming.setReference("ITU Draft G.Shdsl, Single-Pair High Speed Digital Subscriber Line(SHDSL) Transceivers, T1E1.4, Draft for HDSL2 Standard, Default Letter Ballot, ITU-T G991.1, High-Bit-Rate Digital Subscriber Transceivers(HDSL)")
if mibBuilder.loadTexts:
    cSdslLineFraming.setDescription("This object specifies the current Transmission Convergence framing structure being used by the interface.")
_CSdslLineSpecific_Type = VariablePointer
_CSdslLineSpecific_Object = MibTableColumn
cSdslLineSpecific = _CSdslLineSpecific_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 1, 1, 3),
    _CSdslLineSpecific_Type()
)
cSdslLineSpecific.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslLineSpecific.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineSpecific.setDescription("This object specifies an object identifier of an instance of an object in the MIB. The implementation determines the application of this object. For example, an implementation may use this object to provide a reference to the port-class physical entity (see the ENTITY-MIB for further details) corresponding to the SDSL line.")
_CSdslLineConfProfile_Type = AdslLineProfileName
_CSdslLineConfProfile_Object = MibTableColumn
cSdslLineConfProfile = _CSdslLineConfProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 1, 1, 4),
    _CSdslLineConfProfile_Type()
)
cSdslLineConfProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSdslLineConfProfile.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineConfProfile.setDescription("This object specifies the row in the adslLineConfProfileTable (see the ADSL-LINE-MIB for further details), which applies for this SDSL line interface. In the case the implementation utilizes 'dynamic mode' (see the ADSL-LINE-MIB for further details), then the value of this object defaults to the name of a configuration profile designated by the implementation as the default configuration profile. In the case the implementation utilizes 'static mode', then the the value of this object is read-only.")
_CSdslLineAlarmConfProfile_Type = AdslLineProfileName
_CSdslLineAlarmConfProfile_Object = MibTableColumn
cSdslLineAlarmConfProfile = _CSdslLineAlarmConfProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 1, 1, 5),
    _CSdslLineAlarmConfProfile_Type()
)
cSdslLineAlarmConfProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSdslLineAlarmConfProfile.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineAlarmConfProfile.setDescription("This object specifies the row in the adslLineAlarmConfProfileTable (see the ADSL-LINE-MIB for further details), which applies for this SDSL line interface. In the case the implementation utilizes 'dynamic mode' (see the ADSL-LINE-MIB for further details), then the value of this object defaults to the name of an alarm configuration profile designated by the implementation as the default alarm configuration profile. In the case the implementation utilizes 'static mode', then the the value of this object is read-only.")
_CSdslStucPhysTable_Object = MibTable
cSdslStucPhysTable = _CSdslStucPhysTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2)
)
if mibBuilder.loadTexts:
    cSdslStucPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPhysTable.setDescription("This table contains enterprise-specific physical layer parameters for STU-C class devices supported by the system.")
_CSdslStucPhysEntry_Object = MibTableRow
cSdslStucPhysEntry = _CSdslStucPhysEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1)
)
cSdslStucPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cSdslStucPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPhysEntry.setDescription("A set of enterprise-specific physical-layer parameters for an STU-C class device supported by the system. There exists an entry for each ifEntry with an ifType of sdsl(96).")


class _CSdslStucInvSerialNumber_Type(SnmpAdminString):
    """Custom type cSdslStucInvSerialNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CSdslStucInvSerialNumber_Type.__name__ = "SnmpAdminString"
_CSdslStucInvSerialNumber_Object = MibTableColumn
cSdslStucInvSerialNumber = _CSdslStucInvSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 1),
    _CSdslStucInvSerialNumber_Type()
)
cSdslStucInvSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucInvSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucInvSerialNumber.setDescription("This object specifies the vendor specific string that identifies the vendor STU-C.")


class _CSdslStucInvVendorId_Type(SnmpAdminString):
    """Custom type cSdslStucInvVendorId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CSdslStucInvVendorId_Type.__name__ = "SnmpAdminString"
_CSdslStucInvVendorId_Object = MibTableColumn
cSdslStucInvVendorId = _CSdslStucInvVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 2),
    _CSdslStucInvVendorId_Type()
)
cSdslStucInvVendorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucInvVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucInvVendorId.setReference("ANSI T1.220-1991 Coded Representation of the North American Telecommunication Industry Manufacturers, Suppliers, and Related Service Companies")
if mibBuilder.loadTexts:
    cSdslStucInvVendorId.setDescription("This object specifies the vendor identifier assigned according to T1.220")


class _CSdslStucInvVersionNumber_Type(SnmpAdminString):
    """Custom type cSdslStucInvVersionNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CSdslStucInvVersionNumber_Type.__name__ = "SnmpAdminString"
_CSdslStucInvVersionNumber_Object = MibTableColumn
cSdslStucInvVersionNumber = _CSdslStucInvVersionNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 3),
    _CSdslStucInvVersionNumber_Type()
)
cSdslStucInvVersionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucInvVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucInvVersionNumber.setDescription("This object specifies the vendor specific version number of the STU-C.")


class _CSdslStucState_Type(Integer32):
    """Custom type cSdslStucState based on Integer32"""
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
          ("testing", 5),
          ("downloading", 6),
          ("downloadFailed", 7))
    )


_CSdslStucState_Type.__name__ = "Integer32"
_CSdslStucState_Object = MibTableColumn
cSdslStucState = _CSdslStucState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 4),
    _CSdslStucState_Type()
)
cSdslStucState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucState.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucState.setDescription("This object specifies the state of the STU-C transceiver.")
_CSdslStucDefect_Type = SdslStuxDefect
_CSdslStucDefect_Object = MibTableColumn
cSdslStucDefect = _CSdslStucDefect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 5),
    _CSdslStucDefect_Type()
)
cSdslStucDefect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucDefect.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucDefect.setDescription("This object specifies any possible defects currently being exhibited by the STU-C. This object has the intention of supplementing ifOperStatus.")


class _CSdslStucCurrRate_Type(Integer32):
    """Custom type cSdslStucCurrRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2320000),
    )


_CSdslStucCurrRate_Type.__name__ = "Integer32"
_CSdslStucCurrRate_Object = MibTableColumn
cSdslStucCurrRate = _CSdslStucCurrRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 6),
    _CSdslStucCurrRate_Type()
)
cSdslStucCurrRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucCurrRate.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucCurrRate.setUnits("bps")
if mibBuilder.loadTexts:
    cSdslStucCurrRate.setDescription("This object specifies the rate the STU-C transceiver was able to obtain following training.")
_CSdslStucCurrSnrMgn_Type = Gauge32
_CSdslStucCurrSnrMgn_Object = MibTableColumn
cSdslStucCurrSnrMgn = _CSdslStucCurrSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 7),
    _CSdslStucCurrSnrMgn_Type()
)
cSdslStucCurrSnrMgn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucCurrSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucCurrSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslStucCurrSnrMgn.setDescription("This object specifies the SNR margin as seen by this STU-C with respect to its received signal.")


class _CSdslStucCurrGain_Type(Integer32):
    """Custom type cSdslStucCurrGain based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-200, 200),
    )


_CSdslStucCurrGain_Type.__name__ = "Integer32"
_CSdslStucCurrGain_Object = MibTableColumn
cSdslStucCurrGain = _CSdslStucCurrGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 8),
    _CSdslStucCurrGain_Type()
)
cSdslStucCurrGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucCurrGain.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSdslStucCurrGain.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslStucCurrGain.setDescription("This object specifies gain applied to this STU-C's receiver. This object is deprecated by cSdslStucCurrGainRev which has no specified range.")
_CSdslStucCurrOutputPwr_Type = Gauge32
_CSdslStucCurrOutputPwr_Object = MibTableColumn
cSdslStucCurrOutputPwr = _CSdslStucCurrOutputPwr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 9),
    _CSdslStucCurrOutputPwr_Type()
)
cSdslStucCurrOutputPwr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucCurrOutputPwr.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucCurrOutputPwr.setUnits("tenth dBm")
if mibBuilder.loadTexts:
    cSdslStucCurrOutputPwr.setDescription("This object specifies the measured total output power transmitted by this STU-C. This is the measurement that was reported during the last activation sequence.")
_CSdslStucCurrAtn_Type = Gauge32
_CSdslStucCurrAtn_Object = MibTableColumn
cSdslStucCurrAtn = _CSdslStucCurrAtn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 10),
    _CSdslStucCurrAtn_Type()
)
cSdslStucCurrAtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucCurrAtn.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucCurrAtn.setUnits("tenth dBm")
if mibBuilder.loadTexts:
    cSdslStucCurrAtn.setDescription("Measured difference in the total power transmitted by the peer STU-R and the total power received by this STU-C.")
_CSdslStucCurrGainRev_Type = Integer32
_CSdslStucCurrGainRev_Object = MibTableColumn
cSdslStucCurrGainRev = _CSdslStucCurrGainRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 2, 1, 11),
    _CSdslStucCurrGainRev_Type()
)
cSdslStucCurrGainRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucCurrGainRev.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucCurrGainRev.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslStucCurrGainRev.setDescription("This object specifies gain applied to this STU-C's receiver. This object deprecates cSdslStucCurrGainRev and has no specified range.")
_CSdslSturPhysTable_Object = MibTable
cSdslSturPhysTable = _CSdslSturPhysTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3)
)
if mibBuilder.loadTexts:
    cSdslSturPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPhysTable.setDescription("This table contains enterprise-specific physical layer parameters for STU-R class devices supported by the system. -- Note to implementor: -- If the implementation does not support remote management -- of STU-R class devices, then the agent must respond with -- the appropriate error indicating that the instance does not -- exist; that is, 'noSuchName' in response to a SNMPv1 get -- request, 'noSuchInstance' in response to a SNMPv2 get -- request or a null string for string types.")
_CSdslSturPhysEntry_Object = MibTableRow
cSdslSturPhysEntry = _CSdslSturPhysEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1)
)
cSdslSturPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cSdslSturPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPhysEntry.setDescription("A set of enterprise-specific physical-layer parameters for an STU-R class device supported by the system. There exists an entry for each ifEntry with an ifType of sdsl(96).")


class _CSdslSturInvSerialNumber_Type(SnmpAdminString):
    """Custom type cSdslSturInvSerialNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CSdslSturInvSerialNumber_Type.__name__ = "SnmpAdminString"
_CSdslSturInvSerialNumber_Object = MibTableColumn
cSdslSturInvSerialNumber = _CSdslSturInvSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 1),
    _CSdslSturInvSerialNumber_Type()
)
cSdslSturInvSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturInvSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturInvSerialNumber.setDescription("This object specifies the vendor specific string that identifies the vendor STU-R.")


class _CSdslSturInvVendorId_Type(SnmpAdminString):
    """Custom type cSdslSturInvVendorId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CSdslSturInvVendorId_Type.__name__ = "SnmpAdminString"
_CSdslSturInvVendorId_Object = MibTableColumn
cSdslSturInvVendorId = _CSdslSturInvVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 2),
    _CSdslSturInvVendorId_Type()
)
cSdslSturInvVendorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturInvVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturInvVendorId.setReference("ANSI T1.220-1991 Coded Representation of the North American Telecommunication Industry Manufacturers, Suppliers, and Related Service Companies")
if mibBuilder.loadTexts:
    cSdslSturInvVendorId.setDescription("This object specifies the vendor identifier assigned according to T1.220")


class _CSdslSturInvVersionNumber_Type(SnmpAdminString):
    """Custom type cSdslSturInvVersionNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CSdslSturInvVersionNumber_Type.__name__ = "SnmpAdminString"
_CSdslSturInvVersionNumber_Object = MibTableColumn
cSdslSturInvVersionNumber = _CSdslSturInvVersionNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 3),
    _CSdslSturInvVersionNumber_Type()
)
cSdslSturInvVersionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturInvVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturInvVersionNumber.setDescription("This object specifies the vendor specific version number of the STU-R.")


class _CSdslSturState_Type(Integer32):
    """Custom type cSdslSturState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("training", 2),
          ("steadyState", 3))
    )


_CSdslSturState_Type.__name__ = "Integer32"
_CSdslSturState_Object = MibTableColumn
cSdslSturState = _CSdslSturState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 4),
    _CSdslSturState_Type()
)
cSdslSturState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturState.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturState.setDescription("This object specifies the state of the STU-R transceiver.")
_CSdslSturDefect_Type = SdslStuxDefect
_CSdslSturDefect_Object = MibTableColumn
cSdslSturDefect = _CSdslSturDefect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 5),
    _CSdslSturDefect_Type()
)
cSdslSturDefect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturDefect.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturDefect.setDescription("This object specifies any possible defects currently being exhibited by the STU-R. This object has the intention of supplementing ifOperStatus.")


class _CSdslSturCurrRate_Type(Integer32):
    """Custom type cSdslSturCurrRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2320000),
    )


_CSdslSturCurrRate_Type.__name__ = "Integer32"
_CSdslSturCurrRate_Object = MibTableColumn
cSdslSturCurrRate = _CSdslSturCurrRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 6),
    _CSdslSturCurrRate_Type()
)
cSdslSturCurrRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturCurrRate.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturCurrRate.setUnits("bps")
if mibBuilder.loadTexts:
    cSdslSturCurrRate.setDescription("This object specifies the rate the STU-R transceiver was able to obtain following training.")
_CSdslSturCurrSnrMgn_Type = Gauge32
_CSdslSturCurrSnrMgn_Object = MibTableColumn
cSdslSturCurrSnrMgn = _CSdslSturCurrSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 7),
    _CSdslSturCurrSnrMgn_Type()
)
cSdslSturCurrSnrMgn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturCurrSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturCurrSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslSturCurrSnrMgn.setDescription("This object specifies the SNR margin as seen by this STU-R with respect to its received signal.")


class _CSdslSturCurrGain_Type(Integer32):
    """Custom type cSdslSturCurrGain based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-200, 200),
    )


_CSdslSturCurrGain_Type.__name__ = "Integer32"
_CSdslSturCurrGain_Object = MibTableColumn
cSdslSturCurrGain = _CSdslSturCurrGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 8),
    _CSdslSturCurrGain_Type()
)
cSdslSturCurrGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturCurrGain.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSdslSturCurrGain.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslSturCurrGain.setDescription("This object specifies gain applied to this STU-R's receiver. This object is deprecated by cSdslSturCurrGainRev which has no specified range.")
_CSdslSturCurrOutputPwr_Type = Gauge32
_CSdslSturCurrOutputPwr_Object = MibTableColumn
cSdslSturCurrOutputPwr = _CSdslSturCurrOutputPwr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 9),
    _CSdslSturCurrOutputPwr_Type()
)
cSdslSturCurrOutputPwr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturCurrOutputPwr.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturCurrOutputPwr.setDescription("This object specifies the measured total output power transmitted by this STU-R. This is the measurement that was reported during the last activation sequence.")
_CSdslSturCurrAtn_Type = Gauge32
_CSdslSturCurrAtn_Object = MibTableColumn
cSdslSturCurrAtn = _CSdslSturCurrAtn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 10),
    _CSdslSturCurrAtn_Type()
)
cSdslSturCurrAtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturCurrAtn.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturCurrAtn.setUnits("tenth dBm")
if mibBuilder.loadTexts:
    cSdslSturCurrAtn.setDescription("Measured difference in the total power transmitted by the peer STU-C and the total power received by this STU-R")
_CSdslSturCurrGainRev_Type = Integer32
_CSdslSturCurrGainRev_Object = MibTableColumn
cSdslSturCurrGainRev = _CSdslSturCurrGainRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 3, 1, 11),
    _CSdslSturCurrGainRev_Type()
)
cSdslSturCurrGainRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturCurrGainRev.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturCurrGainRev.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslSturCurrGainRev.setDescription("This object specifies gain applied to this STU-R's receiver. This object deprecates by cSdslSturCurrGain and has no specified range.")
_CSdslStucPerfDataTable_Object = MibTable
cSdslStucPerfDataTable = _CSdslStucPerfDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6)
)
if mibBuilder.loadTexts:
    cSdslStucPerfDataTable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfDataTable.setDescription("This table contains physical-layer statistics for STU-C class devices supported by the system.")
_CSdslStucPerfDataEntry_Object = MibTableRow
cSdslStucPerfDataEntry = _CSdslStucPerfDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1)
)
cSdslStucPerfDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cSdslStucPerfDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfDataEntry.setReference("ITU Draft G.Shdsl, Single-Pair High Speed Digital Subscriber Line(SHDSL) Transceivers, T1E1.4, Draft for HDSL2 Standard, Default Letter Ballot, ITU-T G991.1, High-Bit-Rate Digital Subscriber Transceivers(HDSL), Tesink, K., Textual Conventions for MIB Modules Using Performance History Based on 15 Minute Intervals, RFC 2493, January 1999.")
if mibBuilder.loadTexts:
    cSdslStucPerfDataEntry.setDescription("A set of physical-layer statistics for an STU-C class device supported by the system. There exists an entry for each ifEntry with an ifType of sdsl(96).")
_CSdslStucPerfLOSs_Type = Counter32
_CSdslStucPerfLOSs_Object = MibTableColumn
cSdslStucPerfLOSs = _CSdslStucPerfLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 1),
    _CSdslStucPerfLOSs_Type()
)
cSdslStucPerfLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfLOSs.setDescription("This object specifies the number of LOS failures experienced by the STU-C since agent reset.")
_CSdslStucPerfLOSQs_Type = Counter32
_CSdslStucPerfLOSQs_Object = MibTableColumn
cSdslStucPerfLOSQs = _CSdslStucPerfLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 2),
    _CSdslStucPerfLOSQs_Type()
)
cSdslStucPerfLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfLOSQs.setDescription("This object specifies the number of LOSQ failures experienced by the STU-C since agent reset.")
_CSdslStucPerfCVs_Type = Counter32
_CSdslStucPerfCVs_Object = MibTableColumn
cSdslStucPerfCVs = _CSdslStucPerfCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 3),
    _CSdslStucPerfCVs_Type()
)
cSdslStucPerfCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCVs.setDescription("This object specifies the number of coding violations experienced by the STU-C since agent reset.")
_CSdslStucPerfESs_Type = Counter32
_CSdslStucPerfESs_Object = MibTableColumn
cSdslStucPerfESs = _CSdslStucPerfESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 4),
    _CSdslStucPerfESs_Type()
)
cSdslStucPerfESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfESs.setDescription("This object specifies the number of errored seconds experienced by the STU-C since agent reset.")
_CSdslStucPerfSESs_Type = Counter32
_CSdslStucPerfSESs_Object = MibTableColumn
cSdslStucPerfSESs = _CSdslStucPerfSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 5),
    _CSdslStucPerfSESs_Type()
)
cSdslStucPerfSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfSESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfSESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfSESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-C since agent reset.")
_CSdslStucPerfUASs_Type = Counter32
_CSdslStucPerfUASs_Object = MibTableColumn
cSdslStucPerfUASs = _CSdslStucPerfUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 6),
    _CSdslStucPerfUASs_Type()
)
cSdslStucPerfUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-C since agent reset.")
_CSdslStucPerfInits_Type = Counter32
_CSdslStucPerfInits_Object = MibTableColumn
cSdslStucPerfInits = _CSdslStucPerfInits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 7),
    _CSdslStucPerfInits_Type()
)
cSdslStucPerfInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfInits.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfInits.setDescription("This object specifies the number of line initializations attempted by the STU-C since agent reset. This value includes both successful and failed attempts.")
_CSdslStucUnavailRsrcs_Type = Counter32
_CSdslStucUnavailRsrcs_Object = MibTableColumn
cSdslStucUnavailRsrcs = _CSdslStucUnavailRsrcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 8),
    _CSdslStucUnavailRsrcs_Type()
)
cSdslStucUnavailRsrcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucUnavailRsrcs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucUnavailRsrcs.setDescription("This object specifies the number of packets discarded on the STU-C due to unavailable resources, such as lack of buffer space.")


class _CSdslStucPerfValidIntervals_Type(Integer32):
    """Custom type cSdslStucPerfValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CSdslStucPerfValidIntervals_Type.__name__ = "Integer32"
_CSdslStucPerfValidIntervals_Object = MibTableColumn
cSdslStucPerfValidIntervals = _CSdslStucPerfValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 9),
    _CSdslStucPerfValidIntervals_Type()
)
cSdslStucPerfValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfValidIntervals.setDescription("The number of previous near end intervals for which valid data was collected. The value will be 96 unless the interface was brought online within the last 24 hours, in which case the value will be the number of complete 15 minute near end intervals since the interface has been online.")


class _CSdslStucPerfInvalidIntervals_Type(Integer32):
    """Custom type cSdslStucPerfInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CSdslStucPerfInvalidIntervals_Type.__name__ = "Integer32"
_CSdslStucPerfInvalidIntervals_Object = MibTableColumn
cSdslStucPerfInvalidIntervals = _CSdslStucPerfInvalidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 10),
    _CSdslStucPerfInvalidIntervals_Type()
)
cSdslStucPerfInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfInvalidIntervals.setDescription("The number of near-end performance data 15-minute intervals in the range from 0 to cSdslStucPerfValidIntervals for which no data is available. This object will typically be zero except in cases where the data for some intervals are not available (e.g., in proxy situations).")


class _CSdslStucPerfCurr15MinTimeElapse_Type(SdslPerfTimeElapsed):
    """Custom type cSdslStucPerfCurr15MinTimeElapse based on SdslPerfTimeElapsed"""
    subtypeSpec = SdslPerfTimeElapsed.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_CSdslStucPerfCurr15MinTimeElapse_Type.__name__ = "SdslPerfTimeElapsed"
_CSdslStucPerfCurr15MinTimeElapse_Object = MibTableColumn
cSdslStucPerfCurr15MinTimeElapse = _CSdslStucPerfCurr15MinTimeElapse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 11),
    _CSdslStucPerfCurr15MinTimeElapse_Type()
)
cSdslStucPerfCurr15MinTimeElapse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinTimeElapse.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinTimeElapse.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinTimeElapse.setDescription("The number of seconds that have elapsed since the beginning of the current measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")
_CSdslStucPerfCurr15MinLOSs_Type = PerfCurrentCount
_CSdslStucPerfCurr15MinLOSs_Object = MibTableColumn
cSdslStucPerfCurr15MinLOSs = _CSdslStucPerfCurr15MinLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 12),
    _CSdslStucPerfCurr15MinLOSs_Type()
)
cSdslStucPerfCurr15MinLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinLOSs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinLOSs.setDescription("This object specifies the number of seconds in the current 15-minute interval when the STU-C experienced LOS.")
_CSdslStucPerfCurr15MinLOSQs_Type = PerfCurrentCount
_CSdslStucPerfCurr15MinLOSQs_Object = MibTableColumn
cSdslStucPerfCurr15MinLOSQs = _CSdslStucPerfCurr15MinLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 13),
    _CSdslStucPerfCurr15MinLOSQs_Type()
)
cSdslStucPerfCurr15MinLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinLOSQs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinLOSQs.setDescription("This object specifies the number of seconds in the current 15-minute interval when the STU-C experienced LOSQ.")
_CSdslStucPerfCurr15MinCVs_Type = PerfCurrentCount
_CSdslStucPerfCurr15MinCVs_Object = MibTableColumn
cSdslStucPerfCurr15MinCVs = _CSdslStucPerfCurr15MinCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 14),
    _CSdslStucPerfCurr15MinCVs_Type()
)
cSdslStucPerfCurr15MinCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinCVs.setDescription("This object specifies the number of coding violations experienced by the STU-C in the current 15-minute interval.")
_CSdslStucPerfCurr15MinESs_Type = PerfCurrentCount
_CSdslStucPerfCurr15MinESs_Object = MibTableColumn
cSdslStucPerfCurr15MinESs = _CSdslStucPerfCurr15MinESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 15),
    _CSdslStucPerfCurr15MinESs_Type()
)
cSdslStucPerfCurr15MinESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinESs.setDescription("This object specifies the number of errored seconds experienced by the STU-C in the current 15-minute interval.")
_CSdslStucPerfCurr15MinSESs_Type = PerfCurrentCount
_CSdslStucPerfCurr15MinSESs_Object = MibTableColumn
cSdslStucPerfCurr15MinSESs = _CSdslStucPerfCurr15MinSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 16),
    _CSdslStucPerfCurr15MinSESs_Type()
)
cSdslStucPerfCurr15MinSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinSESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinSESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinSESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-C in the current 15-minute interval.")
_CSdslStucPerfCurr15MinUASs_Type = PerfCurrentCount
_CSdslStucPerfCurr15MinUASs_Object = MibTableColumn
cSdslStucPerfCurr15MinUASs = _CSdslStucPerfCurr15MinUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 17),
    _CSdslStucPerfCurr15MinUASs_Type()
)
cSdslStucPerfCurr15MinUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-C in the current 15-minute interval.")
_CSdslStucPerfCurr15MinInits_Type = PerfCurrentCount
_CSdslStucPerfCurr15MinInits_Object = MibTableColumn
cSdslStucPerfCurr15MinInits = _CSdslStucPerfCurr15MinInits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 18),
    _CSdslStucPerfCurr15MinInits_Type()
)
cSdslStucPerfCurr15MinInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinInits.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinInits.setDescription("This object specifies the number of line initializations attempted by the STU-C in the current 15-minute interval.")
_CSdslStucPerfCurr15MinUnavlRsrcs_Type = PerfCurrentCount
_CSdslStucPerfCurr15MinUnavlRsrcs_Object = MibTableColumn
cSdslStucPerfCurr15MinUnavlRsrcs = _CSdslStucPerfCurr15MinUnavlRsrcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 19),
    _CSdslStucPerfCurr15MinUnavlRsrcs_Type()
)
cSdslStucPerfCurr15MinUnavlRsrcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinUnavlRsrcs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr15MinUnavlRsrcs.setDescription("This object specifies the number of packets discarded on the STU-C due to unavailable resources, such as lack of buffer space, in the current 15 minute interval.")


class _CSdslStucPerfCurr1DayTimeElapsed_Type(SdslPerfTimeElapsed):
    """Custom type cSdslStucPerfCurr1DayTimeElapsed based on SdslPerfTimeElapsed"""
    subtypeSpec = SdslPerfTimeElapsed.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86399),
    )


_CSdslStucPerfCurr1DayTimeElapsed_Type.__name__ = "SdslPerfTimeElapsed"
_CSdslStucPerfCurr1DayTimeElapsed_Object = MibTableColumn
cSdslStucPerfCurr1DayTimeElapsed = _CSdslStucPerfCurr1DayTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 20),
    _CSdslStucPerfCurr1DayTimeElapsed_Type()
)
cSdslStucPerfCurr1DayTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayTimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the current measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")
_CSdslStucPerfCurr1DayLOSs_Type = SdslPerfCurrDayCount
_CSdslStucPerfCurr1DayLOSs_Object = MibTableColumn
cSdslStucPerfCurr1DayLOSs = _CSdslStucPerfCurr1DayLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 21),
    _CSdslStucPerfCurr1DayLOSs_Type()
)
cSdslStucPerfCurr1DayLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayLOSs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayLOSs.setDescription("This object specifies the number of seconds experienced by the STU-C in the current 1-day interval when there was LOS.")
_CSdslStucPerfCurr1DayLOSQs_Type = SdslPerfCurrDayCount
_CSdslStucPerfCurr1DayLOSQs_Object = MibTableColumn
cSdslStucPerfCurr1DayLOSQs = _CSdslStucPerfCurr1DayLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 22),
    _CSdslStucPerfCurr1DayLOSQs_Type()
)
cSdslStucPerfCurr1DayLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayLOSQs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayLOSQs.setDescription("This object specifies the number of seconds experienced by the STU-C in the current 1-day interval when there was LOSQ.")
_CSdslStucPerfCurr1DayCVs_Type = SdslPerfCurrDayCount
_CSdslStucPerfCurr1DayCVs_Object = MibTableColumn
cSdslStucPerfCurr1DayCVs = _CSdslStucPerfCurr1DayCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 23),
    _CSdslStucPerfCurr1DayCVs_Type()
)
cSdslStucPerfCurr1DayCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayCVs.setDescription("This object specifies the number of coding violations experienced by the STU-C in the current 1-day interval.")
_CSdslStucPerfCurr1DayESs_Type = SdslPerfCurrDayCount
_CSdslStucPerfCurr1DayESs_Object = MibTableColumn
cSdslStucPerfCurr1DayESs = _CSdslStucPerfCurr1DayESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 24),
    _CSdslStucPerfCurr1DayESs_Type()
)
cSdslStucPerfCurr1DayESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayESs.setDescription("This object specifies the number of errored seconds experienced by the STU-C in the current 1-day interval.")
_CSdslStucPerfCurr1DaySESs_Type = SdslPerfCurrDayCount
_CSdslStucPerfCurr1DaySESs_Object = MibTableColumn
cSdslStucPerfCurr1DaySESs = _CSdslStucPerfCurr1DaySESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 25),
    _CSdslStucPerfCurr1DaySESs_Type()
)
cSdslStucPerfCurr1DaySESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DaySESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DaySESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DaySESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-C in the current 1-day interval.")
_CSdslStucPerfCurr1DayUASs_Type = SdslPerfCurrDayCount
_CSdslStucPerfCurr1DayUASs_Object = MibTableColumn
cSdslStucPerfCurr1DayUASs = _CSdslStucPerfCurr1DayUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 26),
    _CSdslStucPerfCurr1DayUASs_Type()
)
cSdslStucPerfCurr1DayUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-C in the current 1-day interval.")
_CSdslStucPerfCurr1DayInits_Type = SdslPerfCurrDayCount
_CSdslStucPerfCurr1DayInits_Object = MibTableColumn
cSdslStucPerfCurr1DayInits = _CSdslStucPerfCurr1DayInits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 27),
    _CSdslStucPerfCurr1DayInits_Type()
)
cSdslStucPerfCurr1DayInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayInits.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayInits.setDescription("This object specifies the number of line initializations attempted by the STU-C in the current 1-day interval.")
_CSdslStucPerfCurr1DayUnavlRsrcs_Type = SdslPerfCurrDayCount
_CSdslStucPerfCurr1DayUnavlRsrcs_Object = MibTableColumn
cSdslStucPerfCurr1DayUnavlRsrcs = _CSdslStucPerfCurr1DayUnavlRsrcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 28),
    _CSdslStucPerfCurr1DayUnavlRsrcs_Type()
)
cSdslStucPerfCurr1DayUnavlRsrcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayUnavlRsrcs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfCurr1DayUnavlRsrcs.setDescription("This object specifies the number of packets discarded on the STU-C due to unavailable resources, such as lack of buffer space, in the current 1-day interval.")


class _CSdslStucPerfPrev1DayMoniSecs_Type(Integer32):
    """Custom type cSdslStucPerfPrev1DayMoniSecs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86400),
    )


_CSdslStucPerfPrev1DayMoniSecs_Type.__name__ = "Integer32"
_CSdslStucPerfPrev1DayMoniSecs_Object = MibTableColumn
cSdslStucPerfPrev1DayMoniSecs = _CSdslStucPerfPrev1DayMoniSecs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 29),
    _CSdslStucPerfPrev1DayMoniSecs_Type()
)
cSdslStucPerfPrev1DayMoniSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayMoniSecs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayMoniSecs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayMoniSecs.setDescription("The amount of time in the previous 1-day interval over which the performance monitoring information is actually counted. This value will be the same as the interval duration except in a situation where performance monitoring data could not be collected for any reason.")
_CSdslStucPerfPrev1DayLOSs_Type = SdslPerfPrevDayCount
_CSdslStucPerfPrev1DayLOSs_Object = MibTableColumn
cSdslStucPerfPrev1DayLOSs = _CSdslStucPerfPrev1DayLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 30),
    _CSdslStucPerfPrev1DayLOSs_Type()
)
cSdslStucPerfPrev1DayLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayLOSs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayLOSs.setDescription("This object specifies the number of seconds in the current 1-day interval when the STU-C experienced LOS.")
_CSdslStucPerfPrev1DayLOSQs_Type = SdslPerfPrevDayCount
_CSdslStucPerfPrev1DayLOSQs_Object = MibTableColumn
cSdslStucPerfPrev1DayLOSQs = _CSdslStucPerfPrev1DayLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 31),
    _CSdslStucPerfPrev1DayLOSQs_Type()
)
cSdslStucPerfPrev1DayLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayLOSQs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayLOSQs.setDescription("This object specifies the number of seconds in the previous 1-day interval when the STU-C experienced LOSQ.")
_CSdslStucPerfPrev1DayCVs_Type = SdslPerfPrevDayCount
_CSdslStucPerfPrev1DayCVs_Object = MibTableColumn
cSdslStucPerfPrev1DayCVs = _CSdslStucPerfPrev1DayCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 32),
    _CSdslStucPerfPrev1DayCVs_Type()
)
cSdslStucPerfPrev1DayCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayCVs.setDescription("This object specifies the number of coding violations experienced by the STU-C in the previous 1-day interval.")
_CSdslStucPerfPrev1DayESs_Type = SdslPerfPrevDayCount
_CSdslStucPerfPrev1DayESs_Object = MibTableColumn
cSdslStucPerfPrev1DayESs = _CSdslStucPerfPrev1DayESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 33),
    _CSdslStucPerfPrev1DayESs_Type()
)
cSdslStucPerfPrev1DayESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayESs.setDescription("This object specifies the number of errored seconds experienced by the STU-C in the previous 1-day interval.")
_CSdslStucPerfPrev1DaySESs_Type = SdslPerfPrevDayCount
_CSdslStucPerfPrev1DaySESs_Object = MibTableColumn
cSdslStucPerfPrev1DaySESs = _CSdslStucPerfPrev1DaySESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 34),
    _CSdslStucPerfPrev1DaySESs_Type()
)
cSdslStucPerfPrev1DaySESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DaySESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DaySESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DaySESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-C in the previous 1-day interval.")
_CSdslStucPerfPrev1DayUASs_Type = SdslPerfPrevDayCount
_CSdslStucPerfPrev1DayUASs_Object = MibTableColumn
cSdslStucPerfPrev1DayUASs = _CSdslStucPerfPrev1DayUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 35),
    _CSdslStucPerfPrev1DayUASs_Type()
)
cSdslStucPerfPrev1DayUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-C in the previous 1-day interval.")
_CSdslStucPerfPrev1DayInits_Type = SdslPerfPrevDayCount
_CSdslStucPerfPrev1DayInits_Object = MibTableColumn
cSdslStucPerfPrev1DayInits = _CSdslStucPerfPrev1DayInits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 36),
    _CSdslStucPerfPrev1DayInits_Type()
)
cSdslStucPerfPrev1DayInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayInits.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayInits.setDescription("This object specifies the number of line initializations attempted by the STU-C in the previous 1-day interval.")
_CSdslStucPerfPrev1DayUnavlRsrcs_Type = SdslPerfPrevDayCount
_CSdslStucPerfPrev1DayUnavlRsrcs_Object = MibTableColumn
cSdslStucPerfPrev1DayUnavlRsrcs = _CSdslStucPerfPrev1DayUnavlRsrcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 6, 1, 37),
    _CSdslStucPerfPrev1DayUnavlRsrcs_Type()
)
cSdslStucPerfPrev1DayUnavlRsrcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayUnavlRsrcs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPerfPrev1DayUnavlRsrcs.setDescription("This object specifies the number of packets discarded on the STU-C due to unavailable resources, such as lack of buffer space, in the previous 1-day interval.")
_CSdslSturPerfDataTable_Object = MibTable
cSdslSturPerfDataTable = _CSdslSturPerfDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7)
)
if mibBuilder.loadTexts:
    cSdslSturPerfDataTable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfDataTable.setDescription("This table contains physical-layer statistics for STU-R class devices supported by the system. -- Note to implementor: -- If the implementation does not support remote management -- of STU-R class devices, then the agent must respond with -- the appropriate error indicating that the instance does not -- exist; that is, 'noSuchName' in response to a SNMPv1 get -- request, and 'noSuchInstance' in response to a SNMPv2 get -- request.")
_CSdslSturPerfDataEntry_Object = MibTableRow
cSdslSturPerfDataEntry = _CSdslSturPerfDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1)
)
cSdslSturPerfDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cSdslSturPerfDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfDataEntry.setReference("ITU Draft G.Shdsl, Single-Pair High Speed Digital Subscriber Line(SHDSL) Transceivers, T1E1.4, Draft for HDSL2 Standard, Default Letter Ballot, ITU-T G991.1, High-Bit-Rate Digital Subscriber Transceivers(HDSL)")
if mibBuilder.loadTexts:
    cSdslSturPerfDataEntry.setDescription("A set of physical-layer statistics for an STU-R class device supported by the system. There exists an entry for each ifEntry with an ifType of sdsl(96).")
_CSdslSturPerfLOSs_Type = Counter32
_CSdslSturPerfLOSs_Object = MibTableColumn
cSdslSturPerfLOSs = _CSdslSturPerfLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 1),
    _CSdslSturPerfLOSs_Type()
)
cSdslSturPerfLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfLOSs.setDescription("This object specifies the number of LOS failures experienced by the STU-R since agent reset.")
_CSdslSturPerfLOSQs_Type = Counter32
_CSdslSturPerfLOSQs_Object = MibTableColumn
cSdslSturPerfLOSQs = _CSdslSturPerfLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 2),
    _CSdslSturPerfLOSQs_Type()
)
cSdslSturPerfLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfLOSQs.setDescription("This object specifies the number of LOSQ failures experienced by the STU-R since agent reset.")
_CSdslSturPerfCVs_Type = Counter32
_CSdslSturPerfCVs_Object = MibTableColumn
cSdslSturPerfCVs = _CSdslSturPerfCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 3),
    _CSdslSturPerfCVs_Type()
)
cSdslSturPerfCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCVs.setDescription("This object specifies the number of coding violations experienced by the STU-R since agent reset.")
_CSdslSturPerfESs_Type = Counter32
_CSdslSturPerfESs_Object = MibTableColumn
cSdslSturPerfESs = _CSdslSturPerfESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 4),
    _CSdslSturPerfESs_Type()
)
cSdslSturPerfESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfESs.setDescription("This object specifies the number of errored seconds experienced by the STU-R since agent reset.")
_CSdslSturPerfSESs_Type = Counter32
_CSdslSturPerfSESs_Object = MibTableColumn
cSdslSturPerfSESs = _CSdslSturPerfSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 5),
    _CSdslSturPerfSESs_Type()
)
cSdslSturPerfSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfSESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfSESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfSESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-R since agent reset.")
_CSdslSturPerfUASs_Type = Counter32
_CSdslSturPerfUASs_Object = MibTableColumn
cSdslSturPerfUASs = _CSdslSturPerfUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 6),
    _CSdslSturPerfUASs_Type()
)
cSdslSturPerfUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-R since agent reset.")


class _CSdslSturPerfValidIntervals_Type(Integer32):
    """Custom type cSdslSturPerfValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CSdslSturPerfValidIntervals_Type.__name__ = "Integer32"
_CSdslSturPerfValidIntervals_Object = MibTableColumn
cSdslSturPerfValidIntervals = _CSdslSturPerfValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 7),
    _CSdslSturPerfValidIntervals_Type()
)
cSdslSturPerfValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfValidIntervals.setDescription("The number of previous far end intervals for which valid data was collected. The value will be 96 unless the interface was brought online within the last 24 hours, in which case the value will be the number of complete 15 minute far end intervals since the interface has been online.")


class _CSdslSturPerfInvalidIntervals_Type(Integer32):
    """Custom type cSdslSturPerfInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CSdslSturPerfInvalidIntervals_Type.__name__ = "Integer32"
_CSdslSturPerfInvalidIntervals_Object = MibTableColumn
cSdslSturPerfInvalidIntervals = _CSdslSturPerfInvalidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 8),
    _CSdslSturPerfInvalidIntervals_Type()
)
cSdslSturPerfInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfInvalidIntervals.setDescription("The number of far-end performance data 15-minute intervals in the range from 0 to cSdslSturPerfValidIntervals for which no data is available. This object will typically be zero except in cases where the data for some intervals are not available (e.g., in proxy situations).")


class _CSdslSturPerfCurr15MinTimeElapse_Type(SdslPerfTimeElapsed):
    """Custom type cSdslSturPerfCurr15MinTimeElapse based on SdslPerfTimeElapsed"""
    subtypeSpec = SdslPerfTimeElapsed.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_CSdslSturPerfCurr15MinTimeElapse_Type.__name__ = "SdslPerfTimeElapsed"
_CSdslSturPerfCurr15MinTimeElapse_Object = MibTableColumn
cSdslSturPerfCurr15MinTimeElapse = _CSdslSturPerfCurr15MinTimeElapse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 9),
    _CSdslSturPerfCurr15MinTimeElapse_Type()
)
cSdslSturPerfCurr15MinTimeElapse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinTimeElapse.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinTimeElapse.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinTimeElapse.setDescription("The number of seconds that have elapsed since the beginning of the current measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")
_CSdslSturPerfCurr15MinLOSs_Type = PerfCurrentCount
_CSdslSturPerfCurr15MinLOSs_Object = MibTableColumn
cSdslSturPerfCurr15MinLOSs = _CSdslSturPerfCurr15MinLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 10),
    _CSdslSturPerfCurr15MinLOSs_Type()
)
cSdslSturPerfCurr15MinLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinLOSs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinLOSs.setDescription("This object specifies the number of seconds in the current 15-minute interval when the STU-R experienced LOS.")
_CSdslSturPerfCurr15MinLOSQs_Type = PerfCurrentCount
_CSdslSturPerfCurr15MinLOSQs_Object = MibTableColumn
cSdslSturPerfCurr15MinLOSQs = _CSdslSturPerfCurr15MinLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 11),
    _CSdslSturPerfCurr15MinLOSQs_Type()
)
cSdslSturPerfCurr15MinLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinLOSQs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinLOSQs.setDescription("This object specifies the number of seconds in the current 15-minute interval when the STU-R experienced LOSQ.")
_CSdslSturPerfCurr15MinCVs_Type = PerfCurrentCount
_CSdslSturPerfCurr15MinCVs_Object = MibTableColumn
cSdslSturPerfCurr15MinCVs = _CSdslSturPerfCurr15MinCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 12),
    _CSdslSturPerfCurr15MinCVs_Type()
)
cSdslSturPerfCurr15MinCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinCVs.setDescription("This object specifies the number of coding violations experienced by the STU-R in the current 15-minute interval.")
_CSdslSturPerfCurr15MinESs_Type = PerfCurrentCount
_CSdslSturPerfCurr15MinESs_Object = MibTableColumn
cSdslSturPerfCurr15MinESs = _CSdslSturPerfCurr15MinESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 13),
    _CSdslSturPerfCurr15MinESs_Type()
)
cSdslSturPerfCurr15MinESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinESs.setDescription("This object specifies the number of errored seconds experienced by the STU-R in the current 15-minute interval.")
_CSdslSturPerfCurr15MinSESs_Type = PerfCurrentCount
_CSdslSturPerfCurr15MinSESs_Object = MibTableColumn
cSdslSturPerfCurr15MinSESs = _CSdslSturPerfCurr15MinSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 14),
    _CSdslSturPerfCurr15MinSESs_Type()
)
cSdslSturPerfCurr15MinSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinSESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinSESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinSESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-R in the current 15-minute interval.")
_CSdslSturPerfCurr15MinUASs_Type = PerfCurrentCount
_CSdslSturPerfCurr15MinUASs_Object = MibTableColumn
cSdslSturPerfCurr15MinUASs = _CSdslSturPerfCurr15MinUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 15),
    _CSdslSturPerfCurr15MinUASs_Type()
)
cSdslSturPerfCurr15MinUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr15MinUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-R in the current 15-minute interval.")


class _CSdslSturPerfCurr1DayTimeElapsed_Type(SdslPerfTimeElapsed):
    """Custom type cSdslSturPerfCurr1DayTimeElapsed based on SdslPerfTimeElapsed"""
    subtypeSpec = SdslPerfTimeElapsed.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86399),
    )


_CSdslSturPerfCurr1DayTimeElapsed_Type.__name__ = "SdslPerfTimeElapsed"
_CSdslSturPerfCurr1DayTimeElapsed_Object = MibTableColumn
cSdslSturPerfCurr1DayTimeElapsed = _CSdslSturPerfCurr1DayTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 16),
    _CSdslSturPerfCurr1DayTimeElapsed_Type()
)
cSdslSturPerfCurr1DayTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayTimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the current measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")
_CSdslSturPerfCurr1DayLOSs_Type = SdslPerfCurrDayCount
_CSdslSturPerfCurr1DayLOSs_Object = MibTableColumn
cSdslSturPerfCurr1DayLOSs = _CSdslSturPerfCurr1DayLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 17),
    _CSdslSturPerfCurr1DayLOSs_Type()
)
cSdslSturPerfCurr1DayLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayLOSs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayLOSs.setDescription("This object specifies the number of seconds experienced by the STU-R in the current 1-day interval when there was LOS.")
_CSdslSturPerfCurr1DayLOSQs_Type = SdslPerfCurrDayCount
_CSdslSturPerfCurr1DayLOSQs_Object = MibTableColumn
cSdslSturPerfCurr1DayLOSQs = _CSdslSturPerfCurr1DayLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 18),
    _CSdslSturPerfCurr1DayLOSQs_Type()
)
cSdslSturPerfCurr1DayLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayLOSQs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayLOSQs.setDescription("This object specifies the number of seconds experienced by the STU-R in the current 1-day interval when there was LOSQ.")
_CSdslSturPerfCurr1DayCVs_Type = SdslPerfCurrDayCount
_CSdslSturPerfCurr1DayCVs_Object = MibTableColumn
cSdslSturPerfCurr1DayCVs = _CSdslSturPerfCurr1DayCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 19),
    _CSdslSturPerfCurr1DayCVs_Type()
)
cSdslSturPerfCurr1DayCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayCVs.setDescription("This object specifies the number of coding violations experienced by the STU-R in the current 1-day interval.")
_CSdslSturPerfCurr1DayESs_Type = SdslPerfCurrDayCount
_CSdslSturPerfCurr1DayESs_Object = MibTableColumn
cSdslSturPerfCurr1DayESs = _CSdslSturPerfCurr1DayESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 20),
    _CSdslSturPerfCurr1DayESs_Type()
)
cSdslSturPerfCurr1DayESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayESs.setDescription("This object specifies the number of errored seconds experienced by the STU-R in the current 1-day interval.")
_CSdslSturPerfCurr1DaySESs_Type = SdslPerfCurrDayCount
_CSdslSturPerfCurr1DaySESs_Object = MibTableColumn
cSdslSturPerfCurr1DaySESs = _CSdslSturPerfCurr1DaySESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 21),
    _CSdslSturPerfCurr1DaySESs_Type()
)
cSdslSturPerfCurr1DaySESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DaySESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DaySESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DaySESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-R in the current 1-day interval.")
_CSdslSturPerfCurr1DayUASs_Type = SdslPerfCurrDayCount
_CSdslSturPerfCurr1DayUASs_Object = MibTableColumn
cSdslSturPerfCurr1DayUASs = _CSdslSturPerfCurr1DayUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 22),
    _CSdslSturPerfCurr1DayUASs_Type()
)
cSdslSturPerfCurr1DayUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfCurr1DayUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-R in the current 1-day interval.")


class _CSdslSturPerfPrev1DayMoniSecs_Type(Integer32):
    """Custom type cSdslSturPerfPrev1DayMoniSecs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86400),
    )


_CSdslSturPerfPrev1DayMoniSecs_Type.__name__ = "Integer32"
_CSdslSturPerfPrev1DayMoniSecs_Object = MibTableColumn
cSdslSturPerfPrev1DayMoniSecs = _CSdslSturPerfPrev1DayMoniSecs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 23),
    _CSdslSturPerfPrev1DayMoniSecs_Type()
)
cSdslSturPerfPrev1DayMoniSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayMoniSecs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayMoniSecs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayMoniSecs.setDescription("The amount of time in the previous 1-day interval over which the performance monitoring information is actually counted. This value will be the same as the interval duration except in a situation where performance monitoring data could not be collected for any reason.")
_CSdslSturPerfPrev1DayLOSs_Type = SdslPerfPrevDayCount
_CSdslSturPerfPrev1DayLOSs_Object = MibTableColumn
cSdslSturPerfPrev1DayLOSs = _CSdslSturPerfPrev1DayLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 24),
    _CSdslSturPerfPrev1DayLOSs_Type()
)
cSdslSturPerfPrev1DayLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayLOSs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayLOSs.setDescription("This object specifies the number of seconds in the current 1-day interval when the STU-R experienced LOS.")
_CSdslSturPerfPrev1DayLOSQs_Type = SdslPerfPrevDayCount
_CSdslSturPerfPrev1DayLOSQs_Object = MibTableColumn
cSdslSturPerfPrev1DayLOSQs = _CSdslSturPerfPrev1DayLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 25),
    _CSdslSturPerfPrev1DayLOSQs_Type()
)
cSdslSturPerfPrev1DayLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayLOSQs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayLOSQs.setDescription("This object specifies the number of seconds in the previous 1-day interval when the STU-R experienced LOSQ.")
_CSdslSturPerfPrev1DayCVs_Type = SdslPerfPrevDayCount
_CSdslSturPerfPrev1DayCVs_Object = MibTableColumn
cSdslSturPerfPrev1DayCVs = _CSdslSturPerfPrev1DayCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 26),
    _CSdslSturPerfPrev1DayCVs_Type()
)
cSdslSturPerfPrev1DayCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayCVs.setDescription("This object specifies the number of coding violations experienced by the STU-R in the previous 1-day interval.")
_CSdslSturPerfPrev1DayESs_Type = SdslPerfPrevDayCount
_CSdslSturPerfPrev1DayESs_Object = MibTableColumn
cSdslSturPerfPrev1DayESs = _CSdslSturPerfPrev1DayESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 27),
    _CSdslSturPerfPrev1DayESs_Type()
)
cSdslSturPerfPrev1DayESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayESs.setDescription("This object specifies the number of errored seconds experienced by the STU-R in the previous 1-day interval.")
_CSdslSturPerfPrev1DaySESs_Type = SdslPerfPrevDayCount
_CSdslSturPerfPrev1DaySESs_Object = MibTableColumn
cSdslSturPerfPrev1DaySESs = _CSdslSturPerfPrev1DaySESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 28),
    _CSdslSturPerfPrev1DaySESs_Type()
)
cSdslSturPerfPrev1DaySESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DaySESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DaySESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DaySESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-R in the previous 1-day interval.")
_CSdslSturPerfPrev1DayUASs_Type = SdslPerfPrevDayCount
_CSdslSturPerfPrev1DayUASs_Object = MibTableColumn
cSdslSturPerfPrev1DayUASs = _CSdslSturPerfPrev1DayUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 7, 1, 29),
    _CSdslSturPerfPrev1DayUASs_Type()
)
cSdslSturPerfPrev1DayUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturPerfPrev1DayUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-R in the previous 1-day interval.")
_CSdslStucIntervalTable_Object = MibTable
cSdslStucIntervalTable = _CSdslStucIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8)
)
if mibBuilder.loadTexts:
    cSdslStucIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalTable.setReference("Tesink, K., Textual Conventions for MIB Modules Using Performance History Based on 15 Minute Intervals, RFC 2493, January 1999.")
if mibBuilder.loadTexts:
    cSdslStucIntervalTable.setDescription("This table contains physical-layer statistics intervals for STU-C class devices supported by the system. The interval tables are modeled after RFC 2493, Textual Conventions for MIB Modules Using Performance History Based on 15 Minute Intervals, RFC 2493")
_CSdslStucIntervalEntry_Object = MibTableRow
cSdslStucIntervalEntry = _CSdslStucIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1)
)
cSdslStucIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SDSL-LINE-MIB", "cSdslStucIntervalNumber"),
)
if mibBuilder.loadTexts:
    cSdslStucIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalEntry.setDescription("A 15-miute interval of physical-layer statistics for a STU-C class device supported by the system. There exists up to 96 entries for each ifEntry with an ifType of sdsl(96).")


class _CSdslStucIntervalNumber_Type(Integer32):
    """Custom type cSdslStucIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CSdslStucIntervalNumber_Type.__name__ = "Integer32"
_CSdslStucIntervalNumber_Object = MibTableColumn
cSdslStucIntervalNumber = _CSdslStucIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 1),
    _CSdslStucIntervalNumber_Type()
)
cSdslStucIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSdslStucIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalNumber.setDescription("The interval in which the statistics were collected, where the value of 1 represents the most recent interval, and the value of 96 represents the interval collected 24 hours ago. Intervals 2..96 are optional.")
_CSdslStucIntervalValidData_Type = TruthValue
_CSdslStucIntervalValidData_Object = MibTableColumn
cSdslStucIntervalValidData = _CSdslStucIntervalValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 2),
    _CSdslStucIntervalValidData_Type()
)
cSdslStucIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalValidData.setDescription("This object specifies whether the data for this interval is valid.")
_CSdslStucIntervalLOSs_Type = PerfIntervalCount
_CSdslStucIntervalLOSs_Object = MibTableColumn
cSdslStucIntervalLOSs = _CSdslStucIntervalLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 3),
    _CSdslStucIntervalLOSs_Type()
)
cSdslStucIntervalLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucIntervalLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalLOSs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucIntervalLOSs.setDescription("This object specifies the number of seconds in the interval when the STU-C experienced LOS.")
_CSdslStucIntervalLOSQs_Type = PerfIntervalCount
_CSdslStucIntervalLOSQs_Object = MibTableColumn
cSdslStucIntervalLOSQs = _CSdslStucIntervalLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 4),
    _CSdslStucIntervalLOSQs_Type()
)
cSdslStucIntervalLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucIntervalLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalLOSQs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucIntervalLOSQs.setDescription("This object specifies the number of seconds in the interval when the STU-C experienced LOSQ.")
_CSdslStucIntervalCVs_Type = PerfIntervalCount
_CSdslStucIntervalCVs_Object = MibTableColumn
cSdslStucIntervalCVs = _CSdslStucIntervalCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 5),
    _CSdslStucIntervalCVs_Type()
)
cSdslStucIntervalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucIntervalCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalCVs.setDescription("This object specifies the number of coding violations experienced by the STU-C in the interval.")
_CSdslStucIntervalESs_Type = PerfIntervalCount
_CSdslStucIntervalESs_Object = MibTableColumn
cSdslStucIntervalESs = _CSdslStucIntervalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 6),
    _CSdslStucIntervalESs_Type()
)
cSdslStucIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucIntervalESs.setDescription("This object specifies the number of errored seconds experienced by the STU-C in the interval.")
_CSdslStucIntervalSESs_Type = PerfIntervalCount
_CSdslStucIntervalSESs_Object = MibTableColumn
cSdslStucIntervalSESs = _CSdslStucIntervalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 7),
    _CSdslStucIntervalSESs_Type()
)
cSdslStucIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalSESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucIntervalSESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-C in the interval.")
_CSdslStucIntervalUASs_Type = PerfIntervalCount
_CSdslStucIntervalUASs_Object = MibTableColumn
cSdslStucIntervalUASs = _CSdslStucIntervalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 8),
    _CSdslStucIntervalUASs_Type()
)
cSdslStucIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslStucIntervalUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-C in the interval.")
_CSdslStucIntervalInits_Type = PerfIntervalCount
_CSdslStucIntervalInits_Object = MibTableColumn
cSdslStucIntervalInits = _CSdslStucIntervalInits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 9),
    _CSdslStucIntervalInits_Type()
)
cSdslStucIntervalInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucIntervalInits.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalInits.setDescription("This object specifies the number of line initializations attempted by the STU-C in the interval.")
_CSdslStucIntervalUnavlRsrcs_Type = PerfIntervalCount
_CSdslStucIntervalUnavlRsrcs_Object = MibTableColumn
cSdslStucIntervalUnavlRsrcs = _CSdslStucIntervalUnavlRsrcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 8, 1, 10),
    _CSdslStucIntervalUnavlRsrcs_Type()
)
cSdslStucIntervalUnavlRsrcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslStucIntervalUnavlRsrcs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucIntervalUnavlRsrcs.setDescription("This object specifies the number of packets discarded on the STU-C due to unavailable resources, such as lack of buffer space in the interval.")
_CSdslSturIntervalTable_Object = MibTable
cSdslSturIntervalTable = _CSdslSturIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9)
)
if mibBuilder.loadTexts:
    cSdslSturIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalTable.setReference("Tesink, K., Textual Conventions for MIB Modules Using Performance History Based on 15 Minute Intervals, RFC 2493, January 1999.")
if mibBuilder.loadTexts:
    cSdslSturIntervalTable.setDescription("This table contains physical-layer statistics intervals for STU-R class devices supported by the system. The interval tables are modeled after RFC 2493, Textual Conventions for MIB Modules Using Performance History Based on 15 Minute Intervals, RFC 2493")
_CSdslSturIntervalEntry_Object = MibTableRow
cSdslSturIntervalEntry = _CSdslSturIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9, 1)
)
cSdslSturIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SDSL-LINE-MIB", "cSdslSturIntervalNumber"),
)
if mibBuilder.loadTexts:
    cSdslSturIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalEntry.setDescription("A 15-miute interval of physical-layer statistics for a STU-R class device supported by the system. There exists up to 96 entries for each ifEntry with an ifType of sdsl(96).")


class _CSdslSturIntervalNumber_Type(Integer32):
    """Custom type cSdslSturIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CSdslSturIntervalNumber_Type.__name__ = "Integer32"
_CSdslSturIntervalNumber_Object = MibTableColumn
cSdslSturIntervalNumber = _CSdslSturIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9, 1, 1),
    _CSdslSturIntervalNumber_Type()
)
cSdslSturIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSdslSturIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalNumber.setDescription("The interval in which the statistics were collected, where the value of 1 represents the most recent interval, and the value of 96 represents the interval collected 24 hours ago. Intervals 2..96 are optional.")
_CSdslSturIntervalValidData_Type = TruthValue
_CSdslSturIntervalValidData_Object = MibTableColumn
cSdslSturIntervalValidData = _CSdslSturIntervalValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9, 1, 2),
    _CSdslSturIntervalValidData_Type()
)
cSdslSturIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalValidData.setDescription("This object specifies whether the data for this interval is valid.")
_CSdslSturIntervalLOSs_Type = PerfIntervalCount
_CSdslSturIntervalLOSs_Object = MibTableColumn
cSdslSturIntervalLOSs = _CSdslSturIntervalLOSs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9, 1, 3),
    _CSdslSturIntervalLOSs_Type()
)
cSdslSturIntervalLOSs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturIntervalLOSs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalLOSs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturIntervalLOSs.setDescription("This object specifies the number of seconds in the interval when the STU-R experienced LOS.")
_CSdslSturIntervalLOSQs_Type = PerfIntervalCount
_CSdslSturIntervalLOSQs_Object = MibTableColumn
cSdslSturIntervalLOSQs = _CSdslSturIntervalLOSQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9, 1, 4),
    _CSdslSturIntervalLOSQs_Type()
)
cSdslSturIntervalLOSQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturIntervalLOSQs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalLOSQs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturIntervalLOSQs.setDescription("This object specifies the number of seconds in the interval when the STU-R experienced LOSQ.")
_CSdslSturIntervalCVs_Type = PerfIntervalCount
_CSdslSturIntervalCVs_Object = MibTableColumn
cSdslSturIntervalCVs = _CSdslSturIntervalCVs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9, 1, 5),
    _CSdslSturIntervalCVs_Type()
)
cSdslSturIntervalCVs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturIntervalCVs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalCVs.setDescription("This object specifies the number of coding violations experienced by the STU-R in the interval.")
_CSdslSturIntervalESs_Type = PerfIntervalCount
_CSdslSturIntervalESs_Object = MibTableColumn
cSdslSturIntervalESs = _CSdslSturIntervalESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9, 1, 6),
    _CSdslSturIntervalESs_Type()
)
cSdslSturIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturIntervalESs.setDescription("This object specifies the number of errored seconds experienced by the STU-R in the interval.")
_CSdslSturIntervalSESs_Type = PerfIntervalCount
_CSdslSturIntervalSESs_Object = MibTableColumn
cSdslSturIntervalSESs = _CSdslSturIntervalSESs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9, 1, 7),
    _CSdslSturIntervalSESs_Type()
)
cSdslSturIntervalSESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturIntervalSESs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalSESs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturIntervalSESs.setDescription("This object specifies the number of severely errored seconds experienced by the STU-R in the interval.")
_CSdslSturIntervalUASs_Type = PerfIntervalCount
_CSdslSturIntervalUASs_Object = MibTableColumn
cSdslSturIntervalUASs = _CSdslSturIntervalUASs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 9, 1, 8),
    _CSdslSturIntervalUASs_Type()
)
cSdslSturIntervalUASs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSdslSturIntervalUASs.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturIntervalUASs.setUnits("seconds")
if mibBuilder.loadTexts:
    cSdslSturIntervalUASs.setDescription("This object specifies the number of unavailable seconds experienced by the STU-R in the interval.")
_CSdslLineConfProfileTable_Object = MibTable
cSdslLineConfProfileTable = _CSdslLineConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14)
)
if mibBuilder.loadTexts:
    cSdslLineConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineConfProfileTable.setDescription("This table extends the adslLineConfProfileTable and contains enterprise-specific SDSL line configuration information.")
_CSdslLineConfProfileEntry_Object = MibTableRow
cSdslLineConfProfileEntry = _CSdslLineConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1)
)
cSdslLineConfProfileEntry.setIndexNames(
    (1, "ADSL-LINE-MIB", "adslLineConfProfileName"),
)
if mibBuilder.loadTexts:
    cSdslLineConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineConfProfileEntry.setDescription("A configuration profile containing enterprise-specific SDSL line configuration information.")


class _CSdslLineMaxRate_Type(Integer32):
    """Custom type cSdslLineMaxRate based on Integer32"""
    defaultValue = 784000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(144000, 144000),
        ValueRangeConstraint(272000, 272000),
        ValueRangeConstraint(400000, 400000),
        ValueRangeConstraint(528000, 528000),
        ValueRangeConstraint(784000, 784000),
        ValueRangeConstraint(1040000, 1040000),
        ValueRangeConstraint(1168000, 1168000),
        ValueRangeConstraint(1552000, 1552000),
        ValueRangeConstraint(2064000, 2064000),
        ValueRangeConstraint(2320000, 2320000),
    )


_CSdslLineMaxRate_Type.__name__ = "Integer32"
_CSdslLineMaxRate_Object = MibTableColumn
cSdslLineMaxRate = _CSdslLineMaxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 1),
    _CSdslLineMaxRate_Type()
)
cSdslLineMaxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslLineMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineMaxRate.setUnits("bps")
if mibBuilder.loadTexts:
    cSdslLineMaxRate.setDescription("This object specifies the desired line rate which the STU-C will attempt to train at.")


class _CSdslLineFramingMode_Type(Integer32):
    """Custom type cSdslLineFramingMode based on Integer32"""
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
        *(("none", 1),
          ("other", 2),
          ("hdsl", 3),
          ("gShdsl", 4),
          ("hdsl2", 5),
          ("ds1", 6))
    )


_CSdslLineFramingMode_Type.__name__ = "Integer32"
_CSdslLineFramingMode_Object = MibTableColumn
cSdslLineFramingMode = _CSdslLineFramingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 2),
    _CSdslLineFramingMode_Type()
)
cSdslLineFramingMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslLineFramingMode.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineFramingMode.setDescription("This object specifies the desired Transmission Convergence framing structure being used by the interface.")


class _CSdslStucTargetSnrMgn_Type(Integer32):
    """Custom type cSdslStucTargetSnrMgn based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CSdslStucTargetSnrMgn_Type.__name__ = "Integer32"
_CSdslStucTargetSnrMgn_Object = MibTableColumn
cSdslStucTargetSnrMgn = _CSdslStucTargetSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 3),
    _CSdslStucTargetSnrMgn_Type()
)
cSdslStucTargetSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslStucTargetSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucTargetSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslStucTargetSnrMgn.setDescription("This object specifies the target SNR margin. This is the desired noise margin the STU-C must achieve with a BER of 10-7 or better to successfully complete training. The value for this object must be in multiples of 10. The specified value will be rounded down to the nearest valid tenth dB level if the value is not in multiples of 10.")


class _CSdslStucMaxSnrMgn_Type(Integer32):
    """Custom type cSdslStucMaxSnrMgn based on Integer32"""
    defaultValue = 90

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CSdslStucMaxSnrMgn_Type.__name__ = "Integer32"
_CSdslStucMaxSnrMgn_Object = MibTableColumn
cSdslStucMaxSnrMgn = _CSdslStucMaxSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 4),
    _CSdslStucMaxSnrMgn_Type()
)
cSdslStucMaxSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslStucMaxSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucMaxSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslStucMaxSnrMgn.setDescription("This object specifies the maximum acceptable SNR margin. If the noise margin exceeds this level, then the STU-C should attempt to reduce its power output to optimize its operation. The value for this object must be in multiples of 10. The specified value will be rounded down to the nearest valid tenth dB level if the value is not in multiples of 10.")


class _CSdslStucMinSnrMgn_Type(Integer32):
    """Custom type cSdslStucMinSnrMgn based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CSdslStucMinSnrMgn_Type.__name__ = "Integer32"
_CSdslStucMinSnrMgn_Object = MibTableColumn
cSdslStucMinSnrMgn = _CSdslStucMinSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 5),
    _CSdslStucMinSnrMgn_Type()
)
cSdslStucMinSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslStucMinSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucMinSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslStucMinSnrMgn.setDescription("This object specifies the minimum acceptable SNR margin. If the noise margin falls below this level, the STU-C will retrain. The value for this object must be in multiples of 10. The specified value will be rounded down to the nearest valid tenth dB level if the value is not in multiples of 10.")


class _CSdslStucOutputPwr_Type(Integer32):
    """Custom type cSdslStucOutputPwr based on Integer32"""
    defaultValue = 130

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CSdslStucOutputPwr_Type.__name__ = "Integer32"
_CSdslStucOutputPwr_Object = MibTableColumn
cSdslStucOutputPwr = _CSdslStucOutputPwr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 6),
    _CSdslStucOutputPwr_Type()
)
cSdslStucOutputPwr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslStucOutputPwr.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucOutputPwr.setUnits("tenth dBm")
if mibBuilder.loadTexts:
    cSdslStucOutputPwr.setDescription("This object specifies the transmit power level used by the STU-C. The value for this object must be in multiples of 10. The specified value will be rounded down to the nearest valid tenth dB level if the value is not in multiples of 10.")


class _CSdslShdslLineMaxRate_Type(Integer32):
    """Custom type cSdslShdslLineMaxRate based on Integer32"""
    defaultValue = 776000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(72000,
              136000,
              200000,
              264000,
              392000,
              520000,
              776000,
              784000,
              1032000,
              1160000,
              1544000,
              1552000,
              2056000,
              2312000,
              2376000)
        )
    )
    namedValues = NamedValues(
        *(("r72000", 72000),
          ("r136000", 136000),
          ("r200000", 200000),
          ("r264000", 264000),
          ("r392000", 392000),
          ("r520000", 520000),
          ("r776000", 776000),
          ("r784000", 784000),
          ("r1032000", 1032000),
          ("r1160000", 1160000),
          ("r1544000", 1544000),
          ("r1552000", 1552000),
          ("r2056000", 2056000),
          ("r2312000", 2312000),
          ("r2376000", 2376000))
    )


_CSdslShdslLineMaxRate_Type.__name__ = "Integer32"
_CSdslShdslLineMaxRate_Object = MibTableColumn
cSdslShdslLineMaxRate = _CSdslShdslLineMaxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 7),
    _CSdslShdslLineMaxRate_Type()
)
cSdslShdslLineMaxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslShdslLineMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    cSdslShdslLineMaxRate.setUnits("bps")
if mibBuilder.loadTexts:
    cSdslShdslLineMaxRate.setReference("ITU Draft G.Shdsl, Single-Pair High Speed Digital Subscriber Line(SHDSL) Transceivers")
if mibBuilder.loadTexts:
    cSdslShdslLineMaxRate.setDescription("This object specifies the desired line rate at which the G.shdsl STU-C will attempt to train.")


class _CSdslStucPsdMaskType_Type(Integer32):
    """Custom type cSdslStucPsdMaskType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("symmetric", 1),
          ("asymmetric", 2))
    )


_CSdslStucPsdMaskType_Type.__name__ = "Integer32"
_CSdslStucPsdMaskType_Object = MibTableColumn
cSdslStucPsdMaskType = _CSdslStucPsdMaskType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 8),
    _CSdslStucPsdMaskType_Type()
)
cSdslStucPsdMaskType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslStucPsdMaskType.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPsdMaskType.setDescription("This object specifies the PSD mask type for the transceiver. For all values of the cSdslShdslLineMaxRate, the symmetric PSD masktype is selectable. Asymmetric mask is only selectable for the following rates: 776000, 784000, 1552000, 2056000, 2312000.")


class _CSdslStucAnnex_Type(Integer32):
    """Custom type cSdslStucAnnex based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("annexA", 1),
          ("annexB", 2))
    )


_CSdslStucAnnex_Type.__name__ = "Integer32"
_CSdslStucAnnex_Object = MibTableColumn
cSdslStucAnnex = _CSdslStucAnnex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 9),
    _CSdslStucAnnex_Type()
)
cSdslStucAnnex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslStucAnnex.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucAnnex.setDescription("This object specifies the operating conditions for the port of G.shdsl CO equipment . Annex A is optimized for conditions typically encountered within the North American network,whereas Annex B is optimized for conditions typically encountered within the European network.")


class _CSdslLineEquipmentType_Type(Integer32):
    """Custom type cSdslLineEquipmentType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("stuR", 1),
          ("stuC", 2))
    )


_CSdslLineEquipmentType_Type.__name__ = "Integer32"
_CSdslLineEquipmentType_Object = MibTableColumn
cSdslLineEquipmentType = _CSdslLineEquipmentType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 10),
    _CSdslLineEquipmentType_Type()
)
cSdslLineEquipmentType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslLineEquipmentType.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineEquipmentType.setDescription("This object specifies the type of the STU device ,either STU-C or STU-R")


class _CSdslLineAutoRateEnable_Type(TruthValue):
    """Custom type cSdslLineAutoRateEnable based on TruthValue"""
    defaultValue = 2


_CSdslLineAutoRateEnable_Type.__name__ = "TruthValue"
_CSdslLineAutoRateEnable_Object = MibTableColumn
cSdslLineAutoRateEnable = _CSdslLineAutoRateEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 11),
    _CSdslLineAutoRateEnable_Type()
)
cSdslLineAutoRateEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslLineAutoRateEnable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineAutoRateEnable.setDescription("This object specifies whether the device uses the rate adaptive training mode.")


class _CSdslStucThresholdSnrMgn_Type(Integer32):
    """Custom type cSdslStucThresholdSnrMgn based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CSdslStucThresholdSnrMgn_Type.__name__ = "Integer32"
_CSdslStucThresholdSnrMgn_Object = MibTableColumn
cSdslStucThresholdSnrMgn = _CSdslStucThresholdSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 12),
    _CSdslStucThresholdSnrMgn_Type()
)
cSdslStucThresholdSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslStucThresholdSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucThresholdSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslStucThresholdSnrMgn.setDescription("This object specifies the SNR margin threshold. An appropriate alarm should be generated when the difference between the actual SNR and the SNR required to maintain BER of 10E-7 is less than this value. The value for this object must be in multiples of 10. The specified value will be rounded down to the nearest valid tenth dB level if the value is not in multiples of 10. If the agent implements the CISCO-ENTITY-ALARM-MIB, the alarm generated should be through the mechanism defined by the CISCO-ENTITY-ALARM-MIB. Furthermore, the default severity of this alarm should be 'minor'.")


class _CSdslSturAnnex_Type(Integer32):
    """Custom type cSdslSturAnnex based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("annexA", 1),
          ("annexB", 2))
    )


_CSdslSturAnnex_Type.__name__ = "Integer32"
_CSdslSturAnnex_Object = MibTableColumn
cSdslSturAnnex = _CSdslSturAnnex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 14, 1, 13),
    _CSdslSturAnnex_Type()
)
cSdslSturAnnex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslSturAnnex.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturAnnex.setDescription("This object specifies the operating conditions for the port of G.shdsl CPE equipment. Annex A is optimized for conditions typically encountered within the North American network,whereas Annex B is optimized for conditions typically encountered within the European network.")
_CSdslLineAlarmConfProfileTable_Object = MibTable
cSdslLineAlarmConfProfileTable = _CSdslLineAlarmConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 15)
)
if mibBuilder.loadTexts:
    cSdslLineAlarmConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineAlarmConfProfileTable.setDescription("This table extends the adslLineAlarmConfProfileTable and contains enterprise-specific SDSL line configuration information pertaining to alarms.")
_CSdslLineAlarmConfProfileEntry_Object = MibTableRow
cSdslLineAlarmConfProfileEntry = _CSdslLineAlarmConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 15, 1)
)
cSdslLineAlarmConfProfileEntry.setIndexNames(
    (1, "ADSL-LINE-MIB", "adslLineAlarmConfProfileName"),
)
if mibBuilder.loadTexts:
    cSdslLineAlarmConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSdslLineAlarmConfProfileEntry.setDescription("A configuration profile containing enterprise-specific SDSL line configuration information pertaining to alarms")


class _CSdslStucThreshMinRate_Type(Integer32):
    """Custom type cSdslStucThreshMinRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CSdslStucThreshMinRate_Type.__name__ = "Integer32"
_CSdslStucThreshMinRate_Object = MibTableColumn
cSdslStucThreshMinRate = _CSdslStucThreshMinRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 15, 1, 1),
    _CSdslStucThreshMinRate_Type()
)
cSdslStucThreshMinRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslStucThreshMinRate.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucThreshMinRate.setUnits("bps")
if mibBuilder.loadTexts:
    cSdslStucThreshMinRate.setDescription("This object specifies the line rate threshold. When the agent observes the line rate fall below this value, an appropriate alarm should be generated. The default value for this object should be the value of the cSdslLineMaxRate object. If the agent implements the CISCO-ENTITY-ALARM-MIB, the alarm generated should be through the mechanism defined by the CISCO-ENTITY-ALARM-MIB. Furthermore, the default severity of this alarm should be 'minor'.")


class _CSdslStucThreshMinSnrMgn_Type(Integer32):
    """Custom type cSdslStucThreshMinSnrMgn based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CSdslStucThreshMinSnrMgn_Type.__name__ = "Integer32"
_CSdslStucThreshMinSnrMgn_Object = MibTableColumn
cSdslStucThreshMinSnrMgn = _CSdslStucThreshMinSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 1, 15, 1, 2),
    _CSdslStucThreshMinSnrMgn_Type()
)
cSdslStucThreshMinSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cSdslStucThreshMinSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucThreshMinSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cSdslStucThreshMinSnrMgn.setDescription("This object specifies the SNR margin threshold. When the agent observes the received SNR margin fall below this value, an appropriate alarm should be generated. If the agent implements the CISCO-ENTITY-ALARM-MIB, the alarm generated should be through the mechanism defined by the CISCO-ENTITY-ALARM-MIB. Furthermore, the default severity of this alarm should be 'minor'.")
_CiscoSdslLineMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
ciscoSdslLineMIBNotificationsPrefix = _CiscoSdslLineMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 2)
)
_CiscoSdslLineMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoSdslLineMIBNotifications = _CiscoSdslLineMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 2, 0)
)
_CiscoSdslLineMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSdslLineMIBConformance = _CiscoSdslLineMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3)
)
_CiscoSdslLineMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSdslLineMIBCompliances = _CiscoSdslLineMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 1)
)
_CiscoSdslLineMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSdslLineMIBGroups = _CiscoSdslLineMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2)
)

# Managed Objects groups

cSdslStucBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 1)
)
cSdslStucBasicGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslLineCoding"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineFraming"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineSpecific"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineConfProfile"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineAlarmConfProfile"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucInvSerialNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucInvVendorId"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucInvVersionNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucState"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucDefect"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrGain"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrOutputPwr"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrAtn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineMaxRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineFramingMode"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucTargetSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucOutputPwr"))
)
if mibBuilder.loadTexts:
    cSdslStucBasicGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSdslStucBasicGroup.setDescription("A collection of managed objects defining the basic operation of an STU-C (i.e., no rate adaptation). This specification is replaced by cSdslStucBasicGroupRev1.")

cSdslSturBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 2)
)
cSdslSturBasicGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslLineCoding"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineFraming"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineSpecific"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvSerialNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVendorId"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVersionNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturState"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturDefect"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrGain"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrOutputPwr"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrAtn"))
)
if mibBuilder.loadTexts:
    cSdslSturBasicGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSdslSturBasicGroup.setDescription("A collection of managed objects defining the basic operation of an STU-R.This specification is replaced by cSdslSturBasicGroupRev1")

cSdslSturGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 3)
)
cSdslSturGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslSturInvSerialNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVendorId"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVersionNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturState"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturDefect"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrGain"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrOutputPwr"))
)
if mibBuilder.loadTexts:
    cSdslSturGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSdslSturGroup.setDescription("A collection of managed objects defining the capability to remotely manage a STU-R. This is replaced by cSdslSturGroupRev1.")

cSdslStucPMCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 4)
)
cSdslStucPMCounterGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslStucPerfLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfSESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfUASs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfInits"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucUnavailRsrcs"))
)
if mibBuilder.loadTexts:
    cSdslStucPMCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPMCounterGroup.setDescription("A collection of managed objects defining basic near-end performance monitoring capability.")

cSdslStucPM15MinIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 5)
)
cSdslStucPM15MinIntervalGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslStucPerfValidIntervals"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfInvalidIntervals"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr15MinTimeElapse"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr15MinLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr15MinLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr15MinCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr15MinESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr15MinSESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr15MinUASs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr15MinInits"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr15MinUnavlRsrcs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucIntervalValidData"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucIntervalLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucIntervalLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucIntervalCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucIntervalESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucIntervalSESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucIntervalUASs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucIntervalInits"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucIntervalUnavlRsrcs"))
)
if mibBuilder.loadTexts:
    cSdslStucPM15MinIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPM15MinIntervalGroup.setDescription("A collection of managed objects defining near-end performance data collection capability using 15-minute intervals.")

cSdslStucPM1DayIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 6)
)
cSdslStucPM1DayIntervalGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr1DayTimeElapsed"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr1DayLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr1DayLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr1DayCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr1DayESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr1DaySESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr1DayUASs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr1DayInits"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfCurr1DayUnavlRsrcs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfPrev1DayMoniSecs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfPrev1DayLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfPrev1DayLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfPrev1DayCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfPrev1DayESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfPrev1DaySESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfPrev1DayUASs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfPrev1DayInits"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPerfPrev1DayUnavlRsrcs"))
)
if mibBuilder.loadTexts:
    cSdslStucPM1DayIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucPM1DayIntervalGroup.setDescription("A collection of managed objects defining near-end performance data collection capability using 1-day intervals.")

cSdslSturPMCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 7)
)
cSdslSturPMCounterGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslSturPerfLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfSESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfUASs"))
)
if mibBuilder.loadTexts:
    cSdslSturPMCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPMCounterGroup.setDescription("A collection of managed objects defining basic far-end performance monitoring capability.")

cSdslSturPM15MinIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 8)
)
cSdslSturPM15MinIntervalGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslSturPerfValidIntervals"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfInvalidIntervals"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr15MinTimeElapse"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr15MinLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr15MinLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr15MinCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr15MinESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr15MinSESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr15MinUASs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturIntervalLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturIntervalLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturIntervalCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturIntervalESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturIntervalSESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturIntervalUASs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturIntervalValidData"))
)
if mibBuilder.loadTexts:
    cSdslSturPM15MinIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPM15MinIntervalGroup.setDescription("A collection of managed objects defining far-end performance data collection capability using 15-minute intervals.")

cSdslSturPM1DayIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 9)
)
cSdslSturPM1DayIntervalGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr1DayTimeElapsed"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr1DayLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr1DayLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr1DayCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr1DayESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr1DaySESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfCurr1DayUASs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfPrev1DayMoniSecs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfPrev1DayLOSs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfPrev1DayLOSQs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfPrev1DayCVs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfPrev1DayESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfPrev1DaySESs"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPerfPrev1DayUASs"))
)
if mibBuilder.loadTexts:
    cSdslSturPM1DayIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturPM1DayIntervalGroup.setDescription("A collection of managed objects defining far-end performance data collection capability using 1-day intervals.")

cSdslStucRateAdaptiveGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 10)
)
cSdslStucRateAdaptiveGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslStucCurrRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucMaxSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucMinSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucThreshMinRate"))
)
if mibBuilder.loadTexts:
    cSdslStucRateAdaptiveGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucRateAdaptiveGroup.setDescription("A collection of managed objects defining rate adaptive operation of an STU-C.")

cSdslStucAlarmConfProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 11)
)
cSdslStucAlarmConfProfileGroup.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslStucThreshMinRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucThreshMinSnrMgn"))
)
if mibBuilder.loadTexts:
    cSdslStucAlarmConfProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucAlarmConfProfileGroup.setDescription("A collection of traps generated by the agent to signal threshold alarms.")

cSdslStucBasicGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 12)
)
cSdslStucBasicGroupRev1.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslLineCoding"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineFraming"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineSpecific"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineConfProfile"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineAlarmConfProfile"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucInvSerialNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucInvVendorId"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucInvVersionNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucState"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucDefect"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrGain"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrOutputPwr"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrAtn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineMaxRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineFramingMode"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucTargetSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucMaxSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucMinSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucOutputPwr"),
        ("CISCO-SDSL-LINE-MIB", "cSdslShdslLineMaxRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPsdMaskType"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucAnnex"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineEquipmentType"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineAutoRateEnable"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucThresholdSnrMgn"))
)
if mibBuilder.loadTexts:
    cSdslStucBasicGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSdslStucBasicGroupRev1.setDescription("A collection of managed objects defining the basic operation of an STU-C. This specification is replaced by cSdslStucBasicGroupRev2.")

cSdslSturBasicGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 13)
)
cSdslSturBasicGroupRev1.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslLineCoding"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineFraming"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvSerialNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVendorId"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVersionNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturState"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturDefect"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrGain"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrOutputPwr"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrAtn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslShdslLineMaxRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineEquipmentType"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineAutoRateEnable"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturAnnex"))
)
if mibBuilder.loadTexts:
    cSdslSturBasicGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSdslSturBasicGroupRev1.setDescription("A collection of managed objects defining the basic operation of an STU-R. This specification is replaced by cSdslSturBasicGroupRev2")

cSdslStucBasicGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 14)
)
cSdslStucBasicGroupRev2.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslLineCoding"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineFraming"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineSpecific"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineConfProfile"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineAlarmConfProfile"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucInvSerialNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucInvVendorId"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucInvVersionNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucState"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucDefect"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrGainRev"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrOutputPwr"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucCurrAtn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineMaxRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineFramingMode"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucTargetSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucMaxSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucMinSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucOutputPwr"),
        ("CISCO-SDSL-LINE-MIB", "cSdslShdslLineMaxRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPsdMaskType"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucAnnex"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineEquipmentType"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineAutoRateEnable"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucThresholdSnrMgn"))
)
if mibBuilder.loadTexts:
    cSdslStucBasicGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cSdslStucBasicGroupRev2.setDescription("A collection of managed objects defining the basic operation of an STU-C.")

cSdslSturBasicGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 15)
)
cSdslSturBasicGroupRev2.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslLineCoding"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineFraming"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvSerialNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVendorId"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVersionNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturState"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturDefect"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrGainRev"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrOutputPwr"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrAtn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslShdslLineMaxRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineEquipmentType"),
        ("CISCO-SDSL-LINE-MIB", "cSdslLineAutoRateEnable"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturAnnex"))
)
if mibBuilder.loadTexts:
    cSdslSturBasicGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturBasicGroupRev2.setDescription("A collection of managed objects defining the basic operation of an STU-R.")

cSdslSturGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 2, 16)
)
cSdslSturGroupRev1.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslSturInvSerialNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVendorId"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturInvVersionNumber"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturState"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturDefect"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrRate"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrSnrMgn"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrGainRev"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturCurrOutputPwr"))
)
if mibBuilder.loadTexts:
    cSdslSturGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cSdslSturGroupRev1.setDescription("A collection of managed objects defining the capability to remotely manage a STU-R.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSdslLineMIBStucCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 1, 1)
)
ciscoSdslLineMIBStucCompliance.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslStucBasicGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPMCounterGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucRateAdaptiveGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPM15MinIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPM1DayIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPMCounterGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPM15MinIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPM1DayIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucAlarmConfProfileGroup"))
)
if mibBuilder.loadTexts:
    ciscoSdslLineMIBStucCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSdslLineMIBStucCompliance.setDescription("The compliance statement for entities that implement the CISCO-SDSL-LINE-MIB. Implementation of this MIB is mandatory for any platform that supports one or more SDSL line interfaces. This specification is replaced by ciscoSdslLineMIBStucComplianceRev1")

ciscoSdslLineMIBSturCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 1, 2)
)
ciscoSdslLineMIBSturCompliance.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslSturBasicGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPMCounterGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPM15MinIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPM1DayIntervalGroup"))
)
if mibBuilder.loadTexts:
    ciscoSdslLineMIBSturCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSdslLineMIBSturCompliance.setDescription("The compliance statement for entities that implement the CISCO-SDSL-LINE-MIB and manage SDSL STU-R class devices. Implementation of this MIB is mandatory for any platform that supports one or more SDSL line interfaces. This specification is replaced by ciscoSdslLineMIBSturComplianceRev1.")

ciscoSdslLineMIBStucComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 1, 3)
)
ciscoSdslLineMIBStucComplianceRev1.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslStucBasicGroupRev1"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPMCounterGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucRateAdaptiveGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPM15MinIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucPM1DayIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPMCounterGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPM15MinIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPM1DayIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslStucAlarmConfProfileGroup"))
)
if mibBuilder.loadTexts:
    ciscoSdslLineMIBStucComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSdslLineMIBStucComplianceRev1.setDescription("The compliance statement for entities that implement the CISCO-SDSL-LINE-MIB. Implementation of this MIB is mandatory for any platform that supports one or more SDSL line interfaces.")

ciscoSdslLineMIBSturComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 155, 3, 1, 4)
)
ciscoSdslLineMIBSturComplianceRev1.setObjects(
      *(("CISCO-SDSL-LINE-MIB", "cSdslSturBasicGroupRev1"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPMCounterGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPM15MinIntervalGroup"),
        ("CISCO-SDSL-LINE-MIB", "cSdslSturPM1DayIntervalGroup"))
)
if mibBuilder.loadTexts:
    ciscoSdslLineMIBSturComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSdslLineMIBSturComplianceRev1.setDescription("The compliance statement for entities that implement the CISCO-SDSL-LINE-MIB and manage SDSL STU-R class devices. Implementation of this MIB is mandatory for any platform that supports one or more SDSL line interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SDSL-LINE-MIB",
    **{"SdslPerfTimeElapsed": SdslPerfTimeElapsed,
       "SdslPerfCurrDayCount": SdslPerfCurrDayCount,
       "SdslPerfPrevDayCount": SdslPerfPrevDayCount,
       "SdslStuxDefect": SdslStuxDefect,
       "ciscoSdslLineMIB": ciscoSdslLineMIB,
       "ciscoSdslLineMIBObjects": ciscoSdslLineMIBObjects,
       "cSdslLineTable": cSdslLineTable,
       "cSdslLineEntry": cSdslLineEntry,
       "cSdslLineCoding": cSdslLineCoding,
       "cSdslLineFraming": cSdslLineFraming,
       "cSdslLineSpecific": cSdslLineSpecific,
       "cSdslLineConfProfile": cSdslLineConfProfile,
       "cSdslLineAlarmConfProfile": cSdslLineAlarmConfProfile,
       "cSdslStucPhysTable": cSdslStucPhysTable,
       "cSdslStucPhysEntry": cSdslStucPhysEntry,
       "cSdslStucInvSerialNumber": cSdslStucInvSerialNumber,
       "cSdslStucInvVendorId": cSdslStucInvVendorId,
       "cSdslStucInvVersionNumber": cSdslStucInvVersionNumber,
       "cSdslStucState": cSdslStucState,
       "cSdslStucDefect": cSdslStucDefect,
       "cSdslStucCurrRate": cSdslStucCurrRate,
       "cSdslStucCurrSnrMgn": cSdslStucCurrSnrMgn,
       "cSdslStucCurrGain": cSdslStucCurrGain,
       "cSdslStucCurrOutputPwr": cSdslStucCurrOutputPwr,
       "cSdslStucCurrAtn": cSdslStucCurrAtn,
       "cSdslStucCurrGainRev": cSdslStucCurrGainRev,
       "cSdslSturPhysTable": cSdslSturPhysTable,
       "cSdslSturPhysEntry": cSdslSturPhysEntry,
       "cSdslSturInvSerialNumber": cSdslSturInvSerialNumber,
       "cSdslSturInvVendorId": cSdslSturInvVendorId,
       "cSdslSturInvVersionNumber": cSdslSturInvVersionNumber,
       "cSdslSturState": cSdslSturState,
       "cSdslSturDefect": cSdslSturDefect,
       "cSdslSturCurrRate": cSdslSturCurrRate,
       "cSdslSturCurrSnrMgn": cSdslSturCurrSnrMgn,
       "cSdslSturCurrGain": cSdslSturCurrGain,
       "cSdslSturCurrOutputPwr": cSdslSturCurrOutputPwr,
       "cSdslSturCurrAtn": cSdslSturCurrAtn,
       "cSdslSturCurrGainRev": cSdslSturCurrGainRev,
       "cSdslStucPerfDataTable": cSdslStucPerfDataTable,
       "cSdslStucPerfDataEntry": cSdslStucPerfDataEntry,
       "cSdslStucPerfLOSs": cSdslStucPerfLOSs,
       "cSdslStucPerfLOSQs": cSdslStucPerfLOSQs,
       "cSdslStucPerfCVs": cSdslStucPerfCVs,
       "cSdslStucPerfESs": cSdslStucPerfESs,
       "cSdslStucPerfSESs": cSdslStucPerfSESs,
       "cSdslStucPerfUASs": cSdslStucPerfUASs,
       "cSdslStucPerfInits": cSdslStucPerfInits,
       "cSdslStucUnavailRsrcs": cSdslStucUnavailRsrcs,
       "cSdslStucPerfValidIntervals": cSdslStucPerfValidIntervals,
       "cSdslStucPerfInvalidIntervals": cSdslStucPerfInvalidIntervals,
       "cSdslStucPerfCurr15MinTimeElapse": cSdslStucPerfCurr15MinTimeElapse,
       "cSdslStucPerfCurr15MinLOSs": cSdslStucPerfCurr15MinLOSs,
       "cSdslStucPerfCurr15MinLOSQs": cSdslStucPerfCurr15MinLOSQs,
       "cSdslStucPerfCurr15MinCVs": cSdslStucPerfCurr15MinCVs,
       "cSdslStucPerfCurr15MinESs": cSdslStucPerfCurr15MinESs,
       "cSdslStucPerfCurr15MinSESs": cSdslStucPerfCurr15MinSESs,
       "cSdslStucPerfCurr15MinUASs": cSdslStucPerfCurr15MinUASs,
       "cSdslStucPerfCurr15MinInits": cSdslStucPerfCurr15MinInits,
       "cSdslStucPerfCurr15MinUnavlRsrcs": cSdslStucPerfCurr15MinUnavlRsrcs,
       "cSdslStucPerfCurr1DayTimeElapsed": cSdslStucPerfCurr1DayTimeElapsed,
       "cSdslStucPerfCurr1DayLOSs": cSdslStucPerfCurr1DayLOSs,
       "cSdslStucPerfCurr1DayLOSQs": cSdslStucPerfCurr1DayLOSQs,
       "cSdslStucPerfCurr1DayCVs": cSdslStucPerfCurr1DayCVs,
       "cSdslStucPerfCurr1DayESs": cSdslStucPerfCurr1DayESs,
       "cSdslStucPerfCurr1DaySESs": cSdslStucPerfCurr1DaySESs,
       "cSdslStucPerfCurr1DayUASs": cSdslStucPerfCurr1DayUASs,
       "cSdslStucPerfCurr1DayInits": cSdslStucPerfCurr1DayInits,
       "cSdslStucPerfCurr1DayUnavlRsrcs": cSdslStucPerfCurr1DayUnavlRsrcs,
       "cSdslStucPerfPrev1DayMoniSecs": cSdslStucPerfPrev1DayMoniSecs,
       "cSdslStucPerfPrev1DayLOSs": cSdslStucPerfPrev1DayLOSs,
       "cSdslStucPerfPrev1DayLOSQs": cSdslStucPerfPrev1DayLOSQs,
       "cSdslStucPerfPrev1DayCVs": cSdslStucPerfPrev1DayCVs,
       "cSdslStucPerfPrev1DayESs": cSdslStucPerfPrev1DayESs,
       "cSdslStucPerfPrev1DaySESs": cSdslStucPerfPrev1DaySESs,
       "cSdslStucPerfPrev1DayUASs": cSdslStucPerfPrev1DayUASs,
       "cSdslStucPerfPrev1DayInits": cSdslStucPerfPrev1DayInits,
       "cSdslStucPerfPrev1DayUnavlRsrcs": cSdslStucPerfPrev1DayUnavlRsrcs,
       "cSdslSturPerfDataTable": cSdslSturPerfDataTable,
       "cSdslSturPerfDataEntry": cSdslSturPerfDataEntry,
       "cSdslSturPerfLOSs": cSdslSturPerfLOSs,
       "cSdslSturPerfLOSQs": cSdslSturPerfLOSQs,
       "cSdslSturPerfCVs": cSdslSturPerfCVs,
       "cSdslSturPerfESs": cSdslSturPerfESs,
       "cSdslSturPerfSESs": cSdslSturPerfSESs,
       "cSdslSturPerfUASs": cSdslSturPerfUASs,
       "cSdslSturPerfValidIntervals": cSdslSturPerfValidIntervals,
       "cSdslSturPerfInvalidIntervals": cSdslSturPerfInvalidIntervals,
       "cSdslSturPerfCurr15MinTimeElapse": cSdslSturPerfCurr15MinTimeElapse,
       "cSdslSturPerfCurr15MinLOSs": cSdslSturPerfCurr15MinLOSs,
       "cSdslSturPerfCurr15MinLOSQs": cSdslSturPerfCurr15MinLOSQs,
       "cSdslSturPerfCurr15MinCVs": cSdslSturPerfCurr15MinCVs,
       "cSdslSturPerfCurr15MinESs": cSdslSturPerfCurr15MinESs,
       "cSdslSturPerfCurr15MinSESs": cSdslSturPerfCurr15MinSESs,
       "cSdslSturPerfCurr15MinUASs": cSdslSturPerfCurr15MinUASs,
       "cSdslSturPerfCurr1DayTimeElapsed": cSdslSturPerfCurr1DayTimeElapsed,
       "cSdslSturPerfCurr1DayLOSs": cSdslSturPerfCurr1DayLOSs,
       "cSdslSturPerfCurr1DayLOSQs": cSdslSturPerfCurr1DayLOSQs,
       "cSdslSturPerfCurr1DayCVs": cSdslSturPerfCurr1DayCVs,
       "cSdslSturPerfCurr1DayESs": cSdslSturPerfCurr1DayESs,
       "cSdslSturPerfCurr1DaySESs": cSdslSturPerfCurr1DaySESs,
       "cSdslSturPerfCurr1DayUASs": cSdslSturPerfCurr1DayUASs,
       "cSdslSturPerfPrev1DayMoniSecs": cSdslSturPerfPrev1DayMoniSecs,
       "cSdslSturPerfPrev1DayLOSs": cSdslSturPerfPrev1DayLOSs,
       "cSdslSturPerfPrev1DayLOSQs": cSdslSturPerfPrev1DayLOSQs,
       "cSdslSturPerfPrev1DayCVs": cSdslSturPerfPrev1DayCVs,
       "cSdslSturPerfPrev1DayESs": cSdslSturPerfPrev1DayESs,
       "cSdslSturPerfPrev1DaySESs": cSdslSturPerfPrev1DaySESs,
       "cSdslSturPerfPrev1DayUASs": cSdslSturPerfPrev1DayUASs,
       "cSdslStucIntervalTable": cSdslStucIntervalTable,
       "cSdslStucIntervalEntry": cSdslStucIntervalEntry,
       "cSdslStucIntervalNumber": cSdslStucIntervalNumber,
       "cSdslStucIntervalValidData": cSdslStucIntervalValidData,
       "cSdslStucIntervalLOSs": cSdslStucIntervalLOSs,
       "cSdslStucIntervalLOSQs": cSdslStucIntervalLOSQs,
       "cSdslStucIntervalCVs": cSdslStucIntervalCVs,
       "cSdslStucIntervalESs": cSdslStucIntervalESs,
       "cSdslStucIntervalSESs": cSdslStucIntervalSESs,
       "cSdslStucIntervalUASs": cSdslStucIntervalUASs,
       "cSdslStucIntervalInits": cSdslStucIntervalInits,
       "cSdslStucIntervalUnavlRsrcs": cSdslStucIntervalUnavlRsrcs,
       "cSdslSturIntervalTable": cSdslSturIntervalTable,
       "cSdslSturIntervalEntry": cSdslSturIntervalEntry,
       "cSdslSturIntervalNumber": cSdslSturIntervalNumber,
       "cSdslSturIntervalValidData": cSdslSturIntervalValidData,
       "cSdslSturIntervalLOSs": cSdslSturIntervalLOSs,
       "cSdslSturIntervalLOSQs": cSdslSturIntervalLOSQs,
       "cSdslSturIntervalCVs": cSdslSturIntervalCVs,
       "cSdslSturIntervalESs": cSdslSturIntervalESs,
       "cSdslSturIntervalSESs": cSdslSturIntervalSESs,
       "cSdslSturIntervalUASs": cSdslSturIntervalUASs,
       "cSdslLineConfProfileTable": cSdslLineConfProfileTable,
       "cSdslLineConfProfileEntry": cSdslLineConfProfileEntry,
       "cSdslLineMaxRate": cSdslLineMaxRate,
       "cSdslLineFramingMode": cSdslLineFramingMode,
       "cSdslStucTargetSnrMgn": cSdslStucTargetSnrMgn,
       "cSdslStucMaxSnrMgn": cSdslStucMaxSnrMgn,
       "cSdslStucMinSnrMgn": cSdslStucMinSnrMgn,
       "cSdslStucOutputPwr": cSdslStucOutputPwr,
       "cSdslShdslLineMaxRate": cSdslShdslLineMaxRate,
       "cSdslStucPsdMaskType": cSdslStucPsdMaskType,
       "cSdslStucAnnex": cSdslStucAnnex,
       "cSdslLineEquipmentType": cSdslLineEquipmentType,
       "cSdslLineAutoRateEnable": cSdslLineAutoRateEnable,
       "cSdslStucThresholdSnrMgn": cSdslStucThresholdSnrMgn,
       "cSdslSturAnnex": cSdslSturAnnex,
       "cSdslLineAlarmConfProfileTable": cSdslLineAlarmConfProfileTable,
       "cSdslLineAlarmConfProfileEntry": cSdslLineAlarmConfProfileEntry,
       "cSdslStucThreshMinRate": cSdslStucThreshMinRate,
       "cSdslStucThreshMinSnrMgn": cSdslStucThreshMinSnrMgn,
       "ciscoSdslLineMIBNotificationsPrefix": ciscoSdslLineMIBNotificationsPrefix,
       "ciscoSdslLineMIBNotifications": ciscoSdslLineMIBNotifications,
       "ciscoSdslLineMIBConformance": ciscoSdslLineMIBConformance,
       "ciscoSdslLineMIBCompliances": ciscoSdslLineMIBCompliances,
       "ciscoSdslLineMIBStucCompliance": ciscoSdslLineMIBStucCompliance,
       "ciscoSdslLineMIBSturCompliance": ciscoSdslLineMIBSturCompliance,
       "ciscoSdslLineMIBStucComplianceRev1": ciscoSdslLineMIBStucComplianceRev1,
       "ciscoSdslLineMIBSturComplianceRev1": ciscoSdslLineMIBSturComplianceRev1,
       "ciscoSdslLineMIBGroups": ciscoSdslLineMIBGroups,
       "cSdslStucBasicGroup": cSdslStucBasicGroup,
       "cSdslSturBasicGroup": cSdslSturBasicGroup,
       "cSdslSturGroup": cSdslSturGroup,
       "cSdslStucPMCounterGroup": cSdslStucPMCounterGroup,
       "cSdslStucPM15MinIntervalGroup": cSdslStucPM15MinIntervalGroup,
       "cSdslStucPM1DayIntervalGroup": cSdslStucPM1DayIntervalGroup,
       "cSdslSturPMCounterGroup": cSdslSturPMCounterGroup,
       "cSdslSturPM15MinIntervalGroup": cSdslSturPM15MinIntervalGroup,
       "cSdslSturPM1DayIntervalGroup": cSdslSturPM1DayIntervalGroup,
       "cSdslStucRateAdaptiveGroup": cSdslStucRateAdaptiveGroup,
       "cSdslStucAlarmConfProfileGroup": cSdslStucAlarmConfProfileGroup,
       "cSdslStucBasicGroupRev1": cSdslStucBasicGroupRev1,
       "cSdslSturBasicGroupRev1": cSdslSturBasicGroupRev1,
       "cSdslStucBasicGroupRev2": cSdslStucBasicGroupRev2,
       "cSdslSturBasicGroupRev2": cSdslSturBasicGroupRev2,
       "cSdslSturGroupRev1": cSdslSturGroupRev1}
)
