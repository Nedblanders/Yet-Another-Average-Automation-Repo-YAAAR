# SNMP MIB module (ADSL-LINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ADSL-LINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:16 2026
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
 RowStatus,
 TextualConvention,
 TruthValue,
 VariablePointer) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue",
    "VariablePointer")


# MODULE-IDENTITY

adslMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94)
)
if mibBuilder.loadTexts:
    adslMIB.setRevisions(
        ("1998-08-07 12:00",
         "1998-08-07 12:00",
         "1998-10-30 12:00",
         "1998-11-16 12:00",
         "1998-12-21 12:00")
    )
if mibBuilder.loadTexts:
    adslMIB.setLastUpdated("9811161200Z")
if mibBuilder.loadTexts:
    adslMIB.setOrganization("IETF ADSL MIB Working Group")
if mibBuilder.loadTexts:
    adslMIB.setContactInfo(" Gregory Bathrick AG Communication Systems 2500 W Utopia Rd. Phoenix, AZ 85027 USA Tel: +1 602-582-7679 Fax: +1 602-582-7697 E-mail: bathricg@agcs.com Faye Ly Copper Mountain Networks Norcal Office 2470 Embarcadero Way Palo Alto, CA 94303 Tel: +1 650-858-8500 Fax: +1 650-858-8085 E-Mail: faye@norcal.coppermountain.com John Burgess Predictive Systems, Inc. 25A Vreeland Rd. Florham Park, NJ 07932 USA Tel: +1 973-301-5610 Fax: +1 973-301-5699 E-mail: jtburgess@predictive.com IETF ADSL MIB Working Group (adsl@xlist.agcs.com) ")
if mibBuilder.loadTexts:
    adslMIB.setDescription("The MIB module defining objects for the management of a pair of ADSL modems at each end of the ADSL line. Each such line has an entry in an ifTable which may include multiple modem lines. An agent may reside at either end of the ADSL line however the MIB is designed to require no management communication between them beyond that inherent in the low-level ADSL line protocol. The agent may monitor and control this protocol for its needs. ADSL lines may support optional Fast or Interleaved channels. If these are supported, additional entries corresponding to the supported channels must be created in the ifTable. Thus an ADSL line that supports both channels will have three entries in the ifTable, one for each physical, fast, and interleaved, whose ifType values are equal to adsl(94), fast(125), and interleaved(124), respectively. The ifStackTable is used to represent the relationship between the entries. Naming Conventions: Atuc -- (ATUC) modem at near (Central) end of line Atur -- (ATUR) modem at Remote end of line Curr -- Current Prev -- Previous Atn -- Attenuation ES -- Errored Second. LCS -- Line Code Specific Lof -- Loss of Frame Lol -- Loss of Link Los -- Loss of Signal Lpr -- Loss of Power xxxs-- interval of Seconds in which xxx occurs (e.g., xxx=Lof, Los, Lpr) Max -- Maximum Mgn -- Margin Min -- Minimum Psd -- Power Spectral Density Snr -- Signal to Noise Ratio Tx -- Transmit Blks-- Blocks, a data unit, see adslAtuXChanCrcBlockLength ")


# Types definitions


# TEXTUAL-CONVENTIONS



class AdslLineProfileName(SnmpAdminString):
    status = "current"
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )

    if mibBuilder.loadTexts:
        description = "This data type is used to uniquely identify a row in an ADSL Line Profile Table."


# MIB Managed Objects in the order of their OIDs

_AdslLineMib_ObjectIdentity = ObjectIdentity
adslLineMib = _AdslLineMib_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1)
)
_AdslMibObjects_ObjectIdentity = ObjectIdentity
adslMibObjects = _AdslMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1)
)
_AdslLineTable_Object = MibTable
adslLineTable = _AdslLineTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 1)
)
if mibBuilder.loadTexts:
    adslLineTable.setStatus("current")
if mibBuilder.loadTexts:
    adslLineTable.setDescription("This table includes common attributes describing both ends of the line. It is required for all ADSL physical interfaces. ADSL physical interfaces are those ifEntries where ifType is equal to adsl(94).")
_AdslLineEntry_Object = MibTableRow
adslLineEntry = _AdslLineEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 1, 1)
)
adslLineEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslLineEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslLineEntry.setDescription("An entry in adslLineTable.")


class _AdslLineCoding_Type(Integer32):
    """Custom type adslLineCoding based on Integer32"""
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
        *(("other", 1),
          ("dmt", 2),
          ("cap", 3),
          ("qam", 4))
    )


_AdslLineCoding_Type.__name__ = "Integer32"
_AdslLineCoding_Object = MibTableColumn
adslLineCoding = _AdslLineCoding_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 1, 1, 1),
    _AdslLineCoding_Type()
)
adslLineCoding.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslLineCoding.setStatus("current")
if mibBuilder.loadTexts:
    adslLineCoding.setDescription("Specifies the ADSL coding type used on this line. Other types may be added in the future.")


class _AdslLineType_Type(Integer32):
    """Custom type adslLineType based on Integer32"""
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
        *(("noChannel", 1),
          ("fastOnly", 2),
          ("interleavedOnly", 3),
          ("fastOrInterleaved", 4),
          ("fastAndInterleaved", 5))
    )


_AdslLineType_Type.__name__ = "Integer32"
_AdslLineType_Object = MibTableColumn
adslLineType = _AdslLineType_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 1, 1, 2),
    _AdslLineType_Type()
)
adslLineType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslLineType.setStatus("current")
if mibBuilder.loadTexts:
    adslLineType.setDescription("Defines the type of ADSL physical line entity that exists, by defining whether and how the line is channelized. If the line is channelized, the value will be other than noChannel(1). This object defines which channel type(s) are supported. In the case that the line is channelized, the manager can use the ifStackTable to determine the ifIndex for the associated channel(s).")
_AdslLineSpecific_Type = VariablePointer
_AdslLineSpecific_Object = MibTableColumn
adslLineSpecific = _AdslLineSpecific_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 1, 1, 3),
    _AdslLineSpecific_Type()
)
adslLineSpecific.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslLineSpecific.setStatus("current")
if mibBuilder.loadTexts:
    adslLineSpecific.setDescription("OID instance in vendor-specific MIB. The Instance may be used to determine shelf/slot/port of the ATUC interface in a DSLAM.")
_AdslLineConfProfile_Type = AdslLineProfileName
_AdslLineConfProfile_Object = MibTableColumn
adslLineConfProfile = _AdslLineConfProfile_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 1, 1, 4),
    _AdslLineConfProfile_Type()
)
adslLineConfProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    adslLineConfProfile.setStatus("current")
if mibBuilder.loadTexts:
    adslLineConfProfile.setDescription("The value of this object identifies the row in the ADSL Line Configuration Profile Table, (adslLineConfProfileTable), which applies for this ADSL line, and channels if applicable. For `dynamic' mode, in the case which the configuration profile has not been set, the value will be set to `DEFVAL'. If the implementator of this MIB has chosen not to implement `dynamic assignment' of profiles, this object's MIN-ACCESS is read-only.")
_AdslLineAlarmConfProfile_Type = AdslLineProfileName
_AdslLineAlarmConfProfile_Object = MibTableColumn
adslLineAlarmConfProfile = _AdslLineAlarmConfProfile_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 1, 1, 5),
    _AdslLineAlarmConfProfile_Type()
)
adslLineAlarmConfProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    adslLineAlarmConfProfile.setStatus("current")
if mibBuilder.loadTexts:
    adslLineAlarmConfProfile.setDescription("The value of this object identifies the row in the ADSL Line Alarm Configuration Profile Table, (adslLineAlarmConfProfileTable), which applies to this ADSL line, and channels if applicable. For `dynamic' mode, in the case which the alarm profile has not been set, the value will be set to `DEFVAL'. If the implementator of this MIB has chosen not to implement `dynamic assignment' of profiles, this object's MIN-ACCESS is read-only.")
_AdslAtucPhysTable_Object = MibTable
adslAtucPhysTable = _AdslAtucPhysTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2)
)
if mibBuilder.loadTexts:
    adslAtucPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPhysTable.setDescription("This table provides one row for each ATUC. Each row contains the Physical Layer Parameters table for that ATUC. ADSL physical interfaces are those ifEntries where ifType is equal to adsl(94).")
_AdslAtucPhysEntry_Object = MibTableRow
adslAtucPhysEntry = _AdslAtucPhysEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2, 1)
)
adslAtucPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAtucPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPhysEntry.setDescription("An entry in the adslAtucPhysTable.")


class _AdslAtucInvSerialNumber_Type(OctetString):
    """Custom type adslAtucInvSerialNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_AdslAtucInvSerialNumber_Type.__name__ = "OctetString"
_AdslAtucInvSerialNumber_Object = MibTableColumn
adslAtucInvSerialNumber = _AdslAtucInvSerialNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2, 1, 1),
    _AdslAtucInvSerialNumber_Type()
)
adslAtucInvSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucInvSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucInvSerialNumber.setDescription("Vendor specific string that identifies the vendor equipment.")


class _AdslAtucInvVendorID_Type(OctetString):
    """Custom type adslAtucInvVendorID based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_AdslAtucInvVendorID_Type.__name__ = "OctetString"
_AdslAtucInvVendorID_Object = MibTableColumn
adslAtucInvVendorID = _AdslAtucInvVendorID_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2, 1, 2),
    _AdslAtucInvVendorID_Type()
)
adslAtucInvVendorID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucInvVendorID.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucInvVendorID.setDescription("The vendor ID assigned by T1E1.413 according to its Annex D.[10]")


class _AdslAtucInvVersionNumber_Type(OctetString):
    """Custom type adslAtucInvVersionNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_AdslAtucInvVersionNumber_Type.__name__ = "OctetString"
_AdslAtucInvVersionNumber_Object = MibTableColumn
adslAtucInvVersionNumber = _AdslAtucInvVersionNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2, 1, 3),
    _AdslAtucInvVersionNumber_Type()
)
adslAtucInvVersionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucInvVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucInvVersionNumber.setDescription("Vendor specific version number sent by this ATU as part of the initialization messages.")


class _AdslAtucCurrSnrMgn_Type(Gauge32):
    """Custom type adslAtucCurrSnrMgn based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAtucCurrSnrMgn_Type.__name__ = "Gauge32"
_AdslAtucCurrSnrMgn_Object = MibTableColumn
adslAtucCurrSnrMgn = _AdslAtucCurrSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2, 1, 4),
    _AdslAtucCurrSnrMgn_Type()
)
adslAtucCurrSnrMgn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucCurrSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucCurrSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAtucCurrSnrMgn.setDescription("Noise Margin as seen by this ATU with respect to its received signal in tenth dB.")


class _AdslAtucCurrAtn_Type(Gauge32):
    """Custom type adslAtucCurrAtn based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 630),
    )


_AdslAtucCurrAtn_Type.__name__ = "Gauge32"
_AdslAtucCurrAtn_Object = MibTableColumn
adslAtucCurrAtn = _AdslAtucCurrAtn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2, 1, 5),
    _AdslAtucCurrAtn_Type()
)
adslAtucCurrAtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucCurrAtn.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucCurrAtn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAtucCurrAtn.setDescription("Measured difference in the total power transmitted by the peer ATU and the total power received by this ATU. This value is determined in accordance with T1.413[10].")
_AdslAtucCurrStatus_Type = OctetString
_AdslAtucCurrStatus_Object = MibTableColumn
adslAtucCurrStatus = _AdslAtucCurrStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2, 1, 6),
    _AdslAtucCurrStatus_Type()
)
adslAtucCurrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucCurrStatus.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucCurrStatus.setDescription("Indicates current state of the ATUC line. This is a bit-map of possible conditions. The various bit positions are: 0 noDefect There no defects on the line 1 lossOfFraming ATUC failure due to not receiving valid frame. 2 lossOfSignal ATUC failure due to not receiving signal. 3 lossOfPower ATUC failure due to loss of power. Note: the Agent may still function. 4 lossOfSignalQuality Loss of Signal Quality is declared when the Noise Margin falls below the Minimum Noise Margin, or the bit-error-rate exceeds 10^-7. 5 lossOfLink ATUC failure due to inability to link with ATUR. 6 dataInitFailure ATUC failure during initialization due to bit errors corrupting startup exchange data. 7 configInitFailure ATUC failure during initialization due to peer ATU not able to support requested configuration 8 protocolInitFailure ATUC failure during initialization due to incompatible protocol used by the peer ATU. 9 noPeerAtuPresent ATUC failure during initialization due to no activation sequence detected from peer ATU. This is intended to supplement ifOperStatus.")


class _AdslAtucCurrOutputPwr_Type(Gauge32):
    """Custom type adslAtucCurrOutputPwr based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAtucCurrOutputPwr_Type.__name__ = "Gauge32"
_AdslAtucCurrOutputPwr_Object = MibTableColumn
adslAtucCurrOutputPwr = _AdslAtucCurrOutputPwr_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2, 1, 7),
    _AdslAtucCurrOutputPwr_Type()
)
adslAtucCurrOutputPwr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucCurrOutputPwr.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucCurrOutputPwr.setUnits("tenth dBm")
if mibBuilder.loadTexts:
    adslAtucCurrOutputPwr.setDescription("Measured total output power transmitted by this ATU. This is the measurement that was reported during the last activation sequence.")
_AdslAtucCurrAttainableRate_Type = Gauge32
_AdslAtucCurrAttainableRate_Object = MibTableColumn
adslAtucCurrAttainableRate = _AdslAtucCurrAttainableRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 2, 1, 8),
    _AdslAtucCurrAttainableRate_Type()
)
adslAtucCurrAttainableRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucCurrAttainableRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucCurrAttainableRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucCurrAttainableRate.setDescription("Indicates the maximum currently attainable data rate by the ATU. This value will be equal or greater than the current line rate.")
_AdslAturPhysTable_Object = MibTable
adslAturPhysTable = _AdslAturPhysTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3)
)
if mibBuilder.loadTexts:
    adslAturPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPhysTable.setDescription("This table provides one row for each ATUR Each row contains the Physical Layer Parameters table for that ATUR. ADSL physical interfaces are those ifEntries where ifType is equal to adsl(94).")
_AdslAturPhysEntry_Object = MibTableRow
adslAturPhysEntry = _AdslAturPhysEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3, 1)
)
adslAturPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAturPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPhysEntry.setDescription("An entry in the adslAturPhysTable.")


class _AdslAturInvSerialNumber_Type(OctetString):
    """Custom type adslAturInvSerialNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_AdslAturInvSerialNumber_Type.__name__ = "OctetString"
_AdslAturInvSerialNumber_Object = MibTableColumn
adslAturInvSerialNumber = _AdslAturInvSerialNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3, 1, 1),
    _AdslAturInvSerialNumber_Type()
)
adslAturInvSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturInvSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    adslAturInvSerialNumber.setDescription("Vendor specific string that identifies the vendor equipment.")


class _AdslAturInvVendorID_Type(OctetString):
    """Custom type adslAturInvVendorID based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_AdslAturInvVendorID_Type.__name__ = "OctetString"
_AdslAturInvVendorID_Object = MibTableColumn
adslAturInvVendorID = _AdslAturInvVendorID_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3, 1, 2),
    _AdslAturInvVendorID_Type()
)
adslAturInvVendorID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturInvVendorID.setStatus("current")
if mibBuilder.loadTexts:
    adslAturInvVendorID.setDescription("The vendor ID assigned by T1E1.413 according to its Annex D.")


class _AdslAturInvVersionNumber_Type(OctetString):
    """Custom type adslAturInvVersionNumber based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_AdslAturInvVersionNumber_Type.__name__ = "OctetString"
_AdslAturInvVersionNumber_Object = MibTableColumn
adslAturInvVersionNumber = _AdslAturInvVersionNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3, 1, 3),
    _AdslAturInvVersionNumber_Type()
)
adslAturInvVersionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturInvVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    adslAturInvVersionNumber.setDescription("Vendor specific version number sent by this ATU as part of the initialization messages.")


class _AdslAturCurrSnrMgn_Type(Gauge32):
    """Custom type adslAturCurrSnrMgn based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAturCurrSnrMgn_Type.__name__ = "Gauge32"
_AdslAturCurrSnrMgn_Object = MibTableColumn
adslAturCurrSnrMgn = _AdslAturCurrSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3, 1, 4),
    _AdslAturCurrSnrMgn_Type()
)
adslAturCurrSnrMgn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturCurrSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAturCurrSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAturCurrSnrMgn.setDescription("Noise Margin as seen by this ATU with respect to its received signal. This value is determined in accordance with T1.413 [10].")


class _AdslAturCurrAtn_Type(Gauge32):
    """Custom type adslAturCurrAtn based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 630),
    )


_AdslAturCurrAtn_Type.__name__ = "Gauge32"
_AdslAturCurrAtn_Object = MibTableColumn
adslAturCurrAtn = _AdslAturCurrAtn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3, 1, 5),
    _AdslAturCurrAtn_Type()
)
adslAturCurrAtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturCurrAtn.setStatus("current")
if mibBuilder.loadTexts:
    adslAturCurrAtn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAturCurrAtn.setDescription("Measured difference in the total power transmitted by the peer ATU and the total power received by this ATU. This value is determined in accordance with T1.413[10].")
_AdslAturCurrStatus_Type = OctetString
_AdslAturCurrStatus_Object = MibTableColumn
adslAturCurrStatus = _AdslAturCurrStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3, 1, 6),
    _AdslAturCurrStatus_Type()
)
adslAturCurrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturCurrStatus.setStatus("current")
if mibBuilder.loadTexts:
    adslAturCurrStatus.setDescription("Indicates current state of the ATUR line. This is a bit-map of possible conditions. Due to the isolation of the ATUR when line problems occur, many state conditions like loss of power, loss of quality signal, and initialization errors, can not be determined. While trouble shooting ATUR, also use object, adslAtucCurrStatus. The various bit positions are: 0 noDefect There no defects on the line 1 lossOfFraming ATUR failure due to not receiving valid frame 2 lossOfSignal ATUR failure due to not receiving signal 3 lossOfPower ATUR failure due to loss of power 4 lossOfSignalQuality Loss of Signal Quality is declared when the Noise Margin falls below the Minimum Noise Margin, or the bit-error-rate exceeds 10^-7. This is intended to supplement ifOperStatus.")


class _AdslAturCurrOutputPwr_Type(Gauge32):
    """Custom type adslAturCurrOutputPwr based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAturCurrOutputPwr_Type.__name__ = "Gauge32"
_AdslAturCurrOutputPwr_Object = MibTableColumn
adslAturCurrOutputPwr = _AdslAturCurrOutputPwr_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3, 1, 7),
    _AdslAturCurrOutputPwr_Type()
)
adslAturCurrOutputPwr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturCurrOutputPwr.setStatus("current")
if mibBuilder.loadTexts:
    adslAturCurrOutputPwr.setUnits("tenth dBm")
if mibBuilder.loadTexts:
    adslAturCurrOutputPwr.setDescription("Measured total output power transmitted by this ATU. This is the measurement that was reported during the last activation sequence.")
_AdslAturCurrAttainableRate_Type = Gauge32
_AdslAturCurrAttainableRate_Object = MibTableColumn
adslAturCurrAttainableRate = _AdslAturCurrAttainableRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 3, 1, 8),
    _AdslAturCurrAttainableRate_Type()
)
adslAturCurrAttainableRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturCurrAttainableRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAturCurrAttainableRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturCurrAttainableRate.setDescription("Indicates the maximum currently attainable data rate by the ATU. This value will be equal or greater than the current line rate.")
_AdslAtucChanTable_Object = MibTable
adslAtucChanTable = _AdslAtucChanTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 4)
)
if mibBuilder.loadTexts:
    adslAtucChanTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanTable.setDescription("This table provides one row for each ATUC channel. ADSL channel interfaces are those ifEntries where ifType is equal to adslInterleave(124) or adslFast(125).")
_AdslAtucChanEntry_Object = MibTableRow
adslAtucChanEntry = _AdslAtucChanEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 4, 1)
)
adslAtucChanEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAtucChanEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanEntry.setDescription("An entry in the adslAtucChanTable.")
_AdslAtucChanInterleaveDelay_Type = Gauge32
_AdslAtucChanInterleaveDelay_Object = MibTableColumn
adslAtucChanInterleaveDelay = _AdslAtucChanInterleaveDelay_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 4, 1, 1),
    _AdslAtucChanInterleaveDelay_Type()
)
adslAtucChanInterleaveDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanInterleaveDelay.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanInterleaveDelay.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    adslAtucChanInterleaveDelay.setDescription("Interleave Delay for this channel. Interleave delay applies only to the interleave channel and defines the mapping (relative spacing) between subsequent input bytes at the interleaver input and their placement in the bit stream at the interleaver output. Larger numbers provide greater separation between consecutive input bytes in the output bit stream allowing for improved impulse noise immunity at the expense of payload latency. In the case where the ifType is Fast(125), use noSuchObject.")
_AdslAtucChanCurrTxRate_Type = Gauge32
_AdslAtucChanCurrTxRate_Object = MibTableColumn
adslAtucChanCurrTxRate = _AdslAtucChanCurrTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 4, 1, 2),
    _AdslAtucChanCurrTxRate_Type()
)
adslAtucChanCurrTxRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanCurrTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanCurrTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucChanCurrTxRate.setDescription("Actual transmit rate on this channel.")
_AdslAtucChanPrevTxRate_Type = Gauge32
_AdslAtucChanPrevTxRate_Object = MibTableColumn
adslAtucChanPrevTxRate = _AdslAtucChanPrevTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 4, 1, 3),
    _AdslAtucChanPrevTxRate_Type()
)
adslAtucChanPrevTxRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPrevTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPrevTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucChanPrevTxRate.setDescription("The rate at the time of the last adslAtucRateChangeTrap event. It is also set at initialization to prevent a trap being sent. Rate changes less than adslAtucThresh(*)RateDown or less than adslAtucThresh(*)RateUp will not cause a trap or cause this object to change. (*) == Fast or Interleave. See AdslLineAlarmConfProfileEntry.")
_AdslAtucChanCrcBlockLength_Type = Gauge32
_AdslAtucChanCrcBlockLength_Object = MibTableColumn
adslAtucChanCrcBlockLength = _AdslAtucChanCrcBlockLength_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 4, 1, 4),
    _AdslAtucChanCrcBlockLength_Type()
)
adslAtucChanCrcBlockLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanCrcBlockLength.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanCrcBlockLength.setUnits("byte")
if mibBuilder.loadTexts:
    adslAtucChanCrcBlockLength.setDescription("Indicates the length of the channel data-block on which the CRC operates. Refer to Line Code Specific MIBs, [11] and [12] for more information.")
_AdslAturChanTable_Object = MibTable
adslAturChanTable = _AdslAturChanTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 5)
)
if mibBuilder.loadTexts:
    adslAturChanTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanTable.setDescription("This table provides one row for each ATUR channel. ADSL channel interfaces are those ifEntries where ifType is equal to adslInterleave(124) or adslFast(125).")
_AdslAturChanEntry_Object = MibTableRow
adslAturChanEntry = _AdslAturChanEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 5, 1)
)
adslAturChanEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAturChanEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanEntry.setDescription("An entry in the adslAturChanTable.")
_AdslAturChanInterleaveDelay_Type = Gauge32
_AdslAturChanInterleaveDelay_Object = MibTableColumn
adslAturChanInterleaveDelay = _AdslAturChanInterleaveDelay_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 5, 1, 1),
    _AdslAturChanInterleaveDelay_Type()
)
adslAturChanInterleaveDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanInterleaveDelay.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanInterleaveDelay.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    adslAturChanInterleaveDelay.setDescription("Interleave Delay for this channel. Interleave delay applies only to the interleave channel and defines the mapping (relative spacing) between subsequent input bytes at the interleaver input and their placement in the bit stream at the interleaver output. Larger numbers provide greater separation between consecutive input bytes in the output bit stream allowing for improved impulse noise immunity at the expense of payload latency. In the case where the ifType is Fast(125), use noSuchObject.")
_AdslAturChanCurrTxRate_Type = Gauge32
_AdslAturChanCurrTxRate_Object = MibTableColumn
adslAturChanCurrTxRate = _AdslAturChanCurrTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 5, 1, 2),
    _AdslAturChanCurrTxRate_Type()
)
adslAturChanCurrTxRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanCurrTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanCurrTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturChanCurrTxRate.setDescription("Actual transmit rate on this channel.")
_AdslAturChanPrevTxRate_Type = Gauge32
_AdslAturChanPrevTxRate_Object = MibTableColumn
adslAturChanPrevTxRate = _AdslAturChanPrevTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 5, 1, 3),
    _AdslAturChanPrevTxRate_Type()
)
adslAturChanPrevTxRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPrevTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPrevTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturChanPrevTxRate.setDescription("The rate at the time of the last adslAturRateChangeTrap event. It is also set at initialization to prevent a trap being sent. Rate changes less than adslAturThresh(*)RateDown or less than adslAturThresh(*)RateUp will not cause a trap or cause this object to change. (*) == Fast or Interleave. See AdslLineAlarmConfProfileEntry.")
_AdslAturChanCrcBlockLength_Type = Gauge32
_AdslAturChanCrcBlockLength_Object = MibTableColumn
adslAturChanCrcBlockLength = _AdslAturChanCrcBlockLength_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 5, 1, 4),
    _AdslAturChanCrcBlockLength_Type()
)
adslAturChanCrcBlockLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanCrcBlockLength.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanCrcBlockLength.setDescription("Indicates the length of the channel data-block on which the CRC operates. Refer to Line Code Specific MIBs, [11] and [12] for more information.")
_AdslAtucPerfDataTable_Object = MibTable
adslAtucPerfDataTable = _AdslAtucPerfDataTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6)
)
if mibBuilder.loadTexts:
    adslAtucPerfDataTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfDataTable.setDescription("This table provides one row for each ATUC. ADSL physical interfaces are those ifEntries where ifType is equal to adsl(94).")
_AdslAtucPerfDataEntry_Object = MibTableRow
adslAtucPerfDataEntry = _AdslAtucPerfDataEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1)
)
adslAtucPerfDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAtucPerfDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfDataEntry.setDescription("An entry in adslAtucPerfDataTable.")
_AdslAtucPerfLofs_Type = Counter32
_AdslAtucPerfLofs_Object = MibTableColumn
adslAtucPerfLofs = _AdslAtucPerfLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 1),
    _AdslAtucPerfLofs_Type()
)
adslAtucPerfLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfLofs.setDescription("Count of the number of Loss of Framing failures since agent reset.")
_AdslAtucPerfLoss_Type = Counter32
_AdslAtucPerfLoss_Object = MibTableColumn
adslAtucPerfLoss = _AdslAtucPerfLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 2),
    _AdslAtucPerfLoss_Type()
)
adslAtucPerfLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfLoss.setDescription("Count of the number of Loss of Signal failures since agent reset.")
_AdslAtucPerfLols_Type = Counter32
_AdslAtucPerfLols_Object = MibTableColumn
adslAtucPerfLols = _AdslAtucPerfLols_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 3),
    _AdslAtucPerfLols_Type()
)
adslAtucPerfLols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfLols.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfLols.setDescription("Count of the number of Loss of Link failures since agent reset.")
_AdslAtucPerfLprs_Type = Counter32
_AdslAtucPerfLprs_Object = MibTableColumn
adslAtucPerfLprs = _AdslAtucPerfLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 4),
    _AdslAtucPerfLprs_Type()
)
adslAtucPerfLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfLprs.setDescription("Count of the number of Loss of Power failures since agent reset.")
_AdslAtucPerfESs_Type = Counter32
_AdslAtucPerfESs_Object = MibTableColumn
adslAtucPerfESs = _AdslAtucPerfESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 5),
    _AdslAtucPerfESs_Type()
)
adslAtucPerfESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfESs.setDescription("Count of the number of Errored Seconds since agent reset. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")
_AdslAtucPerfInits_Type = Counter32
_AdslAtucPerfInits_Object = MibTableColumn
adslAtucPerfInits = _AdslAtucPerfInits_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 6),
    _AdslAtucPerfInits_Type()
)
adslAtucPerfInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfInits.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfInits.setDescription("Count of the line initialization attempts since agent reset. Includes both successful and failed attempts.")


class _AdslAtucPerfValidIntervals_Type(Integer32):
    """Custom type adslAtucPerfValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_AdslAtucPerfValidIntervals_Type.__name__ = "Integer32"
_AdslAtucPerfValidIntervals_Object = MibTableColumn
adslAtucPerfValidIntervals = _AdslAtucPerfValidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 7),
    _AdslAtucPerfValidIntervals_Type()
)
adslAtucPerfValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfValidIntervals.setDescription("Number of previous 15-minute intervals in the adslAtucInterval Table for which valid data has been stored. This value will be equal to the maximum # of intervals that are kept (n) unless the device was brought online within the last (nx15) minutes. In the case where the agent is a proxy, it is possible that some intervals are unavailable. In this case, this interval is the maximum interval for which valid data is available.")


class _AdslAtucPerfInvalidIntervals_Type(Integer32):
    """Custom type adslAtucPerfInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_AdslAtucPerfInvalidIntervals_Type.__name__ = "Integer32"
_AdslAtucPerfInvalidIntervals_Object = MibTableColumn
adslAtucPerfInvalidIntervals = _AdslAtucPerfInvalidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 8),
    _AdslAtucPerfInvalidIntervals_Type()
)
adslAtucPerfInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfInvalidIntervals.setDescription("The number of 15 minute intervals in which no valid data is available.")
_AdslAtucPerfCurr15MinTimeElapsed_Type = PerfCurrentCount
_AdslAtucPerfCurr15MinTimeElapsed_Object = MibTableColumn
adslAtucPerfCurr15MinTimeElapsed = _AdslAtucPerfCurr15MinTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 9),
    _AdslAtucPerfCurr15MinTimeElapsed_Type()
)
adslAtucPerfCurr15MinTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinTimeElapsed.setDescription("Total elapsed seconds in this interval. A full interval is 900 seconds.")
_AdslAtucPerfCurr15MinLofs_Type = PerfCurrentCount
_AdslAtucPerfCurr15MinLofs_Object = MibTableColumn
adslAtucPerfCurr15MinLofs = _AdslAtucPerfCurr15MinLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 10),
    _AdslAtucPerfCurr15MinLofs_Type()
)
adslAtucPerfCurr15MinLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLofs.setDescription("Count of seconds in the current 15 minute interval when there was Loss of Framing.")
_AdslAtucPerfCurr15MinLoss_Type = PerfCurrentCount
_AdslAtucPerfCurr15MinLoss_Object = MibTableColumn
adslAtucPerfCurr15MinLoss = _AdslAtucPerfCurr15MinLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 11),
    _AdslAtucPerfCurr15MinLoss_Type()
)
adslAtucPerfCurr15MinLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLoss.setDescription("Count of seconds in the current 15 minute interval when there was Loss of Signal.")
_AdslAtucPerfCurr15MinLols_Type = PerfCurrentCount
_AdslAtucPerfCurr15MinLols_Object = MibTableColumn
adslAtucPerfCurr15MinLols = _AdslAtucPerfCurr15MinLols_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 12),
    _AdslAtucPerfCurr15MinLols_Type()
)
adslAtucPerfCurr15MinLols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLols.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLols.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLols.setDescription("Count of seconds in the current 15 minute interval when there was Loss of Link.")
_AdslAtucPerfCurr15MinLprs_Type = PerfCurrentCount
_AdslAtucPerfCurr15MinLprs_Object = MibTableColumn
adslAtucPerfCurr15MinLprs = _AdslAtucPerfCurr15MinLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 13),
    _AdslAtucPerfCurr15MinLprs_Type()
)
adslAtucPerfCurr15MinLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinLprs.setDescription("Count of seconds in the current 15 minute interval when there was Loss of Power.")
_AdslAtucPerfCurr15MinESs_Type = PerfCurrentCount
_AdslAtucPerfCurr15MinESs_Object = MibTableColumn
adslAtucPerfCurr15MinESs = _AdslAtucPerfCurr15MinESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 14),
    _AdslAtucPerfCurr15MinESs_Type()
)
adslAtucPerfCurr15MinESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinESs.setDescription("Count of Errored Seconds in the current 15 minute interval. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")
_AdslAtucPerfCurr15MinInits_Type = PerfCurrentCount
_AdslAtucPerfCurr15MinInits_Object = MibTableColumn
adslAtucPerfCurr15MinInits = _AdslAtucPerfCurr15MinInits_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 15),
    _AdslAtucPerfCurr15MinInits_Type()
)
adslAtucPerfCurr15MinInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinInits.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr15MinInits.setDescription("Count of the line initialization attempts in the current 15 minute interval. Includes both successful and failed attempts.")


class _AdslAtucPerfCurr1DayTimeElapsed_Type(Integer32):
    """Custom type adslAtucPerfCurr1DayTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86399),
    )


_AdslAtucPerfCurr1DayTimeElapsed_Type.__name__ = "Integer32"
_AdslAtucPerfCurr1DayTimeElapsed_Object = MibTableColumn
adslAtucPerfCurr1DayTimeElapsed = _AdslAtucPerfCurr1DayTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 16),
    _AdslAtucPerfCurr1DayTimeElapsed_Type()
)
adslAtucPerfCurr1DayTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayTimeElapsed.setDescription("Number of seconds that have elapsed since the beginning of the current 1-day interval.")
_AdslAtucPerfCurr1DayLofs_Type = Gauge32
_AdslAtucPerfCurr1DayLofs_Object = MibTableColumn
adslAtucPerfCurr1DayLofs = _AdslAtucPerfCurr1DayLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 17),
    _AdslAtucPerfCurr1DayLofs_Type()
)
adslAtucPerfCurr1DayLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLofs.setDescription("Count of the number of seconds when there was Loss of Framing during the current day as measured by adslAtucPerfCurr1DayTimeElapsed.")
_AdslAtucPerfCurr1DayLoss_Type = Gauge32
_AdslAtucPerfCurr1DayLoss_Object = MibTableColumn
adslAtucPerfCurr1DayLoss = _AdslAtucPerfCurr1DayLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 18),
    _AdslAtucPerfCurr1DayLoss_Type()
)
adslAtucPerfCurr1DayLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLoss.setDescription("Count of the number of seconds when there was Loss of Signal during the current day as measured by adslAtucPerfCurr1DayTimeElapsed.")
_AdslAtucPerfCurr1DayLols_Type = Gauge32
_AdslAtucPerfCurr1DayLols_Object = MibTableColumn
adslAtucPerfCurr1DayLols = _AdslAtucPerfCurr1DayLols_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 19),
    _AdslAtucPerfCurr1DayLols_Type()
)
adslAtucPerfCurr1DayLols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLols.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLols.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLols.setDescription("Count of the number of seconds when there was Loss of Link during the current day as measured by adslAtucPerfCurr1DayTimeElapsed.")
_AdslAtucPerfCurr1DayLprs_Type = Gauge32
_AdslAtucPerfCurr1DayLprs_Object = MibTableColumn
adslAtucPerfCurr1DayLprs = _AdslAtucPerfCurr1DayLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 20),
    _AdslAtucPerfCurr1DayLprs_Type()
)
adslAtucPerfCurr1DayLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayLprs.setDescription("Count of the number of seconds when there was Loss of Power during the current day as measured by adslAtucPerfCurr1DayTimeElapsed.")
_AdslAtucPerfCurr1DayESs_Type = Gauge32
_AdslAtucPerfCurr1DayESs_Object = MibTableColumn
adslAtucPerfCurr1DayESs = _AdslAtucPerfCurr1DayESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 21),
    _AdslAtucPerfCurr1DayESs_Type()
)
adslAtucPerfCurr1DayESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayESs.setDescription("Count of Errored Seconds during the current day as measured by adslAtucPerfCurr1DayTimeElapsed. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")
_AdslAtucPerfCurr1DayInits_Type = Gauge32
_AdslAtucPerfCurr1DayInits_Object = MibTableColumn
adslAtucPerfCurr1DayInits = _AdslAtucPerfCurr1DayInits_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 22),
    _AdslAtucPerfCurr1DayInits_Type()
)
adslAtucPerfCurr1DayInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayInits.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfCurr1DayInits.setDescription("Count of the line initialization attempts in the day as measured by adslAtucPerfCurr1DayTimeElapsed. Includes both successful and failed attempts.")


class _AdslAtucPerfPrev1DayMoniSecs_Type(Integer32):
    """Custom type adslAtucPerfPrev1DayMoniSecs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_AdslAtucPerfPrev1DayMoniSecs_Type.__name__ = "Integer32"
_AdslAtucPerfPrev1DayMoniSecs_Object = MibTableColumn
adslAtucPerfPrev1DayMoniSecs = _AdslAtucPerfPrev1DayMoniSecs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 23),
    _AdslAtucPerfPrev1DayMoniSecs_Type()
)
adslAtucPerfPrev1DayMoniSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayMoniSecs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayMoniSecs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayMoniSecs.setDescription("The time in the previous 1-day interval over which the performance monitoring information is actually counted. This value will normally be the same as the total interval duration except in a situation where performance monitoring data can not be collected for any reason. Typically Elapsed 1-day time will be copied into Monitored Seconds when the 1-day roll-over occurs.")
_AdslAtucPerfPrev1DayLofs_Type = Gauge32
_AdslAtucPerfPrev1DayLofs_Object = MibTableColumn
adslAtucPerfPrev1DayLofs = _AdslAtucPerfPrev1DayLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 24),
    _AdslAtucPerfPrev1DayLofs_Type()
)
adslAtucPerfPrev1DayLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLofs.setDescription("Count of seconds in the interval when there was Loss of Framing within the most recent previous 1-day period.")
_AdslAtucPerfPrev1DayLoss_Type = Gauge32
_AdslAtucPerfPrev1DayLoss_Object = MibTableColumn
adslAtucPerfPrev1DayLoss = _AdslAtucPerfPrev1DayLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 25),
    _AdslAtucPerfPrev1DayLoss_Type()
)
adslAtucPerfPrev1DayLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLoss.setDescription("Count of seconds in the interval when there was Loss of Signal within the most recent previous 1-day period.")
_AdslAtucPerfPrev1DayLols_Type = Gauge32
_AdslAtucPerfPrev1DayLols_Object = MibTableColumn
adslAtucPerfPrev1DayLols = _AdslAtucPerfPrev1DayLols_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 26),
    _AdslAtucPerfPrev1DayLols_Type()
)
adslAtucPerfPrev1DayLols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLols.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLols.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLols.setDescription("Count of seconds in the interval when there was Loss of Link within the most recent previous 1-day period.")
_AdslAtucPerfPrev1DayLprs_Type = Gauge32
_AdslAtucPerfPrev1DayLprs_Object = MibTableColumn
adslAtucPerfPrev1DayLprs = _AdslAtucPerfPrev1DayLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 27),
    _AdslAtucPerfPrev1DayLprs_Type()
)
adslAtucPerfPrev1DayLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayLprs.setDescription("Count of seconds in the interval when there was Loss of Power within the most recent previous 1-day period.")
_AdslAtucPerfPrev1DayESs_Type = Gauge32
_AdslAtucPerfPrev1DayESs_Object = MibTableColumn
adslAtucPerfPrev1DayESs = _AdslAtucPerfPrev1DayESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 28),
    _AdslAtucPerfPrev1DayESs_Type()
)
adslAtucPerfPrev1DayESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayESs.setDescription("Count of Errored Seconds within the most recent previous 1-day period. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")
_AdslAtucPerfPrev1DayInits_Type = Gauge32
_AdslAtucPerfPrev1DayInits_Object = MibTableColumn
adslAtucPerfPrev1DayInits = _AdslAtucPerfPrev1DayInits_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 6, 1, 29),
    _AdslAtucPerfPrev1DayInits_Type()
)
adslAtucPerfPrev1DayInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayInits.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPerfPrev1DayInits.setDescription("Count of the line initialization attempts in the most recent previous 1-day period. Includes both successful and failed attempts.")
_AdslAturPerfDataTable_Object = MibTable
adslAturPerfDataTable = _AdslAturPerfDataTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7)
)
if mibBuilder.loadTexts:
    adslAturPerfDataTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfDataTable.setDescription("This table provides one row for each ATUR. ADSL physical interfaces are those ifEntries where ifType is equal to adsl(94).")
_AdslAturPerfDataEntry_Object = MibTableRow
adslAturPerfDataEntry = _AdslAturPerfDataEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1)
)
adslAturPerfDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAturPerfDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfDataEntry.setDescription("An entry in adslAturPerfDataTable.")
_AdslAturPerfLofs_Type = Counter32
_AdslAturPerfLofs_Object = MibTableColumn
adslAturPerfLofs = _AdslAturPerfLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 1),
    _AdslAturPerfLofs_Type()
)
adslAturPerfLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfLofs.setDescription("Count of the number of Loss of Framing failures since agent reset.")
_AdslAturPerfLoss_Type = Counter32
_AdslAturPerfLoss_Object = MibTableColumn
adslAturPerfLoss = _AdslAturPerfLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 2),
    _AdslAturPerfLoss_Type()
)
adslAturPerfLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfLoss.setDescription("Count of the number of Loss of Signal failures since agent reset.")
_AdslAturPerfLprs_Type = Counter32
_AdslAturPerfLprs_Object = MibTableColumn
adslAturPerfLprs = _AdslAturPerfLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 3),
    _AdslAturPerfLprs_Type()
)
adslAturPerfLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfLprs.setDescription("Count of the number of Loss of Power failures since agent reset.")
_AdslAturPerfESs_Type = Counter32
_AdslAturPerfESs_Object = MibTableColumn
adslAturPerfESs = _AdslAturPerfESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 4),
    _AdslAturPerfESs_Type()
)
adslAturPerfESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfESs.setDescription("Count of the number of Errored Seconds since agent reset. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")


class _AdslAturPerfValidIntervals_Type(Integer32):
    """Custom type adslAturPerfValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_AdslAturPerfValidIntervals_Type.__name__ = "Integer32"
_AdslAturPerfValidIntervals_Object = MibTableColumn
adslAturPerfValidIntervals = _AdslAturPerfValidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 5),
    _AdslAturPerfValidIntervals_Type()
)
adslAturPerfValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfValidIntervals.setDescription("Number of previous 15-minute intervals in the adslAturInterval Table for which valid data has been stored. This value will be equal to the maximum # of intervals that are kept (n) unless the device was brought online within the last (nx15) min. In the case where the agent is a proxy, it is possible that some intervals are unavailable. In this case, this interval is the maximum interval for which valid data is available.")


class _AdslAturPerfInvalidIntervals_Type(Integer32):
    """Custom type adslAturPerfInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_AdslAturPerfInvalidIntervals_Type.__name__ = "Integer32"
_AdslAturPerfInvalidIntervals_Object = MibTableColumn
adslAturPerfInvalidIntervals = _AdslAturPerfInvalidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 6),
    _AdslAturPerfInvalidIntervals_Type()
)
adslAturPerfInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfInvalidIntervals.setDescription("The number of 15 minute intervals in which no valid data is available.")
_AdslAturPerfCurr15MinTimeElapsed_Type = PerfCurrentCount
_AdslAturPerfCurr15MinTimeElapsed_Object = MibTableColumn
adslAturPerfCurr15MinTimeElapsed = _AdslAturPerfCurr15MinTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 7),
    _AdslAturPerfCurr15MinTimeElapsed_Type()
)
adslAturPerfCurr15MinTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinTimeElapsed.setDescription("Total elapsed seconds in this interval. A full interval is 900 seconds.")
_AdslAturPerfCurr15MinLofs_Type = PerfCurrentCount
_AdslAturPerfCurr15MinLofs_Object = MibTableColumn
adslAturPerfCurr15MinLofs = _AdslAturPerfCurr15MinLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 8),
    _AdslAturPerfCurr15MinLofs_Type()
)
adslAturPerfCurr15MinLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinLofs.setDescription("Count of seconds in the current 15 minute interval when there was Loss of Framing.")
_AdslAturPerfCurr15MinLoss_Type = PerfCurrentCount
_AdslAturPerfCurr15MinLoss_Object = MibTableColumn
adslAturPerfCurr15MinLoss = _AdslAturPerfCurr15MinLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 9),
    _AdslAturPerfCurr15MinLoss_Type()
)
adslAturPerfCurr15MinLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinLoss.setDescription("Count of seconds in the current 15 minute interval when there was Loss of Signal.")
_AdslAturPerfCurr15MinLprs_Type = PerfCurrentCount
_AdslAturPerfCurr15MinLprs_Object = MibTableColumn
adslAturPerfCurr15MinLprs = _AdslAturPerfCurr15MinLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 10),
    _AdslAturPerfCurr15MinLprs_Type()
)
adslAturPerfCurr15MinLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinLprs.setDescription("Count of seconds in the current 15 minute interval when there was Loss of Power.")
_AdslAturPerfCurr15MinESs_Type = PerfCurrentCount
_AdslAturPerfCurr15MinESs_Object = MibTableColumn
adslAturPerfCurr15MinESs = _AdslAturPerfCurr15MinESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 11),
    _AdslAturPerfCurr15MinESs_Type()
)
adslAturPerfCurr15MinESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr15MinESs.setDescription("Count of Errored Seconds in the current 15 minute interval. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")


class _AdslAturPerfCurr1DayTimeElapsed_Type(Integer32):
    """Custom type adslAturPerfCurr1DayTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86399),
    )


_AdslAturPerfCurr1DayTimeElapsed_Type.__name__ = "Integer32"
_AdslAturPerfCurr1DayTimeElapsed_Object = MibTableColumn
adslAturPerfCurr1DayTimeElapsed = _AdslAturPerfCurr1DayTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 12),
    _AdslAturPerfCurr1DayTimeElapsed_Type()
)
adslAturPerfCurr1DayTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayTimeElapsed.setDescription("Number of seconds that have elapsed since the beginning of the current 1-day interval.")
_AdslAturPerfCurr1DayLofs_Type = Gauge32
_AdslAturPerfCurr1DayLofs_Object = MibTableColumn
adslAturPerfCurr1DayLofs = _AdslAturPerfCurr1DayLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 13),
    _AdslAturPerfCurr1DayLofs_Type()
)
adslAturPerfCurr1DayLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayLofs.setDescription("Count of the number of seconds when there was Loss of Framing during the current day as measured by adslAturPerfCurr1DayTimeElapsed.")
_AdslAturPerfCurr1DayLoss_Type = Gauge32
_AdslAturPerfCurr1DayLoss_Object = MibTableColumn
adslAturPerfCurr1DayLoss = _AdslAturPerfCurr1DayLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 14),
    _AdslAturPerfCurr1DayLoss_Type()
)
adslAturPerfCurr1DayLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayLoss.setDescription("Count of the number of seconds when there was Loss of Signal during the current day as measured by adslAturPerfCurr1DayTimeElapsed.")
_AdslAturPerfCurr1DayLprs_Type = Gauge32
_AdslAturPerfCurr1DayLprs_Object = MibTableColumn
adslAturPerfCurr1DayLprs = _AdslAturPerfCurr1DayLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 15),
    _AdslAturPerfCurr1DayLprs_Type()
)
adslAturPerfCurr1DayLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayLprs.setDescription("Count of the number of seconds when there was Loss of Power during the current day as measured by adslAturPerfCurr1DayTimeElapsed.")
_AdslAturPerfCurr1DayESs_Type = Gauge32
_AdslAturPerfCurr1DayESs_Object = MibTableColumn
adslAturPerfCurr1DayESs = _AdslAturPerfCurr1DayESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 16),
    _AdslAturPerfCurr1DayESs_Type()
)
adslAturPerfCurr1DayESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfCurr1DayESs.setDescription("Count of Errored Seconds during the current day as measured by adslAturPerfCurr1DayTimeElapsed. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")


class _AdslAturPerfPrev1DayMoniSecs_Type(Integer32):
    """Custom type adslAturPerfPrev1DayMoniSecs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_AdslAturPerfPrev1DayMoniSecs_Type.__name__ = "Integer32"
_AdslAturPerfPrev1DayMoniSecs_Object = MibTableColumn
adslAturPerfPrev1DayMoniSecs = _AdslAturPerfPrev1DayMoniSecs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 17),
    _AdslAturPerfPrev1DayMoniSecs_Type()
)
adslAturPerfPrev1DayMoniSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayMoniSecs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayMoniSecs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayMoniSecs.setDescription("The time in the previous 1-day interval over which the performance monitoring information is actually counted. This value will normally be the same as the total interval duration except in a situation where performance monitoring data can not be collected for any reason. Typically Elapsed 1-day time will be copied into Monitored Seconds when the 1-day roll-over occurs.")
_AdslAturPerfPrev1DayLofs_Type = Gauge32
_AdslAturPerfPrev1DayLofs_Object = MibTableColumn
adslAturPerfPrev1DayLofs = _AdslAturPerfPrev1DayLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 18),
    _AdslAturPerfPrev1DayLofs_Type()
)
adslAturPerfPrev1DayLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayLofs.setDescription("Count of seconds in the interval when there was Loss of Framing within the most recent previous 1-day period.")
_AdslAturPerfPrev1DayLoss_Type = Gauge32
_AdslAturPerfPrev1DayLoss_Object = MibTableColumn
adslAturPerfPrev1DayLoss = _AdslAturPerfPrev1DayLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 19),
    _AdslAturPerfPrev1DayLoss_Type()
)
adslAturPerfPrev1DayLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayLoss.setDescription("Count of seconds in the interval when there was Loss of Signal within the most recent previous 1-day period.")
_AdslAturPerfPrev1DayLprs_Type = Gauge32
_AdslAturPerfPrev1DayLprs_Object = MibTableColumn
adslAturPerfPrev1DayLprs = _AdslAturPerfPrev1DayLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 20),
    _AdslAturPerfPrev1DayLprs_Type()
)
adslAturPerfPrev1DayLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayLprs.setDescription("Count of seconds in the interval when there was Loss of Power within the most recent previous 1-day period.")
_AdslAturPerfPrev1DayESs_Type = Gauge32
_AdslAturPerfPrev1DayESs_Object = MibTableColumn
adslAturPerfPrev1DayESs = _AdslAturPerfPrev1DayESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 7, 1, 21),
    _AdslAturPerfPrev1DayESs_Type()
)
adslAturPerfPrev1DayESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturPerfPrev1DayESs.setDescription("Count of Errored Seconds within the most recent previous 1-day period. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")
_AdslAtucIntervalTable_Object = MibTable
adslAtucIntervalTable = _AdslAtucIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8)
)
if mibBuilder.loadTexts:
    adslAtucIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalTable.setDescription("This table provides one row for each ATUC performance data collection interval. ADSL physical interfaces are those ifEntries where ifType is equal to adsl(94).")
_AdslAtucIntervalEntry_Object = MibTableRow
adslAtucIntervalEntry = _AdslAtucIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8, 1)
)
adslAtucIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ADSL-LINE-MIB", "adslAtucIntervalNumber"),
)
if mibBuilder.loadTexts:
    adslAtucIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalEntry.setDescription("An entry in the adslAtucIntervalTable.")


class _AdslAtucIntervalNumber_Type(Integer32):
    """Custom type adslAtucIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_AdslAtucIntervalNumber_Type.__name__ = "Integer32"
_AdslAtucIntervalNumber_Object = MibTableColumn
adslAtucIntervalNumber = _AdslAtucIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8, 1, 1),
    _AdslAtucIntervalNumber_Type()
)
adslAtucIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    adslAtucIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalNumber.setDescription("Performance Data Interval number 1 is the the most recent previous interval; interval 96 is 24 hours ago. Intervals 2..96 are optional.")
_AdslAtucIntervalLofs_Type = PerfIntervalCount
_AdslAtucIntervalLofs_Object = MibTableColumn
adslAtucIntervalLofs = _AdslAtucIntervalLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8, 1, 2),
    _AdslAtucIntervalLofs_Type()
)
adslAtucIntervalLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucIntervalLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucIntervalLofs.setDescription("Count of seconds in the interval when there was Loss of Framing.")
_AdslAtucIntervalLoss_Type = PerfIntervalCount
_AdslAtucIntervalLoss_Object = MibTableColumn
adslAtucIntervalLoss = _AdslAtucIntervalLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8, 1, 3),
    _AdslAtucIntervalLoss_Type()
)
adslAtucIntervalLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucIntervalLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucIntervalLoss.setDescription("Count of seconds in the interval when there was Loss of Signal.")
_AdslAtucIntervalLols_Type = PerfIntervalCount
_AdslAtucIntervalLols_Object = MibTableColumn
adslAtucIntervalLols = _AdslAtucIntervalLols_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8, 1, 4),
    _AdslAtucIntervalLols_Type()
)
adslAtucIntervalLols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucIntervalLols.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalLols.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucIntervalLols.setDescription("Count of seconds in the interval when there was Loss of Link.")
_AdslAtucIntervalLprs_Type = PerfIntervalCount
_AdslAtucIntervalLprs_Object = MibTableColumn
adslAtucIntervalLprs = _AdslAtucIntervalLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8, 1, 5),
    _AdslAtucIntervalLprs_Type()
)
adslAtucIntervalLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucIntervalLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucIntervalLprs.setDescription("Count of seconds in the interval when there was Loss of Power.")
_AdslAtucIntervalESs_Type = PerfIntervalCount
_AdslAtucIntervalESs_Object = MibTableColumn
adslAtucIntervalESs = _AdslAtucIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8, 1, 6),
    _AdslAtucIntervalESs_Type()
)
adslAtucIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucIntervalESs.setDescription("Count of Errored Seconds in the interval. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")
_AdslAtucIntervalInits_Type = PerfIntervalCount
_AdslAtucIntervalInits_Object = MibTableColumn
adslAtucIntervalInits = _AdslAtucIntervalInits_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8, 1, 7),
    _AdslAtucIntervalInits_Type()
)
adslAtucIntervalInits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucIntervalInits.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalInits.setDescription("Count of the line initialization attempts during the interval. Includes both successful and failed attempts.")
_AdslAtucIntervalValidData_Type = TruthValue
_AdslAtucIntervalValidData_Object = MibTableColumn
adslAtucIntervalValidData = _AdslAtucIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 8, 1, 8),
    _AdslAtucIntervalValidData_Type()
)
adslAtucIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucIntervalValidData.setDescription("This object indicates if there is valid data for this interval.")
_AdslAturIntervalTable_Object = MibTable
adslAturIntervalTable = _AdslAturIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 9)
)
if mibBuilder.loadTexts:
    adslAturIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAturIntervalTable.setDescription("This table provides one row for each ATUR performance data collection interval. ADSL physical interfaces are those ifEntries where ifType is equal to adsl(94).")
_AdslAturIntervalEntry_Object = MibTableRow
adslAturIntervalEntry = _AdslAturIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 9, 1)
)
adslAturIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ADSL-LINE-MIB", "adslAturIntervalNumber"),
)
if mibBuilder.loadTexts:
    adslAturIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAturIntervalEntry.setDescription("An entry in the adslAturIntervalTable.")


class _AdslAturIntervalNumber_Type(Integer32):
    """Custom type adslAturIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_AdslAturIntervalNumber_Type.__name__ = "Integer32"
_AdslAturIntervalNumber_Object = MibTableColumn
adslAturIntervalNumber = _AdslAturIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 9, 1, 1),
    _AdslAturIntervalNumber_Type()
)
adslAturIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    adslAturIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    adslAturIntervalNumber.setDescription("Performance Data Interval number 1 is the the most recent previous interval; interval 96 is 24 hours ago. Intervals 2..96 are optional.")
_AdslAturIntervalLofs_Type = PerfIntervalCount
_AdslAturIntervalLofs_Object = MibTableColumn
adslAturIntervalLofs = _AdslAturIntervalLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 9, 1, 2),
    _AdslAturIntervalLofs_Type()
)
adslAturIntervalLofs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturIntervalLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturIntervalLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturIntervalLofs.setDescription("Count of seconds in the interval when there was Loss of Framing.")
_AdslAturIntervalLoss_Type = PerfIntervalCount
_AdslAturIntervalLoss_Object = MibTableColumn
adslAturIntervalLoss = _AdslAturIntervalLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 9, 1, 3),
    _AdslAturIntervalLoss_Type()
)
adslAturIntervalLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturIntervalLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAturIntervalLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturIntervalLoss.setDescription("Count of seconds in the interval when there was Loss of Signal.")
_AdslAturIntervalLprs_Type = PerfIntervalCount
_AdslAturIntervalLprs_Object = MibTableColumn
adslAturIntervalLprs = _AdslAturIntervalLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 9, 1, 4),
    _AdslAturIntervalLprs_Type()
)
adslAturIntervalLprs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturIntervalLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturIntervalLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturIntervalLprs.setDescription("Count of seconds in the interval when there was Loss of Power.")
_AdslAturIntervalESs_Type = PerfIntervalCount
_AdslAturIntervalESs_Object = MibTableColumn
adslAturIntervalESs = _AdslAturIntervalESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 9, 1, 5),
    _AdslAturIntervalESs_Type()
)
adslAturIntervalESs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturIntervalESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturIntervalESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturIntervalESs.setDescription("Count of Errored Seconds in the interval. The errored second parameter is a count of one-second intervals containing one or more crc anomalies, or one or more los or sef defects.")
_AdslAturIntervalValidData_Type = TruthValue
_AdslAturIntervalValidData_Object = MibTableColumn
adslAturIntervalValidData = _AdslAturIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 9, 1, 6),
    _AdslAturIntervalValidData_Type()
)
adslAturIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    adslAturIntervalValidData.setDescription("This object indicates if there is valid data for this interval.")
_AdslAtucChanPerfDataTable_Object = MibTable
adslAtucChanPerfDataTable = _AdslAtucChanPerfDataTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10)
)
if mibBuilder.loadTexts:
    adslAtucChanPerfDataTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfDataTable.setDescription("This table provides one row for each ATUC channel. ADSL channel interfaces are those ifEntries where ifType is equal to adslInterleave(124) or adslFast(125).")
_AdslAtucChanPerfDataEntry_Object = MibTableRow
adslAtucChanPerfDataEntry = _AdslAtucChanPerfDataEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1)
)
adslAtucChanPerfDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAtucChanPerfDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfDataEntry.setDescription("An entry in adslAtucChanPerfDataTable.")
_AdslAtucChanReceivedBlks_Type = Counter32
_AdslAtucChanReceivedBlks_Object = MibTableColumn
adslAtucChanReceivedBlks = _AdslAtucChanReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 1),
    _AdslAtucChanReceivedBlks_Type()
)
adslAtucChanReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanReceivedBlks.setDescription("Count of all encoded blocks received on this channel since agent reset.")
_AdslAtucChanTransmittedBlks_Type = Counter32
_AdslAtucChanTransmittedBlks_Object = MibTableColumn
adslAtucChanTransmittedBlks = _AdslAtucChanTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 2),
    _AdslAtucChanTransmittedBlks_Type()
)
adslAtucChanTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel since agent reset.")
_AdslAtucChanCorrectedBlks_Type = Counter32
_AdslAtucChanCorrectedBlks_Object = MibTableColumn
adslAtucChanCorrectedBlks = _AdslAtucChanCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 3),
    _AdslAtucChanCorrectedBlks_Type()
)
adslAtucChanCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected since agent reset. These blocks are passed on as good data.")
_AdslAtucChanUncorrectBlks_Type = Counter32
_AdslAtucChanUncorrectBlks_Object = MibTableColumn
adslAtucChanUncorrectBlks = _AdslAtucChanUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 4),
    _AdslAtucChanUncorrectBlks_Type()
)
adslAtucChanUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors since agent reset.")


class _AdslAtucChanPerfValidIntervals_Type(Integer32):
    """Custom type adslAtucChanPerfValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_AdslAtucChanPerfValidIntervals_Type.__name__ = "Integer32"
_AdslAtucChanPerfValidIntervals_Object = MibTableColumn
adslAtucChanPerfValidIntervals = _AdslAtucChanPerfValidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 5),
    _AdslAtucChanPerfValidIntervals_Type()
)
adslAtucChanPerfValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfValidIntervals.setDescription("Number of previous 15-minute intervals in the adslAtucChanIntervalTable Table for which valid data has been stored. This value will be equal to the max number of intervals that are kept (n) unless the device was brought online within the last (nx15) minutes. In the case where the agent is a proxy, it is possible that some intervals are unavailable. In this case, this interval is the maximum interval for which valid data is available.")


class _AdslAtucChanPerfInvalidIntervals_Type(Integer32):
    """Custom type adslAtucChanPerfInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_AdslAtucChanPerfInvalidIntervals_Type.__name__ = "Integer32"
_AdslAtucChanPerfInvalidIntervals_Object = MibTableColumn
adslAtucChanPerfInvalidIntervals = _AdslAtucChanPerfInvalidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 6),
    _AdslAtucChanPerfInvalidIntervals_Type()
)
adslAtucChanPerfInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfInvalidIntervals.setDescription("The number of 15 minute intervals in which no valid data is available.")
_AdslAtucChanPerfCurr15MinTimeElapsed_Type = PerfCurrentCount
_AdslAtucChanPerfCurr15MinTimeElapsed_Object = MibTableColumn
adslAtucChanPerfCurr15MinTimeElapsed = _AdslAtucChanPerfCurr15MinTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 7),
    _AdslAtucChanPerfCurr15MinTimeElapsed_Type()
)
adslAtucChanPerfCurr15MinTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinTimeElapsed.setDescription("Total elapsed seconds in this interval. A full interval is 900 seconds.")
_AdslAtucChanPerfCurr15MinReceivedBlks_Type = PerfCurrentCount
_AdslAtucChanPerfCurr15MinReceivedBlks_Object = MibTableColumn
adslAtucChanPerfCurr15MinReceivedBlks = _AdslAtucChanPerfCurr15MinReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 8),
    _AdslAtucChanPerfCurr15MinReceivedBlks_Type()
)
adslAtucChanPerfCurr15MinReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinReceivedBlks.setDescription("Count of all encoded blocks received on this channel within the current 15 minute interval.")
_AdslAtucChanPerfCurr15MinTransmittedBlks_Type = PerfCurrentCount
_AdslAtucChanPerfCurr15MinTransmittedBlks_Object = MibTableColumn
adslAtucChanPerfCurr15MinTransmittedBlks = _AdslAtucChanPerfCurr15MinTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 9),
    _AdslAtucChanPerfCurr15MinTransmittedBlks_Type()
)
adslAtucChanPerfCurr15MinTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel within the current 15 minute interval.")
_AdslAtucChanPerfCurr15MinCorrectedBlks_Type = PerfCurrentCount
_AdslAtucChanPerfCurr15MinCorrectedBlks_Object = MibTableColumn
adslAtucChanPerfCurr15MinCorrectedBlks = _AdslAtucChanPerfCurr15MinCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 10),
    _AdslAtucChanPerfCurr15MinCorrectedBlks_Type()
)
adslAtucChanPerfCurr15MinCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected on this channel within the current 15 minute interval.")
_AdslAtucChanPerfCurr15MinUncorrectBlks_Type = PerfCurrentCount
_AdslAtucChanPerfCurr15MinUncorrectBlks_Object = MibTableColumn
adslAtucChanPerfCurr15MinUncorrectBlks = _AdslAtucChanPerfCurr15MinUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 11),
    _AdslAtucChanPerfCurr15MinUncorrectBlks_Type()
)
adslAtucChanPerfCurr15MinUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr15MinUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors on this channel within the current 15 minute interval.")


class _AdslAtucChanPerfCurr1DayTimeElapsed_Type(Integer32):
    """Custom type adslAtucChanPerfCurr1DayTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86399),
    )


_AdslAtucChanPerfCurr1DayTimeElapsed_Type.__name__ = "Integer32"
_AdslAtucChanPerfCurr1DayTimeElapsed_Object = MibTableColumn
adslAtucChanPerfCurr1DayTimeElapsed = _AdslAtucChanPerfCurr1DayTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 12),
    _AdslAtucChanPerfCurr1DayTimeElapsed_Type()
)
adslAtucChanPerfCurr1DayTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayTimeElapsed.setDescription("Number of seconds that have elapsed since the beginning of the current 1-day interval.")
_AdslAtucChanPerfCurr1DayReceivedBlks_Type = Gauge32
_AdslAtucChanPerfCurr1DayReceivedBlks_Object = MibTableColumn
adslAtucChanPerfCurr1DayReceivedBlks = _AdslAtucChanPerfCurr1DayReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 13),
    _AdslAtucChanPerfCurr1DayReceivedBlks_Type()
)
adslAtucChanPerfCurr1DayReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayReceivedBlks.setDescription("Count of all encoded blocks received on this channel during the current day as measured by adslAtucChanPerfCurr1DayTimeElapsed.")
_AdslAtucChanPerfCurr1DayTransmittedBlks_Type = Gauge32
_AdslAtucChanPerfCurr1DayTransmittedBlks_Object = MibTableColumn
adslAtucChanPerfCurr1DayTransmittedBlks = _AdslAtucChanPerfCurr1DayTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 14),
    _AdslAtucChanPerfCurr1DayTransmittedBlks_Type()
)
adslAtucChanPerfCurr1DayTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel during the current day as measured by adslAtucChanPerfCurr1DayTimeElapsed.")
_AdslAtucChanPerfCurr1DayCorrectedBlks_Type = Gauge32
_AdslAtucChanPerfCurr1DayCorrectedBlks_Object = MibTableColumn
adslAtucChanPerfCurr1DayCorrectedBlks = _AdslAtucChanPerfCurr1DayCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 15),
    _AdslAtucChanPerfCurr1DayCorrectedBlks_Type()
)
adslAtucChanPerfCurr1DayCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected on this channel during the current day as measured by adslAtucChanPerfCurr1DayTimeElapsed.")
_AdslAtucChanPerfCurr1DayUncorrectBlks_Type = Gauge32
_AdslAtucChanPerfCurr1DayUncorrectBlks_Object = MibTableColumn
adslAtucChanPerfCurr1DayUncorrectBlks = _AdslAtucChanPerfCurr1DayUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 16),
    _AdslAtucChanPerfCurr1DayUncorrectBlks_Type()
)
adslAtucChanPerfCurr1DayUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfCurr1DayUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors on this channel during the current day as measured by adslAtucChanPerfCurr1DayTimeElapsed.")


class _AdslAtucChanPerfPrev1DayMoniSecs_Type(Integer32):
    """Custom type adslAtucChanPerfPrev1DayMoniSecs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86399),
    )


_AdslAtucChanPerfPrev1DayMoniSecs_Type.__name__ = "Integer32"
_AdslAtucChanPerfPrev1DayMoniSecs_Object = MibTableColumn
adslAtucChanPerfPrev1DayMoniSecs = _AdslAtucChanPerfPrev1DayMoniSecs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 17),
    _AdslAtucChanPerfPrev1DayMoniSecs_Type()
)
adslAtucChanPerfPrev1DayMoniSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayMoniSecs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayMoniSecs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayMoniSecs.setDescription("The time in the previous 1-day interval over which the performance monitoring information is actually counted. This value will normally be the same as the total interval duration except in a situation where performance monitoring information can not be collected for any reason. Typically Elapsed 1-day time will be copied into Monitored Seconds when the 1-day roll-over occurs.")
_AdslAtucChanPerfPrev1DayReceivedBlks_Type = Gauge32
_AdslAtucChanPerfPrev1DayReceivedBlks_Object = MibTableColumn
adslAtucChanPerfPrev1DayReceivedBlks = _AdslAtucChanPerfPrev1DayReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 18),
    _AdslAtucChanPerfPrev1DayReceivedBlks_Type()
)
adslAtucChanPerfPrev1DayReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayReceivedBlks.setDescription("Count of all encoded blocks received on this channel within the most recent previous 1-day period.")
_AdslAtucChanPerfPrev1DayTransmittedBlks_Type = Gauge32
_AdslAtucChanPerfPrev1DayTransmittedBlks_Object = MibTableColumn
adslAtucChanPerfPrev1DayTransmittedBlks = _AdslAtucChanPerfPrev1DayTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 19),
    _AdslAtucChanPerfPrev1DayTransmittedBlks_Type()
)
adslAtucChanPerfPrev1DayTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel within the most recent previous 1-day period.")
_AdslAtucChanPerfPrev1DayCorrectedBlks_Type = Gauge32
_AdslAtucChanPerfPrev1DayCorrectedBlks_Object = MibTableColumn
adslAtucChanPerfPrev1DayCorrectedBlks = _AdslAtucChanPerfPrev1DayCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 20),
    _AdslAtucChanPerfPrev1DayCorrectedBlks_Type()
)
adslAtucChanPerfPrev1DayCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected on this channel within the most recent previous 1-day period.")
_AdslAtucChanPerfPrev1DayUncorrectBlks_Type = Gauge32
_AdslAtucChanPerfPrev1DayUncorrectBlks_Object = MibTableColumn
adslAtucChanPerfPrev1DayUncorrectBlks = _AdslAtucChanPerfPrev1DayUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 10, 1, 21),
    _AdslAtucChanPerfPrev1DayUncorrectBlks_Type()
)
adslAtucChanPerfPrev1DayUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerfPrev1DayUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors on this channel within the most recent previous 1-day period.")
_AdslAturChanPerfDataTable_Object = MibTable
adslAturChanPerfDataTable = _AdslAturChanPerfDataTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11)
)
if mibBuilder.loadTexts:
    adslAturChanPerfDataTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfDataTable.setDescription("This table provides one row for each ATUR channel. ADSL channel interfaces are those ifEntries where ifType is equal to adslInterleave(124) or adslFast(125).")
_AdslAturChanPerfDataEntry_Object = MibTableRow
adslAturChanPerfDataEntry = _AdslAturChanPerfDataEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1)
)
adslAturChanPerfDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    adslAturChanPerfDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfDataEntry.setDescription("An entry in adslAturChanPerfDataTable.")
_AdslAturChanReceivedBlks_Type = Counter32
_AdslAturChanReceivedBlks_Object = MibTableColumn
adslAturChanReceivedBlks = _AdslAturChanReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 1),
    _AdslAturChanReceivedBlks_Type()
)
adslAturChanReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanReceivedBlks.setDescription("Count of all encoded blocks received on this channel since agent reset.")
_AdslAturChanTransmittedBlks_Type = Counter32
_AdslAturChanTransmittedBlks_Object = MibTableColumn
adslAturChanTransmittedBlks = _AdslAturChanTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 2),
    _AdslAturChanTransmittedBlks_Type()
)
adslAturChanTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel since agent reset.")
_AdslAturChanCorrectedBlks_Type = Counter32
_AdslAturChanCorrectedBlks_Object = MibTableColumn
adslAturChanCorrectedBlks = _AdslAturChanCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 3),
    _AdslAturChanCorrectedBlks_Type()
)
adslAturChanCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected since agent reset. These blocks are passed on as good data.")
_AdslAturChanUncorrectBlks_Type = Counter32
_AdslAturChanUncorrectBlks_Object = MibTableColumn
adslAturChanUncorrectBlks = _AdslAturChanUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 4),
    _AdslAturChanUncorrectBlks_Type()
)
adslAturChanUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors since agent reset.")


class _AdslAturChanPerfValidIntervals_Type(Integer32):
    """Custom type adslAturChanPerfValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_AdslAturChanPerfValidIntervals_Type.__name__ = "Integer32"
_AdslAturChanPerfValidIntervals_Object = MibTableColumn
adslAturChanPerfValidIntervals = _AdslAturChanPerfValidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 5),
    _AdslAturChanPerfValidIntervals_Type()
)
adslAturChanPerfValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfValidIntervals.setDescription("Number of previous 15-minute intervals in the adslAturChanIntervalTable Table for which valid data has been stored. This value will be equal to the max # of intervals that are kept (n) unless the device was brought online within the last (nx15) minutes. In the case where the agent is a proxy, it is possible that some intervals are unavailable. In this case, this interval is the maximum interval for which valid data is available.")


class _AdslAturChanPerfInvalidIntervals_Type(Integer32):
    """Custom type adslAturChanPerfInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_AdslAturChanPerfInvalidIntervals_Type.__name__ = "Integer32"
_AdslAturChanPerfInvalidIntervals_Object = MibTableColumn
adslAturChanPerfInvalidIntervals = _AdslAturChanPerfInvalidIntervals_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 6),
    _AdslAturChanPerfInvalidIntervals_Type()
)
adslAturChanPerfInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfInvalidIntervals.setDescription("The number of 15 minute intervals in which no valid data is available.")
_AdslAturChanPerfCurr15MinTimeElapsed_Type = PerfCurrentCount
_AdslAturChanPerfCurr15MinTimeElapsed_Object = MibTableColumn
adslAturChanPerfCurr15MinTimeElapsed = _AdslAturChanPerfCurr15MinTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 7),
    _AdslAturChanPerfCurr15MinTimeElapsed_Type()
)
adslAturChanPerfCurr15MinTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinTimeElapsed.setDescription("Total elapsed seconds in this interval. A full interval is 900 seconds.")
_AdslAturChanPerfCurr15MinReceivedBlks_Type = PerfCurrentCount
_AdslAturChanPerfCurr15MinReceivedBlks_Object = MibTableColumn
adslAturChanPerfCurr15MinReceivedBlks = _AdslAturChanPerfCurr15MinReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 8),
    _AdslAturChanPerfCurr15MinReceivedBlks_Type()
)
adslAturChanPerfCurr15MinReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinReceivedBlks.setDescription("Count of all encoded blocks received on this channel within the current 15 minute interval.")
_AdslAturChanPerfCurr15MinTransmittedBlks_Type = PerfCurrentCount
_AdslAturChanPerfCurr15MinTransmittedBlks_Object = MibTableColumn
adslAturChanPerfCurr15MinTransmittedBlks = _AdslAturChanPerfCurr15MinTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 9),
    _AdslAturChanPerfCurr15MinTransmittedBlks_Type()
)
adslAturChanPerfCurr15MinTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel within the current 15 minute interval.")
_AdslAturChanPerfCurr15MinCorrectedBlks_Type = PerfCurrentCount
_AdslAturChanPerfCurr15MinCorrectedBlks_Object = MibTableColumn
adslAturChanPerfCurr15MinCorrectedBlks = _AdslAturChanPerfCurr15MinCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 10),
    _AdslAturChanPerfCurr15MinCorrectedBlks_Type()
)
adslAturChanPerfCurr15MinCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected on this channel within the current 15 minute interval.")
_AdslAturChanPerfCurr15MinUncorrectBlks_Type = PerfCurrentCount
_AdslAturChanPerfCurr15MinUncorrectBlks_Object = MibTableColumn
adslAturChanPerfCurr15MinUncorrectBlks = _AdslAturChanPerfCurr15MinUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 11),
    _AdslAturChanPerfCurr15MinUncorrectBlks_Type()
)
adslAturChanPerfCurr15MinUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr15MinUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors on this channel within the current 15 minute interval.")


class _AdslAturChanPerfCurr1DayTimeElapsed_Type(Integer32):
    """Custom type adslAturChanPerfCurr1DayTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86399),
    )


_AdslAturChanPerfCurr1DayTimeElapsed_Type.__name__ = "Integer32"
_AdslAturChanPerfCurr1DayTimeElapsed_Object = MibTableColumn
adslAturChanPerfCurr1DayTimeElapsed = _AdslAturChanPerfCurr1DayTimeElapsed_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 12),
    _AdslAturChanPerfCurr1DayTimeElapsed_Type()
)
adslAturChanPerfCurr1DayTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayTimeElapsed.setDescription("Number of seconds that have elapsed since the beginning of the current 1-day interval.")
_AdslAturChanPerfCurr1DayReceivedBlks_Type = Gauge32
_AdslAturChanPerfCurr1DayReceivedBlks_Object = MibTableColumn
adslAturChanPerfCurr1DayReceivedBlks = _AdslAturChanPerfCurr1DayReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 13),
    _AdslAturChanPerfCurr1DayReceivedBlks_Type()
)
adslAturChanPerfCurr1DayReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayReceivedBlks.setDescription("Count of all encoded blocks received on this channel during the current day as measured by adslAturChanPerfCurr1DayTimeElapsed.")
_AdslAturChanPerfCurr1DayTransmittedBlks_Type = Gauge32
_AdslAturChanPerfCurr1DayTransmittedBlks_Object = MibTableColumn
adslAturChanPerfCurr1DayTransmittedBlks = _AdslAturChanPerfCurr1DayTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 14),
    _AdslAturChanPerfCurr1DayTransmittedBlks_Type()
)
adslAturChanPerfCurr1DayTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel during the current day as measured by adslAturChanPerfCurr1DayTimeElapsed.")
_AdslAturChanPerfCurr1DayCorrectedBlks_Type = Gauge32
_AdslAturChanPerfCurr1DayCorrectedBlks_Object = MibTableColumn
adslAturChanPerfCurr1DayCorrectedBlks = _AdslAturChanPerfCurr1DayCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 15),
    _AdslAturChanPerfCurr1DayCorrectedBlks_Type()
)
adslAturChanPerfCurr1DayCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected on this channel during the current day as measured by adslAturChanPerfCurr1DayTimeElapsed.")
_AdslAturChanPerfCurr1DayUncorrectBlks_Type = Gauge32
_AdslAturChanPerfCurr1DayUncorrectBlks_Object = MibTableColumn
adslAturChanPerfCurr1DayUncorrectBlks = _AdslAturChanPerfCurr1DayUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 16),
    _AdslAturChanPerfCurr1DayUncorrectBlks_Type()
)
adslAturChanPerfCurr1DayUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfCurr1DayUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors on this channel during the current day as measured by adslAturChanPerfCurr1DayTimeElapsed.")


class _AdslAturChanPerfPrev1DayMoniSecs_Type(Integer32):
    """Custom type adslAturChanPerfPrev1DayMoniSecs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86399),
    )


_AdslAturChanPerfPrev1DayMoniSecs_Type.__name__ = "Integer32"
_AdslAturChanPerfPrev1DayMoniSecs_Object = MibTableColumn
adslAturChanPerfPrev1DayMoniSecs = _AdslAturChanPerfPrev1DayMoniSecs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 17),
    _AdslAturChanPerfPrev1DayMoniSecs_Type()
)
adslAturChanPerfPrev1DayMoniSecs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayMoniSecs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayMoniSecs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayMoniSecs.setDescription("The time in the previous 1-day interval over which the performance monitoring information is actually counted. This value will normally be the same as the total interval duration except in a situation where performance monitoring information can not be collected for any reason. Typically Elapsed 1-day time will be copied into Monitored Seconds when the 1-day roll-over occurs.")
_AdslAturChanPerfPrev1DayReceivedBlks_Type = Gauge32
_AdslAturChanPerfPrev1DayReceivedBlks_Object = MibTableColumn
adslAturChanPerfPrev1DayReceivedBlks = _AdslAturChanPerfPrev1DayReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 18),
    _AdslAturChanPerfPrev1DayReceivedBlks_Type()
)
adslAturChanPerfPrev1DayReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayReceivedBlks.setDescription("Count of all encoded blocks received on this channel within the most recent previous 1-day period.")
_AdslAturChanPerfPrev1DayTransmittedBlks_Type = Gauge32
_AdslAturChanPerfPrev1DayTransmittedBlks_Object = MibTableColumn
adslAturChanPerfPrev1DayTransmittedBlks = _AdslAturChanPerfPrev1DayTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 19),
    _AdslAturChanPerfPrev1DayTransmittedBlks_Type()
)
adslAturChanPerfPrev1DayTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel within the most recent previous 1-day period.")
_AdslAturChanPerfPrev1DayCorrectedBlks_Type = Gauge32
_AdslAturChanPerfPrev1DayCorrectedBlks_Object = MibTableColumn
adslAturChanPerfPrev1DayCorrectedBlks = _AdslAturChanPerfPrev1DayCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 20),
    _AdslAturChanPerfPrev1DayCorrectedBlks_Type()
)
adslAturChanPerfPrev1DayCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected on this channel within the most recent previous 1-day period.")
_AdslAturChanPerfPrev1DayUncorrectBlks_Type = Gauge32
_AdslAturChanPerfPrev1DayUncorrectBlks_Object = MibTableColumn
adslAturChanPerfPrev1DayUncorrectBlks = _AdslAturChanPerfPrev1DayUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 11, 1, 21),
    _AdslAturChanPerfPrev1DayUncorrectBlks_Type()
)
adslAturChanPerfPrev1DayUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerfPrev1DayUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors on this channel within the most recent previous 1-day period.")
_AdslAtucChanIntervalTable_Object = MibTable
adslAtucChanIntervalTable = _AdslAtucChanIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 12)
)
if mibBuilder.loadTexts:
    adslAtucChanIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanIntervalTable.setDescription("This table provides one row for each ATUC channel's performance data collection interval. ADSL channel interfaces are those ifEntries where ifType is equal to adslInterleave(124) or adslFast(125).")
_AdslAtucChanIntervalEntry_Object = MibTableRow
adslAtucChanIntervalEntry = _AdslAtucChanIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 12, 1)
)
adslAtucChanIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ADSL-LINE-MIB", "adslAtucChanIntervalNumber"),
)
if mibBuilder.loadTexts:
    adslAtucChanIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanIntervalEntry.setDescription("An entry in the adslAtucIntervalTable.")


class _AdslAtucChanIntervalNumber_Type(Integer32):
    """Custom type adslAtucChanIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_AdslAtucChanIntervalNumber_Type.__name__ = "Integer32"
_AdslAtucChanIntervalNumber_Object = MibTableColumn
adslAtucChanIntervalNumber = _AdslAtucChanIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 12, 1, 1),
    _AdslAtucChanIntervalNumber_Type()
)
adslAtucChanIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    adslAtucChanIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanIntervalNumber.setDescription("Performance Data Interval number 1 is the the most recent previous interval; interval 96 is 24 hours ago. Intervals 2..96 are optional.")
_AdslAtucChanIntervalReceivedBlks_Type = PerfIntervalCount
_AdslAtucChanIntervalReceivedBlks_Object = MibTableColumn
adslAtucChanIntervalReceivedBlks = _AdslAtucChanIntervalReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 12, 1, 2),
    _AdslAtucChanIntervalReceivedBlks_Type()
)
adslAtucChanIntervalReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanIntervalReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanIntervalReceivedBlks.setDescription("Count of all encoded blocks received on this channel during this interval.")
_AdslAtucChanIntervalTransmittedBlks_Type = PerfIntervalCount
_AdslAtucChanIntervalTransmittedBlks_Object = MibTableColumn
adslAtucChanIntervalTransmittedBlks = _AdslAtucChanIntervalTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 12, 1, 3),
    _AdslAtucChanIntervalTransmittedBlks_Type()
)
adslAtucChanIntervalTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanIntervalTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanIntervalTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel during this interval.")
_AdslAtucChanIntervalCorrectedBlks_Type = PerfIntervalCount
_AdslAtucChanIntervalCorrectedBlks_Object = MibTableColumn
adslAtucChanIntervalCorrectedBlks = _AdslAtucChanIntervalCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 12, 1, 4),
    _AdslAtucChanIntervalCorrectedBlks_Type()
)
adslAtucChanIntervalCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanIntervalCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanIntervalCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected on this channel during this interval.")
_AdslAtucChanIntervalUncorrectBlks_Type = PerfIntervalCount
_AdslAtucChanIntervalUncorrectBlks_Object = MibTableColumn
adslAtucChanIntervalUncorrectBlks = _AdslAtucChanIntervalUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 12, 1, 5),
    _AdslAtucChanIntervalUncorrectBlks_Type()
)
adslAtucChanIntervalUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanIntervalUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanIntervalUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors on this channel during this interval.")
_AdslAtucChanIntervalValidData_Type = TruthValue
_AdslAtucChanIntervalValidData_Object = MibTableColumn
adslAtucChanIntervalValidData = _AdslAtucChanIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 12, 1, 6),
    _AdslAtucChanIntervalValidData_Type()
)
adslAtucChanIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAtucChanIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanIntervalValidData.setDescription("This object indicates if there is valid data for this interval.")
_AdslAturChanIntervalTable_Object = MibTable
adslAturChanIntervalTable = _AdslAturChanIntervalTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 13)
)
if mibBuilder.loadTexts:
    adslAturChanIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanIntervalTable.setDescription("This table provides one row for each ATUR channel's performance data collection interval. ADSL channel interfaces are those ifEntries where ifType is equal to adslInterleave(124) or adslFast(125).")
_AdslAturChanIntervalEntry_Object = MibTableRow
adslAturChanIntervalEntry = _AdslAturChanIntervalEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 13, 1)
)
adslAturChanIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ADSL-LINE-MIB", "adslAturChanIntervalNumber"),
)
if mibBuilder.loadTexts:
    adslAturChanIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanIntervalEntry.setDescription("An entry in the adslAturIntervalTable.")


class _AdslAturChanIntervalNumber_Type(Integer32):
    """Custom type adslAturChanIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_AdslAturChanIntervalNumber_Type.__name__ = "Integer32"
_AdslAturChanIntervalNumber_Object = MibTableColumn
adslAturChanIntervalNumber = _AdslAturChanIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 13, 1, 1),
    _AdslAturChanIntervalNumber_Type()
)
adslAturChanIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    adslAturChanIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanIntervalNumber.setDescription("Performance Data Interval number 1 is the the most recent previous interval; interval 96 is 24 hours ago. Intervals 2..96 are optional.")
_AdslAturChanIntervalReceivedBlks_Type = PerfIntervalCount
_AdslAturChanIntervalReceivedBlks_Object = MibTableColumn
adslAturChanIntervalReceivedBlks = _AdslAturChanIntervalReceivedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 13, 1, 2),
    _AdslAturChanIntervalReceivedBlks_Type()
)
adslAturChanIntervalReceivedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanIntervalReceivedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanIntervalReceivedBlks.setDescription("Count of all encoded blocks received on this channel during this interval.")
_AdslAturChanIntervalTransmittedBlks_Type = PerfIntervalCount
_AdslAturChanIntervalTransmittedBlks_Object = MibTableColumn
adslAturChanIntervalTransmittedBlks = _AdslAturChanIntervalTransmittedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 13, 1, 3),
    _AdslAturChanIntervalTransmittedBlks_Type()
)
adslAturChanIntervalTransmittedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanIntervalTransmittedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanIntervalTransmittedBlks.setDescription("Count of all encoded blocks transmitted on this channel during this interval.")
_AdslAturChanIntervalCorrectedBlks_Type = PerfIntervalCount
_AdslAturChanIntervalCorrectedBlks_Object = MibTableColumn
adslAturChanIntervalCorrectedBlks = _AdslAturChanIntervalCorrectedBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 13, 1, 4),
    _AdslAturChanIntervalCorrectedBlks_Type()
)
adslAturChanIntervalCorrectedBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanIntervalCorrectedBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanIntervalCorrectedBlks.setDescription("Count of all blocks received with errors that were corrected on this channel during this interval.")
_AdslAturChanIntervalUncorrectBlks_Type = PerfIntervalCount
_AdslAturChanIntervalUncorrectBlks_Object = MibTableColumn
adslAturChanIntervalUncorrectBlks = _AdslAturChanIntervalUncorrectBlks_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 13, 1, 5),
    _AdslAturChanIntervalUncorrectBlks_Type()
)
adslAturChanIntervalUncorrectBlks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanIntervalUncorrectBlks.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanIntervalUncorrectBlks.setDescription("Count of all blocks received with uncorrectable errors on this channel during this interval.")
_AdslAturChanIntervalValidData_Type = TruthValue
_AdslAturChanIntervalValidData_Object = MibTableColumn
adslAturChanIntervalValidData = _AdslAturChanIntervalValidData_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 13, 1, 6),
    _AdslAturChanIntervalValidData_Type()
)
adslAturChanIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    adslAturChanIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanIntervalValidData.setDescription("This object indicates if there is valid data for this interval.")
_AdslLineConfProfileTable_Object = MibTable
adslLineConfProfileTable = _AdslLineConfProfileTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14)
)
if mibBuilder.loadTexts:
    adslLineConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    adslLineConfProfileTable.setDescription("This table contains information on the ADSL line configuration. One entry in this table reflects a profile defined by a manager which can be used to configure the ADSL line.")
_AdslLineConfProfileEntry_Object = MibTableRow
adslLineConfProfileEntry = _AdslLineConfProfileEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1)
)
adslLineConfProfileEntry.setIndexNames(
    (1, "ADSL-LINE-MIB", "adslLineConfProfileName"),
)
if mibBuilder.loadTexts:
    adslLineConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslLineConfProfileEntry.setDescription("Each entry consists of a list of parameters that represents the configuration of an ADSL modem. When `dynamic' profiles are implemented, a profile is created in one step with all necessary parameter values and adslLineProfileRowStatus set to createAndGo. This RowStatus object is also used to destroy profiles. Also when `dynamic' profiles are implemented, a default profile will always exist. This profile's name will be set to `DEFVAL' and its parameters will be set to vendor specific values, unless otherwise specified in this document. When `static' profiles are implemented, profiles are automically created or destroyed as ADSL physical lines are discovered and removed by the system. The name of the profile will be equivalent to the decimal value of the line's interface index. ")
_AdslLineConfProfileName_Type = AdslLineProfileName
_AdslLineConfProfileName_Object = MibTableColumn
adslLineConfProfileName = _AdslLineConfProfileName_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 1),
    _AdslLineConfProfileName_Type()
)
adslLineConfProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    adslLineConfProfileName.setStatus("current")
if mibBuilder.loadTexts:
    adslLineConfProfileName.setDescription("This object is used by the line configuration table in order to identify a row of this table. When `dynamic' profiles are implemented, the profile name is user specified. Also, the system will always provide a default profile whose name is `DEFVAL'. When `static' profiles are implemented, there is an one-to-one relationship between each line and its profile. In which case, the profile name will need to algorithmicly represent the Line's ifIndex. Therefore, the profile's name is a decimalized string of the ifIndex that is fixed-length (i.e., 10) with leading zero(s). For example, the profile name for ifIndex which equals '15' will be '0000000015'.")


class _AdslAtucConfRateMode_Type(Integer32):
    """Custom type adslAtucConfRateMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("fixed", 1),
          ("adaptAtStartup", 2),
          ("adaptAtRuntime", 3))
    )


_AdslAtucConfRateMode_Type.__name__ = "Integer32"
_AdslAtucConfRateMode_Object = MibTableColumn
adslAtucConfRateMode = _AdslAtucConfRateMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 2),
    _AdslAtucConfRateMode_Type()
)
adslAtucConfRateMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucConfRateMode.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucConfRateMode.setDescription("Defines what form of transmit rate adaptation is configured on this modem. See ADSL Forum TR-005 [3] for more information.")


class _AdslAtucConfRateChanRatio_Type(Integer32):
    """Custom type adslAtucConfRateChanRatio based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_AdslAtucConfRateChanRatio_Type.__name__ = "Integer32"
_AdslAtucConfRateChanRatio_Object = MibTableColumn
adslAtucConfRateChanRatio = _AdslAtucConfRateChanRatio_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 3),
    _AdslAtucConfRateChanRatio_Type()
)
adslAtucConfRateChanRatio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucConfRateChanRatio.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucConfRateChanRatio.setUnits("%")
if mibBuilder.loadTexts:
    adslAtucConfRateChanRatio.setDescription("Configured allocation ratio of excess transmit bandwidth between fast and interleaved channels. Only applies when two channel mode and RADSL are supported. Distribute bandwidth on each channel in excess of the corresponding ChanConfMinTxRate so that: adslAtucConfRateChanRatio = [Fast / (Fast + Interleaved)] * 100 In other words this value is the fast channel percentage.")


class _AdslAtucConfTargetSnrMgn_Type(Integer32):
    """Custom type adslAtucConfTargetSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAtucConfTargetSnrMgn_Type.__name__ = "Integer32"
_AdslAtucConfTargetSnrMgn_Object = MibTableColumn
adslAtucConfTargetSnrMgn = _AdslAtucConfTargetSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 4),
    _AdslAtucConfTargetSnrMgn_Type()
)
adslAtucConfTargetSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucConfTargetSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucConfTargetSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAtucConfTargetSnrMgn.setDescription("Configured Target Signal/Noise Margin. This is the Noise Margin the modem must achieve with a BER of 10-7 or better to successfully complete initialization.")


class _AdslAtucConfMaxSnrMgn_Type(Integer32):
    """Custom type adslAtucConfMaxSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAtucConfMaxSnrMgn_Type.__name__ = "Integer32"
_AdslAtucConfMaxSnrMgn_Object = MibTableColumn
adslAtucConfMaxSnrMgn = _AdslAtucConfMaxSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 5),
    _AdslAtucConfMaxSnrMgn_Type()
)
adslAtucConfMaxSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucConfMaxSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucConfMaxSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAtucConfMaxSnrMgn.setDescription("Configured Maximum acceptable Signal/Noise Margin. If the Noise Margin is above this the modem should attempt to reduce its power output to optimize its operation.")


class _AdslAtucConfMinSnrMgn_Type(Integer32):
    """Custom type adslAtucConfMinSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAtucConfMinSnrMgn_Type.__name__ = "Integer32"
_AdslAtucConfMinSnrMgn_Object = MibTableColumn
adslAtucConfMinSnrMgn = _AdslAtucConfMinSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 6),
    _AdslAtucConfMinSnrMgn_Type()
)
adslAtucConfMinSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucConfMinSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucConfMinSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAtucConfMinSnrMgn.setDescription("Configured Minimum acceptable Signal/Noise Margin. If the noise margin falls below this level, the modem should attempt to increase its power output. If that is not possible the modem will attempt to re-initialize or shut down.")


class _AdslAtucConfDownshiftSnrMgn_Type(Integer32):
    """Custom type adslAtucConfDownshiftSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAtucConfDownshiftSnrMgn_Type.__name__ = "Integer32"
_AdslAtucConfDownshiftSnrMgn_Object = MibTableColumn
adslAtucConfDownshiftSnrMgn = _AdslAtucConfDownshiftSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 7),
    _AdslAtucConfDownshiftSnrMgn_Type()
)
adslAtucConfDownshiftSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucConfDownshiftSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucConfDownshiftSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAtucConfDownshiftSnrMgn.setDescription("Configured Signal/Noise Margin for rate downshift. If the noise margin falls below this level, the modem should attempt to decrease its transmit rate. In the case that RADSL is not present, the value will be `0'.")


class _AdslAtucConfUpshiftSnrMgn_Type(Integer32):
    """Custom type adslAtucConfUpshiftSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAtucConfUpshiftSnrMgn_Type.__name__ = "Integer32"
_AdslAtucConfUpshiftSnrMgn_Object = MibTableColumn
adslAtucConfUpshiftSnrMgn = _AdslAtucConfUpshiftSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 8),
    _AdslAtucConfUpshiftSnrMgn_Type()
)
adslAtucConfUpshiftSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucConfUpshiftSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucConfUpshiftSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAtucConfUpshiftSnrMgn.setDescription("Configured Signal/Noise Margin for rate upshift. If the noise margin rises above this level, the modem should attempt to increase its transmit rate. In the case that RADSL is not present, the value will be `0'.")


class _AdslAtucConfMinUpshiftTime_Type(Integer32):
    """Custom type adslAtucConfMinUpshiftTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_AdslAtucConfMinUpshiftTime_Type.__name__ = "Integer32"
_AdslAtucConfMinUpshiftTime_Object = MibTableColumn
adslAtucConfMinUpshiftTime = _AdslAtucConfMinUpshiftTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 9),
    _AdslAtucConfMinUpshiftTime_Type()
)
adslAtucConfMinUpshiftTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucConfMinUpshiftTime.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucConfMinUpshiftTime.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucConfMinUpshiftTime.setDescription("Minimum time that the current margin is above UpshiftSnrMgn before an upshift occurs. In the case that RADSL is not present, the value will be `0'.")


class _AdslAtucConfMinDownshiftTime_Type(Integer32):
    """Custom type adslAtucConfMinDownshiftTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_AdslAtucConfMinDownshiftTime_Type.__name__ = "Integer32"
_AdslAtucConfMinDownshiftTime_Object = MibTableColumn
adslAtucConfMinDownshiftTime = _AdslAtucConfMinDownshiftTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 10),
    _AdslAtucConfMinDownshiftTime_Type()
)
adslAtucConfMinDownshiftTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucConfMinDownshiftTime.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucConfMinDownshiftTime.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucConfMinDownshiftTime.setDescription("Minimum time that the current margin is below DownshiftSnrMgn before a downshift occurs. In the case that RADSL is not present, the value will be `0'.")
_AdslAtucChanConfFastMinTxRate_Type = Integer32
_AdslAtucChanConfFastMinTxRate_Object = MibTableColumn
adslAtucChanConfFastMinTxRate = _AdslAtucChanConfFastMinTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 11),
    _AdslAtucChanConfFastMinTxRate_Type()
)
adslAtucChanConfFastMinTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucChanConfFastMinTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanConfFastMinTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucChanConfFastMinTxRate.setDescription("Configured Minimum Transmit rate for `Fast' channels, in bps. See adslAtucConfRateChanRatio for information regarding RADSL mode and ATUR transmit rate for ATUC receive rates.")
_AdslAtucChanConfInterleaveMinTxRate_Type = Integer32
_AdslAtucChanConfInterleaveMinTxRate_Object = MibTableColumn
adslAtucChanConfInterleaveMinTxRate = _AdslAtucChanConfInterleaveMinTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 12),
    _AdslAtucChanConfInterleaveMinTxRate_Type()
)
adslAtucChanConfInterleaveMinTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucChanConfInterleaveMinTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanConfInterleaveMinTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucChanConfInterleaveMinTxRate.setDescription("Configured Minimum Transmit rate for `Interleave' channels, in bps. See adslAtucConfRateChanRatio for information regarding RADSL mode and see ATUR transmit rate for receive rates.")
_AdslAtucChanConfFastMaxTxRate_Type = Integer32
_AdslAtucChanConfFastMaxTxRate_Object = MibTableColumn
adslAtucChanConfFastMaxTxRate = _AdslAtucChanConfFastMaxTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 13),
    _AdslAtucChanConfFastMaxTxRate_Type()
)
adslAtucChanConfFastMaxTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucChanConfFastMaxTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanConfFastMaxTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucChanConfFastMaxTxRate.setDescription("Configured Maximum Transmit rate for `Fast' channels, in bps. See adslAtucConfRateChanRatio for information regarding RADSL mode and see ATUR transmit rate for ATUC receive rates.")
_AdslAtucChanConfInterleaveMaxTxRate_Type = Integer32
_AdslAtucChanConfInterleaveMaxTxRate_Object = MibTableColumn
adslAtucChanConfInterleaveMaxTxRate = _AdslAtucChanConfInterleaveMaxTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 14),
    _AdslAtucChanConfInterleaveMaxTxRate_Type()
)
adslAtucChanConfInterleaveMaxTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucChanConfInterleaveMaxTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanConfInterleaveMaxTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucChanConfInterleaveMaxTxRate.setDescription("Configured Maximum Transmit rate for `Interleave' channels, in bps. See adslAtucConfRateChanRatio for information regarding RADSL mode and ATUR transmit rate for ATUC receive rates.")


class _AdslAtucChanConfMaxInterleaveDelay_Type(Integer32):
    """Custom type adslAtucChanConfMaxInterleaveDelay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_AdslAtucChanConfMaxInterleaveDelay_Type.__name__ = "Integer32"
_AdslAtucChanConfMaxInterleaveDelay_Object = MibTableColumn
adslAtucChanConfMaxInterleaveDelay = _AdslAtucChanConfMaxInterleaveDelay_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 15),
    _AdslAtucChanConfMaxInterleaveDelay_Type()
)
adslAtucChanConfMaxInterleaveDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucChanConfMaxInterleaveDelay.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanConfMaxInterleaveDelay.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    adslAtucChanConfMaxInterleaveDelay.setDescription("Configured maximum Interleave Delay for this channel. Interleave delay applies only to the interleave channel and defines the mapping (relative spacing) between subsequent input bytes at the interleaver input and their placement in the bit stream at the interleaver output. Larger numbers provide greater separation between consecutive input bytes in the output bit stream allowing for improved impulse noise immunity at the expense of payload latency.")


class _AdslAturConfRateMode_Type(Integer32):
    """Custom type adslAturConfRateMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("fixed", 1),
          ("adaptAtStartup", 2),
          ("adaptAtRuntime", 3))
    )


_AdslAturConfRateMode_Type.__name__ = "Integer32"
_AdslAturConfRateMode_Object = MibTableColumn
adslAturConfRateMode = _AdslAturConfRateMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 16),
    _AdslAturConfRateMode_Type()
)
adslAturConfRateMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturConfRateMode.setStatus("current")
if mibBuilder.loadTexts:
    adslAturConfRateMode.setDescription("Defines what form of transmit rate adaptation is configured on this modem. See ADSL Forum TR-005 [3] for more information.")


class _AdslAturConfRateChanRatio_Type(Integer32):
    """Custom type adslAturConfRateChanRatio based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_AdslAturConfRateChanRatio_Type.__name__ = "Integer32"
_AdslAturConfRateChanRatio_Object = MibTableColumn
adslAturConfRateChanRatio = _AdslAturConfRateChanRatio_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 17),
    _AdslAturConfRateChanRatio_Type()
)
adslAturConfRateChanRatio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturConfRateChanRatio.setStatus("current")
if mibBuilder.loadTexts:
    adslAturConfRateChanRatio.setUnits("%")
if mibBuilder.loadTexts:
    adslAturConfRateChanRatio.setDescription("Configured allocation ratio of excess transmit bandwidth between fast and interleaved channels. Only applies when two channel mode and RADSL are supported. Distribute bandwidth on each channel in excess of the corresponding ChanConfMinTxRate so that: adslAturConfRateChanRatio = [Fast / (Fast + Interleaved)] * 100 In other words this value is the fast channel percentage.")


class _AdslAturConfTargetSnrMgn_Type(Integer32):
    """Custom type adslAturConfTargetSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAturConfTargetSnrMgn_Type.__name__ = "Integer32"
_AdslAturConfTargetSnrMgn_Object = MibTableColumn
adslAturConfTargetSnrMgn = _AdslAturConfTargetSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 18),
    _AdslAturConfTargetSnrMgn_Type()
)
adslAturConfTargetSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturConfTargetSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAturConfTargetSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAturConfTargetSnrMgn.setDescription("Configured Target Signal/Noise Margin. This is the Noise Margin the modem must achieve with a BER of 10-7 or better to successfully complete initialization.")


class _AdslAturConfMaxSnrMgn_Type(Integer32):
    """Custom type adslAturConfMaxSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAturConfMaxSnrMgn_Type.__name__ = "Integer32"
_AdslAturConfMaxSnrMgn_Object = MibTableColumn
adslAturConfMaxSnrMgn = _AdslAturConfMaxSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 19),
    _AdslAturConfMaxSnrMgn_Type()
)
adslAturConfMaxSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturConfMaxSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAturConfMaxSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAturConfMaxSnrMgn.setDescription("Configured Maximum acceptable Signal/Noise Margin. If the Noise Margin is above this the modem should attempt to reduce its power output to optimize its operation.")


class _AdslAturConfMinSnrMgn_Type(Integer32):
    """Custom type adslAturConfMinSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAturConfMinSnrMgn_Type.__name__ = "Integer32"
_AdslAturConfMinSnrMgn_Object = MibTableColumn
adslAturConfMinSnrMgn = _AdslAturConfMinSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 20),
    _AdslAturConfMinSnrMgn_Type()
)
adslAturConfMinSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturConfMinSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAturConfMinSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAturConfMinSnrMgn.setDescription("Configured Minimum acceptable Signal/Noise Margin. If the noise margin falls below this level, the modem should attempt to increase its power output. If that is not possible the modem will attempt to re-initialize or shut down.")


class _AdslAturConfDownshiftSnrMgn_Type(Integer32):
    """Custom type adslAturConfDownshiftSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAturConfDownshiftSnrMgn_Type.__name__ = "Integer32"
_AdslAturConfDownshiftSnrMgn_Object = MibTableColumn
adslAturConfDownshiftSnrMgn = _AdslAturConfDownshiftSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 21),
    _AdslAturConfDownshiftSnrMgn_Type()
)
adslAturConfDownshiftSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturConfDownshiftSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAturConfDownshiftSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAturConfDownshiftSnrMgn.setDescription("Configured Signal/Noise Margin for rate downshift. If the noise margin falls below this level, the modem should attempt to decrease its transmit rate. In the case that RADSL is not present, the value will be `0'.")


class _AdslAturConfUpshiftSnrMgn_Type(Integer32):
    """Custom type adslAturConfUpshiftSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_AdslAturConfUpshiftSnrMgn_Type.__name__ = "Integer32"
_AdslAturConfUpshiftSnrMgn_Object = MibTableColumn
adslAturConfUpshiftSnrMgn = _AdslAturConfUpshiftSnrMgn_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 22),
    _AdslAturConfUpshiftSnrMgn_Type()
)
adslAturConfUpshiftSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturConfUpshiftSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    adslAturConfUpshiftSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    adslAturConfUpshiftSnrMgn.setDescription("Configured Signal/Noise Margin for rate upshift. If the noise margin rises above this level, the modem should attempt to increase its transmit rate. In the case that RADSL is not present, the value will be `0'.")


class _AdslAturConfMinUpshiftTime_Type(Integer32):
    """Custom type adslAturConfMinUpshiftTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_AdslAturConfMinUpshiftTime_Type.__name__ = "Integer32"
_AdslAturConfMinUpshiftTime_Object = MibTableColumn
adslAturConfMinUpshiftTime = _AdslAturConfMinUpshiftTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 23),
    _AdslAturConfMinUpshiftTime_Type()
)
adslAturConfMinUpshiftTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturConfMinUpshiftTime.setStatus("current")
if mibBuilder.loadTexts:
    adslAturConfMinUpshiftTime.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturConfMinUpshiftTime.setDescription("Minimum time that the current margin is above UpshiftSnrMgn before an upshift occurs. In the case that RADSL is not present, the value will be `0'.")


class _AdslAturConfMinDownshiftTime_Type(Integer32):
    """Custom type adslAturConfMinDownshiftTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_AdslAturConfMinDownshiftTime_Type.__name__ = "Integer32"
_AdslAturConfMinDownshiftTime_Object = MibTableColumn
adslAturConfMinDownshiftTime = _AdslAturConfMinDownshiftTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 24),
    _AdslAturConfMinDownshiftTime_Type()
)
adslAturConfMinDownshiftTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturConfMinDownshiftTime.setStatus("current")
if mibBuilder.loadTexts:
    adslAturConfMinDownshiftTime.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturConfMinDownshiftTime.setDescription("Minimum time that the current margin is below DownshiftSnrMgn before a downshift occurs. In the case that RADSL is not present, the value will be `0'.")
_AdslAturChanConfFastMinTxRate_Type = Integer32
_AdslAturChanConfFastMinTxRate_Object = MibTableColumn
adslAturChanConfFastMinTxRate = _AdslAturChanConfFastMinTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 25),
    _AdslAturChanConfFastMinTxRate_Type()
)
adslAturChanConfFastMinTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturChanConfFastMinTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanConfFastMinTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturChanConfFastMinTxRate.setDescription("Configured Minimum Transmit rate for `Fast' channels, in bps. See adslAturConfRateChanRatio for information regarding RADSL mode and ATUC transmit rate for ATUR receive rates.")
_AdslAturChanConfInterleaveMinTxRate_Type = Integer32
_AdslAturChanConfInterleaveMinTxRate_Object = MibTableColumn
adslAturChanConfInterleaveMinTxRate = _AdslAturChanConfInterleaveMinTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 26),
    _AdslAturChanConfInterleaveMinTxRate_Type()
)
adslAturChanConfInterleaveMinTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturChanConfInterleaveMinTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanConfInterleaveMinTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturChanConfInterleaveMinTxRate.setDescription("Configured Minimum Transmit rate for `Interleave' channels, in bps. See adslAturConfRateChanRatio for information regarding RADSL mode and ATUC transmit rate for ATUR receive rates.")
_AdslAturChanConfFastMaxTxRate_Type = Integer32
_AdslAturChanConfFastMaxTxRate_Object = MibTableColumn
adslAturChanConfFastMaxTxRate = _AdslAturChanConfFastMaxTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 27),
    _AdslAturChanConfFastMaxTxRate_Type()
)
adslAturChanConfFastMaxTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturChanConfFastMaxTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanConfFastMaxTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturChanConfFastMaxTxRate.setDescription("Configured Maximum Transmit rate for `Fast' channels, in bps. See adslAturConfRateChanRatio for information regarding RADSL mode and ATUC transmit rate for ATUR receive rates.")
_AdslAturChanConfInterleaveMaxTxRate_Type = Integer32
_AdslAturChanConfInterleaveMaxTxRate_Object = MibTableColumn
adslAturChanConfInterleaveMaxTxRate = _AdslAturChanConfInterleaveMaxTxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 28),
    _AdslAturChanConfInterleaveMaxTxRate_Type()
)
adslAturChanConfInterleaveMaxTxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturChanConfInterleaveMaxTxRate.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanConfInterleaveMaxTxRate.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturChanConfInterleaveMaxTxRate.setDescription("Configured Maximum Transmit rate for `Interleave' channels, in bps. See adslAturConfRateChanRatio for information regarding RADSL mode and see ATUC transmit rate for ATUR receive rates.")


class _AdslAturChanConfMaxInterleaveDelay_Type(Integer32):
    """Custom type adslAturChanConfMaxInterleaveDelay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_AdslAturChanConfMaxInterleaveDelay_Type.__name__ = "Integer32"
_AdslAturChanConfMaxInterleaveDelay_Object = MibTableColumn
adslAturChanConfMaxInterleaveDelay = _AdslAturChanConfMaxInterleaveDelay_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 29),
    _AdslAturChanConfMaxInterleaveDelay_Type()
)
adslAturChanConfMaxInterleaveDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturChanConfMaxInterleaveDelay.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanConfMaxInterleaveDelay.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    adslAturChanConfMaxInterleaveDelay.setDescription("Configured maximum Interleave Delay for this channel. Interleave delay applies only to the interleave channel and defines the mapping (relative spacing) between subsequent input bytes at the interleaver input and their placement in the bit stream at the interleaver output. Larger numbers provide greater separation between consecutive input bytes in the output bit stream allowing for improved impulse noise immunity at the expense of payload latency.")
_AdslLineConfProfileRowStatus_Type = RowStatus
_AdslLineConfProfileRowStatus_Object = MibTableColumn
adslLineConfProfileRowStatus = _AdslLineConfProfileRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 14, 1, 30),
    _AdslLineConfProfileRowStatus_Type()
)
adslLineConfProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslLineConfProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    adslLineConfProfileRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines. If the implementator of this MIB has chosen not to implement `dynamic assignment' of profiles, this object's MIN-ACCESS is read-only and its value is always to be `active'.")
_AdslLineAlarmConfProfileTable_Object = MibTable
adslLineAlarmConfProfileTable = _AdslLineAlarmConfProfileTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15)
)
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileTable.setDescription("This table contains information on the ADSL line configuration. One entry in this table reflects a profile defined by a manager which can be used to configure the modem for a physical line")
_AdslLineAlarmConfProfileEntry_Object = MibTableRow
adslLineAlarmConfProfileEntry = _AdslLineAlarmConfProfileEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1)
)
adslLineAlarmConfProfileEntry.setIndexNames(
    (1, "ADSL-LINE-MIB", "adslLineAlarmConfProfileName"),
)
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileEntry.setDescription("Each entry consists of a list of parameters that represents the configuration of an ADSL modem. When `dynamic' profiles are implemented, a profile is created in one step with all necessary parameter values and adslLineProfileRowStatus set to createAndGo. This RowStatus object is also used to destroy profiles. Also when `dynamic' profiles are implemented, a default profile will always exist. This profile's name will be set to `DEFVAL' and its parameters will be set to vendor specific values, unless otherwise specified in this document. When `static' profiles are implemented, profiles are automically created or destroyed as ADSL physical lines are discovered and removed by the system. The name of the profile will be equivalent to the decimal value of the line's interface index. ")
_AdslLineAlarmConfProfileName_Type = AdslLineProfileName
_AdslLineAlarmConfProfileName_Object = MibTableColumn
adslLineAlarmConfProfileName = _AdslLineAlarmConfProfileName_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 1),
    _AdslLineAlarmConfProfileName_Type()
)
adslLineAlarmConfProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileName.setStatus("current")
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileName.setDescription("This object is used by the line alarm configuration table in order to identify a row of this table. When `dynamic' profiles are implemented, the profile name is user specified. Also, the system will always provide a default profile whose name is `DEFVAL'. When `static' profiles are implemented, there is an one-to-one relationship between each line and its profile. In which case, the profile name will need to algorithmicly represent the Line's ifIndex. Therefore, the profile's name is a decimalized string of the ifIndex that is fixed-length (i.e., 10) with leading zero(s). For example, the profile name for ifIndex which equals '15' will be '0000000015'.")


class _AdslAtucThresh15MinLofs_Type(Integer32):
    """Custom type adslAtucThresh15MinLofs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_AdslAtucThresh15MinLofs_Type.__name__ = "Integer32"
_AdslAtucThresh15MinLofs_Object = MibTableColumn
adslAtucThresh15MinLofs = _AdslAtucThresh15MinLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 2),
    _AdslAtucThresh15MinLofs_Type()
)
adslAtucThresh15MinLofs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLofs.setDescription("The number of Loss of Frame Seconds encountered by an ADSL interface within any given 15 minutes performance data collection period, which causes the SNMP agent to send an adslAtucPerfLofsThreshTrap. Limit of one trap will be sent for any one interval. A value of `0' will disable the trap.")


class _AdslAtucThresh15MinLoss_Type(Integer32):
    """Custom type adslAtucThresh15MinLoss based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_AdslAtucThresh15MinLoss_Type.__name__ = "Integer32"
_AdslAtucThresh15MinLoss_Object = MibTableColumn
adslAtucThresh15MinLoss = _AdslAtucThresh15MinLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 3),
    _AdslAtucThresh15MinLoss_Type()
)
adslAtucThresh15MinLoss.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLoss.setDescription("The number of Loss of Signal Seconds encountered by an ADSL interface within any given 15 minutes performance data collection period, which causes the SNMP agent to send an adslAtucPerfLossThreshTrap. Limit of one trap will be sent for any one interval. A value of `0' will disable the trap.")


class _AdslAtucThresh15MinLols_Type(Integer32):
    """Custom type adslAtucThresh15MinLols based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_AdslAtucThresh15MinLols_Type.__name__ = "Integer32"
_AdslAtucThresh15MinLols_Object = MibTableColumn
adslAtucThresh15MinLols = _AdslAtucThresh15MinLols_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 4),
    _AdslAtucThresh15MinLols_Type()
)
adslAtucThresh15MinLols.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLols.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLols.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLols.setDescription("The number of Loss of Link Seconds encountered by an ADSL interface within any given 15 minutes performance data collection period, which causes the SNMP agent to send an adslAtucPerfLolsThreshTrap. Limit of one trap will be sent for any one interval. A value of `0' will disable the trap.")


class _AdslAtucThresh15MinLprs_Type(Integer32):
    """Custom type adslAtucThresh15MinLprs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_AdslAtucThresh15MinLprs_Type.__name__ = "Integer32"
_AdslAtucThresh15MinLprs_Object = MibTableColumn
adslAtucThresh15MinLprs = _AdslAtucThresh15MinLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 5),
    _AdslAtucThresh15MinLprs_Type()
)
adslAtucThresh15MinLprs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucThresh15MinLprs.setDescription("The number of Loss of Power Seconds encountered by an ADSL interface within any given 15 minutes performance data collection period, which causes the SNMP agent to send an adslAtucPerfLprsThreshTrap. Limit of one trap will be sent for any one interval. A value of `0' will disable the trap.")


class _AdslAtucThresh15MinESs_Type(Integer32):
    """Custom type adslAtucThresh15MinESs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_AdslAtucThresh15MinESs_Type.__name__ = "Integer32"
_AdslAtucThresh15MinESs_Object = MibTableColumn
adslAtucThresh15MinESs = _AdslAtucThresh15MinESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 6),
    _AdslAtucThresh15MinESs_Type()
)
adslAtucThresh15MinESs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucThresh15MinESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucThresh15MinESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAtucThresh15MinESs.setDescription("The number of Errored Seconds encountered by an ADSL interface within any given 15 minutes performance data collection period, which causes the SNMP agent to send an adslAtucPerfESsThreshTrap. Limit of one trap will be sent for any one interval. A value of `0' will disable the trap.")
_AdslAtucThreshFastRateUp_Type = Integer32
_AdslAtucThreshFastRateUp_Object = MibTableColumn
adslAtucThreshFastRateUp = _AdslAtucThreshFastRateUp_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 7),
    _AdslAtucThreshFastRateUp_Type()
)
adslAtucThreshFastRateUp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucThreshFastRateUp.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucThreshFastRateUp.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucThreshFastRateUp.setDescription("Applies to `Fast' channels only. Configured change in rate causing an adslAtucRateChangeTrap. A trap is produced when: ChanCurrTxRate >= ChanPrevTxRate plus the value of this object. Set to `0' to disable.")
_AdslAtucThreshInterleaveRateUp_Type = Integer32
_AdslAtucThreshInterleaveRateUp_Object = MibTableColumn
adslAtucThreshInterleaveRateUp = _AdslAtucThreshInterleaveRateUp_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 8),
    _AdslAtucThreshInterleaveRateUp_Type()
)
adslAtucThreshInterleaveRateUp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucThreshInterleaveRateUp.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucThreshInterleaveRateUp.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucThreshInterleaveRateUp.setDescription("Applies to `Interleave' channels only. Configured change in rate causing an adslAtucRateChangeTrap. A trap is produced when: ChanCurrTxRate >= ChanPrevTxRate plus the value of this object. Set to `0' to disable.")
_AdslAtucThreshFastRateDown_Type = Integer32
_AdslAtucThreshFastRateDown_Object = MibTableColumn
adslAtucThreshFastRateDown = _AdslAtucThreshFastRateDown_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 9),
    _AdslAtucThreshFastRateDown_Type()
)
adslAtucThreshFastRateDown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucThreshFastRateDown.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucThreshFastRateDown.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucThreshFastRateDown.setDescription("Applies to `Fast' channels only. Configured change in rate causing an adslAtucRateChangeTrap. A trap is produced when: ChanCurrTxRate <= ChanPrevTxRate minus the value of this object. Set to `0' to disable.")
_AdslAtucThreshInterleaveRateDown_Type = Integer32
_AdslAtucThreshInterleaveRateDown_Object = MibTableColumn
adslAtucThreshInterleaveRateDown = _AdslAtucThreshInterleaveRateDown_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 10),
    _AdslAtucThreshInterleaveRateDown_Type()
)
adslAtucThreshInterleaveRateDown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucThreshInterleaveRateDown.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucThreshInterleaveRateDown.setUnits("bps")
if mibBuilder.loadTexts:
    adslAtucThreshInterleaveRateDown.setDescription("Applies to `Interleave' channels only. Configured change in rate causing an adslAtucRateChangeTrap. A trap is produced when: ChanCurrTxRate <= ChanPrevTxRate minus the value of this object. Set to `0' to disable.")


class _AdslAtucInitFailureTrapEnable_Type(Integer32):
    """Custom type adslAtucInitFailureTrapEnable based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_AdslAtucInitFailureTrapEnable_Type.__name__ = "Integer32"
_AdslAtucInitFailureTrapEnable_Object = MibTableColumn
adslAtucInitFailureTrapEnable = _AdslAtucInitFailureTrapEnable_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 11),
    _AdslAtucInitFailureTrapEnable_Type()
)
adslAtucInitFailureTrapEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAtucInitFailureTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucInitFailureTrapEnable.setDescription("Enables and disables the InitFailureTrap. This object is defaulted disable(2).")


class _AdslAturThresh15MinLofs_Type(Integer32):
    """Custom type adslAturThresh15MinLofs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_AdslAturThresh15MinLofs_Type.__name__ = "Integer32"
_AdslAturThresh15MinLofs_Object = MibTableColumn
adslAturThresh15MinLofs = _AdslAturThresh15MinLofs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 12),
    _AdslAturThresh15MinLofs_Type()
)
adslAturThresh15MinLofs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturThresh15MinLofs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturThresh15MinLofs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturThresh15MinLofs.setDescription("The number of Loss of Frame Seconds encountered by an ADSL interface within any given 15 minutes performance data collection period, which causes the SNMP agent to send an adslAtucPerfLofsThreshTrap. Limit of one trap will be sent for any one interval. A value of `0' will disable the trap.")


class _AdslAturThresh15MinLoss_Type(Integer32):
    """Custom type adslAturThresh15MinLoss based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_AdslAturThresh15MinLoss_Type.__name__ = "Integer32"
_AdslAturThresh15MinLoss_Object = MibTableColumn
adslAturThresh15MinLoss = _AdslAturThresh15MinLoss_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 13),
    _AdslAturThresh15MinLoss_Type()
)
adslAturThresh15MinLoss.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturThresh15MinLoss.setStatus("current")
if mibBuilder.loadTexts:
    adslAturThresh15MinLoss.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturThresh15MinLoss.setDescription("The number of Loss of Signal Seconds encountered by an ADSL interface within any given 15 minutes performance data collection period, which causes the SNMP agent to send an adslAtucPerfLossThreshTrap. Limit of one trap will be sent for any one interval. A value of `0' will disable the trap.")


class _AdslAturThresh15MinLprs_Type(Integer32):
    """Custom type adslAturThresh15MinLprs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_AdslAturThresh15MinLprs_Type.__name__ = "Integer32"
_AdslAturThresh15MinLprs_Object = MibTableColumn
adslAturThresh15MinLprs = _AdslAturThresh15MinLprs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 14),
    _AdslAturThresh15MinLprs_Type()
)
adslAturThresh15MinLprs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturThresh15MinLprs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturThresh15MinLprs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturThresh15MinLprs.setDescription("The number of Loss of Power Seconds encountered by an ADSL interface within any given 15 minutes performance data collection period, which causes the SNMP agent to send an adslAtucPerfLprsThreshTrap. Limit of one trap will be sent for any one interval. A value of `0' will disable the trap.")


class _AdslAturThresh15MinESs_Type(Integer32):
    """Custom type adslAturThresh15MinESs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 900),
    )


_AdslAturThresh15MinESs_Type.__name__ = "Integer32"
_AdslAturThresh15MinESs_Object = MibTableColumn
adslAturThresh15MinESs = _AdslAturThresh15MinESs_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 15),
    _AdslAturThresh15MinESs_Type()
)
adslAturThresh15MinESs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturThresh15MinESs.setStatus("current")
if mibBuilder.loadTexts:
    adslAturThresh15MinESs.setUnits("seconds")
if mibBuilder.loadTexts:
    adslAturThresh15MinESs.setDescription("The number of Errored Seconds encountered by an ADSL interface within any given 15 minutes performance data collection period, which causes the SNMP agent to send an adslAtucPerfESsThreshTrap. Limit of one trap will be sent for any one interval. A value of `0' will disable the trap.")
_AdslAturThreshFastRateUp_Type = Integer32
_AdslAturThreshFastRateUp_Object = MibTableColumn
adslAturThreshFastRateUp = _AdslAturThreshFastRateUp_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 16),
    _AdslAturThreshFastRateUp_Type()
)
adslAturThreshFastRateUp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturThreshFastRateUp.setStatus("current")
if mibBuilder.loadTexts:
    adslAturThreshFastRateUp.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturThreshFastRateUp.setDescription("Applies to `Fast' channels only. Configured change in rate causing an adslAtucRateChangeTrap. A trap is produced when: ChanCurrTxRate >= ChanPrevTxRate plus the value of this object. Set to `0' to disable.")
_AdslAturThreshInterleaveRateUp_Type = Integer32
_AdslAturThreshInterleaveRateUp_Object = MibTableColumn
adslAturThreshInterleaveRateUp = _AdslAturThreshInterleaveRateUp_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 17),
    _AdslAturThreshInterleaveRateUp_Type()
)
adslAturThreshInterleaveRateUp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturThreshInterleaveRateUp.setStatus("current")
if mibBuilder.loadTexts:
    adslAturThreshInterleaveRateUp.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturThreshInterleaveRateUp.setDescription("Applies to `Interleave' channels only. configured change in rate causing an adslAtucRateChangeTrap. A trap is produced when: ChanCurrTxRate >= ChanPrevTxRate plus the value of this object. Set to `0' to disable.")
_AdslAturThreshFastRateDown_Type = Integer32
_AdslAturThreshFastRateDown_Object = MibTableColumn
adslAturThreshFastRateDown = _AdslAturThreshFastRateDown_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 18),
    _AdslAturThreshFastRateDown_Type()
)
adslAturThreshFastRateDown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturThreshFastRateDown.setStatus("current")
if mibBuilder.loadTexts:
    adslAturThreshFastRateDown.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturThreshFastRateDown.setDescription("Applies to `Fast' channels only. Configured change in rate causing an adslAtucRateChangeTrap. A trap is produced when: ChanCurrTxRate <= ChanPrevTxRate minus the value of this object. Set to `0' to disable.")
_AdslAturThreshInterleaveRateDown_Type = Integer32
_AdslAturThreshInterleaveRateDown_Object = MibTableColumn
adslAturThreshInterleaveRateDown = _AdslAturThreshInterleaveRateDown_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 19),
    _AdslAturThreshInterleaveRateDown_Type()
)
adslAturThreshInterleaveRateDown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslAturThreshInterleaveRateDown.setStatus("current")
if mibBuilder.loadTexts:
    adslAturThreshInterleaveRateDown.setUnits("bps")
if mibBuilder.loadTexts:
    adslAturThreshInterleaveRateDown.setDescription("Applies to `Interleave' channels only. Configured change in rate causing an adslAtucRateChangeTrap. A trap is produced when: ChanCurrTxRate <= ChanPrevTxRate minus the value of this object. Set to `0' to disable.")
_AdslLineAlarmConfProfileRowStatus_Type = RowStatus
_AdslLineAlarmConfProfileRowStatus_Object = MibTableColumn
adslLineAlarmConfProfileRowStatus = _AdslLineAlarmConfProfileRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 15, 1, 20),
    _AdslLineAlarmConfProfileRowStatus_Type()
)
adslLineAlarmConfProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines. If the implementator of this MIB has chosen not to implement `dynamic assignment' of profiles, this object's MIN-ACCESS is read-only and its value is always to be `active'.")
_AdslLCSMib_ObjectIdentity = ObjectIdentity
adslLCSMib = _AdslLCSMib_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 1, 16)
)
_AdslTraps_ObjectIdentity = ObjectIdentity
adslTraps = _AdslTraps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2)
)
_AdslAtucTraps_ObjectIdentity = ObjectIdentity
adslAtucTraps = _AdslAtucTraps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 1)
)
_AdslAturTraps_ObjectIdentity = ObjectIdentity
adslAturTraps = _AdslAturTraps_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 2)
)
_AdslConformance_ObjectIdentity = ObjectIdentity
adslConformance = _AdslConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3)
)
_AdslGroups_ObjectIdentity = ObjectIdentity
adslGroups = _AdslGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1)
)
_AdslCompliances_ObjectIdentity = ObjectIdentity
adslCompliances = _AdslCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 2)
)

# Managed Objects groups

adslLineGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 1)
)
adslLineGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslLineCoding"),
        ("ADSL-LINE-MIB", "adslLineType"),
        ("ADSL-LINE-MIB", "adslLineSpecific"))
)
if mibBuilder.loadTexts:
    adslLineGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslLineGroup.setDescription("A collection of objects providing configuration information about an ADSL Line.")

adslPhysicalGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 2)
)
adslPhysicalGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucInvSerialNumber"),
        ("ADSL-LINE-MIB", "adslAtucInvVendorID"),
        ("ADSL-LINE-MIB", "adslAtucInvVersionNumber"),
        ("ADSL-LINE-MIB", "adslAtucCurrSnrMgn"),
        ("ADSL-LINE-MIB", "adslAtucCurrAtn"),
        ("ADSL-LINE-MIB", "adslAtucCurrStatus"),
        ("ADSL-LINE-MIB", "adslAtucCurrOutputPwr"),
        ("ADSL-LINE-MIB", "adslAtucCurrAttainableRate"),
        ("ADSL-LINE-MIB", "adslAturInvSerialNumber"),
        ("ADSL-LINE-MIB", "adslAturInvVendorID"),
        ("ADSL-LINE-MIB", "adslAturInvVersionNumber"),
        ("ADSL-LINE-MIB", "adslAturCurrSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturCurrAtn"),
        ("ADSL-LINE-MIB", "adslAturCurrStatus"),
        ("ADSL-LINE-MIB", "adslAturCurrOutputPwr"),
        ("ADSL-LINE-MIB", "adslAturCurrAttainableRate"))
)
if mibBuilder.loadTexts:
    adslPhysicalGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslPhysicalGroup.setDescription("A collection of objects providing physical configuration information of the ADSL Line.")

adslChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 3)
)
adslChannelGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucChanInterleaveDelay"),
        ("ADSL-LINE-MIB", "adslAtucChanCurrTxRate"),
        ("ADSL-LINE-MIB", "adslAtucChanPrevTxRate"),
        ("ADSL-LINE-MIB", "adslAtucChanCrcBlockLength"),
        ("ADSL-LINE-MIB", "adslAturChanInterleaveDelay"),
        ("ADSL-LINE-MIB", "adslAturChanCurrTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanPrevTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanCrcBlockLength"))
)
if mibBuilder.loadTexts:
    adslChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslChannelGroup.setDescription("A collection of objects providing configuration information about an ADSL channel.")

adslAtucPhysPerfRawCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 4)
)
adslAtucPhysPerfRawCounterGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucPerfLofs"),
        ("ADSL-LINE-MIB", "adslAtucPerfLoss"),
        ("ADSL-LINE-MIB", "adslAtucPerfLols"),
        ("ADSL-LINE-MIB", "adslAtucPerfLprs"),
        ("ADSL-LINE-MIB", "adslAtucPerfESs"),
        ("ADSL-LINE-MIB", "adslAtucPerfInits"))
)
if mibBuilder.loadTexts:
    adslAtucPhysPerfRawCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPhysPerfRawCounterGroup.setDescription("A collection of objects providing raw performance counts on an ADSL Line (ATU-C end).")

adslAtucPhysPerfIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 5)
)
adslAtucPhysPerfIntervalGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucPerfValidIntervals"),
        ("ADSL-LINE-MIB", "adslAtucPerfInvalidIntervals"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinLofs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinLoss"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinLols"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinLprs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinESs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinInits"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayLofs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayLoss"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayLols"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayLprs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayESs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayInits"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayMoniSecs"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayLofs"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayLoss"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayLols"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayLprs"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayESs"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayInits"),
        ("ADSL-LINE-MIB", "adslAtucIntervalLofs"),
        ("ADSL-LINE-MIB", "adslAtucIntervalLoss"),
        ("ADSL-LINE-MIB", "adslAtucIntervalLols"),
        ("ADSL-LINE-MIB", "adslAtucIntervalLprs"),
        ("ADSL-LINE-MIB", "adslAtucIntervalESs"),
        ("ADSL-LINE-MIB", "adslAtucIntervalInits"),
        ("ADSL-LINE-MIB", "adslAtucIntervalValidData"))
)
if mibBuilder.loadTexts:
    adslAtucPhysPerfIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucPhysPerfIntervalGroup.setDescription("A collection of objects providing current 15-minute, 1-day; and previous 1-day performance counts on ADSL Line (ATU-C end) .")

adslAturPhysPerfRawCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 6)
)
adslAturPhysPerfRawCounterGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAturPerfLofs"),
        ("ADSL-LINE-MIB", "adslAturPerfLoss"),
        ("ADSL-LINE-MIB", "adslAturPerfLprs"),
        ("ADSL-LINE-MIB", "adslAturPerfESs"))
)
if mibBuilder.loadTexts:
    adslAturPhysPerfRawCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPhysPerfRawCounterGroup.setDescription("A collection of objects providing raw performance counts on an ADSL Line (ATU-R end).")

adslAturPhysPerfIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 7)
)
adslAturPhysPerfIntervalGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAturPerfValidIntervals"),
        ("ADSL-LINE-MIB", "adslAturPerfInvalidIntervals"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinLofs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinLoss"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinLprs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinESs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayLofs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayLoss"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayLprs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayESs"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayMoniSecs"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayLofs"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayLoss"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayLprs"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayESs"),
        ("ADSL-LINE-MIB", "adslAturIntervalLofs"),
        ("ADSL-LINE-MIB", "adslAturIntervalLoss"),
        ("ADSL-LINE-MIB", "adslAturIntervalLprs"),
        ("ADSL-LINE-MIB", "adslAturIntervalESs"),
        ("ADSL-LINE-MIB", "adslAturIntervalValidData"))
)
if mibBuilder.loadTexts:
    adslAturPhysPerfIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPhysPerfIntervalGroup.setDescription("A collection of objects providing current 15-minute, 1-day; and previous 1-day performance counts on ADSL Line (ATU-R end).")

adslAtucChanPerformanceGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 8)
)
adslAtucChanPerformanceGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucChanReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfValidIntervals"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfInvalidIntervals"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayMoniSecs"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalValidData"))
)
if mibBuilder.loadTexts:
    adslAtucChanPerformanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAtucChanPerformanceGroup.setDescription("A collection of objects providing channel block performance information on an ADSL channel (ATU-C end).")

adslAturChanPerformanceGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 9)
)
adslAturChanPerformanceGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAturChanReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfValidIntervals"),
        ("ADSL-LINE-MIB", "adslAturChanPerfInvalidIntervals"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayMoniSecs"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalValidData"))
)
if mibBuilder.loadTexts:
    adslAturChanPerformanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChanPerformanceGroup.setDescription("A collection of objects providing channel block performance information on an ADSL channel (ATU-C end).")

adslLineProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 10)
)
adslLineProfileGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucConfRateMode"),
        ("ADSL-LINE-MIB", "adslAtucConfRateChanRatio"),
        ("ADSL-LINE-MIB", "adslAtucConfTargetSnrMgn"),
        ("ADSL-LINE-MIB", "adslAtucConfMaxSnrMgn"),
        ("ADSL-LINE-MIB", "adslAtucConfMinSnrMgn"),
        ("ADSL-LINE-MIB", "adslAtucConfDownshiftSnrMgn"),
        ("ADSL-LINE-MIB", "adslAtucConfUpshiftSnrMgn"),
        ("ADSL-LINE-MIB", "adslAtucConfMinUpshiftTime"),
        ("ADSL-LINE-MIB", "adslAtucConfMinDownshiftTime"),
        ("ADSL-LINE-MIB", "adslAtucChanConfFastMinTxRate"),
        ("ADSL-LINE-MIB", "adslAtucChanConfInterleaveMinTxRate"),
        ("ADSL-LINE-MIB", "adslAtucChanConfFastMaxTxRate"),
        ("ADSL-LINE-MIB", "adslAtucChanConfInterleaveMaxTxRate"),
        ("ADSL-LINE-MIB", "adslAtucChanConfMaxInterleaveDelay"),
        ("ADSL-LINE-MIB", "adslAturConfRateMode"),
        ("ADSL-LINE-MIB", "adslAturConfRateChanRatio"),
        ("ADSL-LINE-MIB", "adslAturConfTargetSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfMaxSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfMinSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfDownshiftSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfUpshiftSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfMinUpshiftTime"),
        ("ADSL-LINE-MIB", "adslAturConfMinDownshiftTime"),
        ("ADSL-LINE-MIB", "adslAturChanConfFastMinTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanConfInterleaveMinTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanConfFastMaxTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanConfInterleaveMaxTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanConfMaxInterleaveDelay"))
)
if mibBuilder.loadTexts:
    adslLineProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslLineProfileGroup.setDescription("A collection of objects providing provisioning information about an ADSL Line.")

adslLineAlarmConfProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 11)
)
adslLineAlarmConfProfileGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucThresh15MinLofs"),
        ("ADSL-LINE-MIB", "adslAtucThresh15MinLoss"),
        ("ADSL-LINE-MIB", "adslAtucThresh15MinLols"),
        ("ADSL-LINE-MIB", "adslAtucThresh15MinLprs"),
        ("ADSL-LINE-MIB", "adslAtucThresh15MinESs"),
        ("ADSL-LINE-MIB", "adslAtucThreshFastRateUp"),
        ("ADSL-LINE-MIB", "adslAtucThreshInterleaveRateUp"),
        ("ADSL-LINE-MIB", "adslAtucThreshFastRateDown"),
        ("ADSL-LINE-MIB", "adslAtucThreshInterleaveRateDown"),
        ("ADSL-LINE-MIB", "adslAtucInitFailureTrapEnable"),
        ("ADSL-LINE-MIB", "adslAturThresh15MinLofs"),
        ("ADSL-LINE-MIB", "adslAturThresh15MinLoss"),
        ("ADSL-LINE-MIB", "adslAturThresh15MinLprs"),
        ("ADSL-LINE-MIB", "adslAturThresh15MinESs"),
        ("ADSL-LINE-MIB", "adslAturThreshFastRateUp"),
        ("ADSL-LINE-MIB", "adslAturThreshInterleaveRateUp"),
        ("ADSL-LINE-MIB", "adslAturThreshFastRateDown"),
        ("ADSL-LINE-MIB", "adslAturThreshInterleaveRateDown"))
)
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslLineAlarmConfProfileGroup.setDescription("A collection of objects providing alarm provisioning information about an ADSL Line.")

adslLineProfileControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 12)
)
adslLineProfileControlGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslLineConfProfile"),
        ("ADSL-LINE-MIB", "adslLineAlarmConfProfile"),
        ("ADSL-LINE-MIB", "adslLineConfProfileRowStatus"),
        ("ADSL-LINE-MIB", "adslLineAlarmConfProfileRowStatus"))
)
if mibBuilder.loadTexts:
    adslLineProfileControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslLineProfileControlGroup.setDescription("A collection of objects providing profile control for the ADSL system.")

adslAturLineGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 14)
)
adslAturLineGroup.setObjects(
    ("ADSL-LINE-MIB", "adslLineCoding")
)
if mibBuilder.loadTexts:
    adslAturLineGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturLineGroup.setDescription("A collection of objects providing configuration information about an ADSL Line on the ATU-R side.")

adslAturPhysicalGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 15)
)
adslAturPhysicalGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucInvVendorID"),
        ("ADSL-LINE-MIB", "adslAtucInvVersionNumber"),
        ("ADSL-LINE-MIB", "adslAtucCurrOutputPwr"),
        ("ADSL-LINE-MIB", "adslAtucCurrAttainableRate"),
        ("ADSL-LINE-MIB", "adslAturInvSerialNumber"),
        ("ADSL-LINE-MIB", "adslAturInvVendorID"),
        ("ADSL-LINE-MIB", "adslAturInvVersionNumber"),
        ("ADSL-LINE-MIB", "adslAturCurrSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturCurrAtn"),
        ("ADSL-LINE-MIB", "adslAturCurrStatus"),
        ("ADSL-LINE-MIB", "adslAturCurrOutputPwr"),
        ("ADSL-LINE-MIB", "adslAturCurrAttainableRate"))
)
if mibBuilder.loadTexts:
    adslAturPhysicalGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturPhysicalGroup.setDescription("A collection of objects providing physical configuration information of the ADSL Line on the ATU-R side.")

adslAturChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 16)
)
adslAturChannelGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucChanInterleaveDelay"),
        ("ADSL-LINE-MIB", "adslAtucChanCurrTxRate"),
        ("ADSL-LINE-MIB", "adslAtucChanPrevTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanInterleaveDelay"),
        ("ADSL-LINE-MIB", "adslAturChanCurrTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanPrevTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanCrcBlockLength"))
)
if mibBuilder.loadTexts:
    adslAturChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturChannelGroup.setDescription("A collection of objects providing configuration information about an ADSL channel on the ATU-R side.")

adslAturAtucPhysPerfRawCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 17)
)
adslAturAtucPhysPerfRawCounterGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucPerfLofs"),
        ("ADSL-LINE-MIB", "adslAtucPerfLoss"),
        ("ADSL-LINE-MIB", "adslAtucPerfESs"),
        ("ADSL-LINE-MIB", "adslAtucPerfInits"))
)
if mibBuilder.loadTexts:
    adslAturAtucPhysPerfRawCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturAtucPhysPerfRawCounterGroup.setDescription("A collection of objects providing raw performance counts on an ADSL Line (ATU-C end) provided by the ATU-R agent.")

adslAturAtucPhysPerfIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 18)
)
adslAturAtucPhysPerfIntervalGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucPerfValidIntervals"),
        ("ADSL-LINE-MIB", "adslAtucPerfInvalidIntervals"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinLofs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinLoss"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinESs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr15MinInits"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayLofs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayLoss"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayESs"),
        ("ADSL-LINE-MIB", "adslAtucPerfCurr1DayInits"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayMoniSecs"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayLofs"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayLoss"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayESs"),
        ("ADSL-LINE-MIB", "adslAtucPerfPrev1DayInits"),
        ("ADSL-LINE-MIB", "adslAtucIntervalLofs"),
        ("ADSL-LINE-MIB", "adslAtucIntervalLoss"),
        ("ADSL-LINE-MIB", "adslAtucIntervalESs"),
        ("ADSL-LINE-MIB", "adslAtucIntervalInits"),
        ("ADSL-LINE-MIB", "adslAtucIntervalValidData"))
)
if mibBuilder.loadTexts:
    adslAturAtucPhysPerfIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturAtucPhysPerfIntervalGroup.setDescription("A collection of objects providing current 15-minute, 1-day; and previous 1-day performance counts on ADSL Line (ATU-C end) provided by the ATU-R agent.")

adslAturAturPhysPerfRawCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 19)
)
adslAturAturPhysPerfRawCounterGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAturPerfLofs"),
        ("ADSL-LINE-MIB", "adslAturPerfLoss"),
        ("ADSL-LINE-MIB", "adslAturPerfLprs"),
        ("ADSL-LINE-MIB", "adslAturPerfESs"))
)
if mibBuilder.loadTexts:
    adslAturAturPhysPerfRawCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturAturPhysPerfRawCounterGroup.setDescription("A collection of objects providing raw performance counts on an ADSL Line (ATU-R end) provided by the ATU-R agent.")

adslAturAturPhysPerfIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 20)
)
adslAturAturPhysPerfIntervalGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAturPerfValidIntervals"),
        ("ADSL-LINE-MIB", "adslAturPerfInvalidIntervals"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinLofs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinLoss"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinLprs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr15MinESs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayLofs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayLoss"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayLprs"),
        ("ADSL-LINE-MIB", "adslAturPerfCurr1DayESs"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayMoniSecs"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayLofs"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayLoss"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayLprs"),
        ("ADSL-LINE-MIB", "adslAturPerfPrev1DayESs"),
        ("ADSL-LINE-MIB", "adslAturIntervalLofs"),
        ("ADSL-LINE-MIB", "adslAturIntervalLoss"),
        ("ADSL-LINE-MIB", "adslAturIntervalLprs"),
        ("ADSL-LINE-MIB", "adslAturIntervalESs"),
        ("ADSL-LINE-MIB", "adslAturIntervalValidData"))
)
if mibBuilder.loadTexts:
    adslAturAturPhysPerfIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturAturPhysPerfIntervalGroup.setDescription("A collection of objects providing current 15-minute, 1-day; and previous 1-day performance counts on ADSL Line (ATU-R end) provided by the ATU-R agent.")

adslAturAtucChanPerformanceGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 21)
)
adslAturAtucChanPerformanceGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucChanReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr15MinUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfCurr1DayUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayMoniSecs"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfPrev1DayUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfValidIntervals"),
        ("ADSL-LINE-MIB", "adslAtucChanPerfInvalidIntervals"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAtucChanIntervalValidData"))
)
if mibBuilder.loadTexts:
    adslAturAtucChanPerformanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturAtucChanPerformanceGroup.setDescription("A collection of objects providing channel block performance information on an ADSL channel (ATU-C end) provided by the ATU-R agent.")

adslAturAturChanPerformanceGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 22)
)
adslAturAturChanPerformanceGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAturChanReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfValidIntervals"),
        ("ADSL-LINE-MIB", "adslAturChanPerfInvalidIntervals"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr15MinUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayTimeElapsed"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfCurr1DayUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayMoniSecs"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanPerfPrev1DayUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalReceivedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalTransmittedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalCorrectedBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalUncorrectBlks"),
        ("ADSL-LINE-MIB", "adslAturChanIntervalValidData"))
)
if mibBuilder.loadTexts:
    adslAturAturChanPerformanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturAturChanPerformanceGroup.setDescription("A collection of objects providing channel block performance information on an ADSL channel (ATU-R end) provided by the ATU-R agent.")

adslAturLineProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 23)
)
adslAturLineProfileGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAturConfRateMode"),
        ("ADSL-LINE-MIB", "adslAturConfRateChanRatio"),
        ("ADSL-LINE-MIB", "adslAturConfTargetSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfMaxSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfMinSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfDownshiftSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfUpshiftSnrMgn"),
        ("ADSL-LINE-MIB", "adslAturConfMinUpshiftTime"),
        ("ADSL-LINE-MIB", "adslAturConfMinDownshiftTime"),
        ("ADSL-LINE-MIB", "adslAturChanConfFastMinTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanConfInterleaveMinTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanConfFastMaxTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanConfInterleaveMaxTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanConfMaxInterleaveDelay"))
)
if mibBuilder.loadTexts:
    adslAturLineProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturLineProfileGroup.setDescription("A collection of objects providing provisioning information about an ADSL Line by the ATU-R agent.")

adslAturLineAlarmConfProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 24)
)
adslAturLineAlarmConfProfileGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucThresh15MinLofs"),
        ("ADSL-LINE-MIB", "adslAtucThresh15MinLoss"),
        ("ADSL-LINE-MIB", "adslAtucThresh15MinESs"),
        ("ADSL-LINE-MIB", "adslAtucThreshFastRateUp"),
        ("ADSL-LINE-MIB", "adslAtucThreshInterleaveRateUp"),
        ("ADSL-LINE-MIB", "adslAtucThreshFastRateDown"),
        ("ADSL-LINE-MIB", "adslAtucThreshInterleaveRateDown"),
        ("ADSL-LINE-MIB", "adslAtucInitFailureTrapEnable"),
        ("ADSL-LINE-MIB", "adslAturThresh15MinLofs"),
        ("ADSL-LINE-MIB", "adslAturThresh15MinLoss"),
        ("ADSL-LINE-MIB", "adslAturThresh15MinLprs"),
        ("ADSL-LINE-MIB", "adslAturThresh15MinESs"),
        ("ADSL-LINE-MIB", "adslAturThreshFastRateUp"),
        ("ADSL-LINE-MIB", "adslAturThreshInterleaveRateUp"),
        ("ADSL-LINE-MIB", "adslAturThreshFastRateDown"),
        ("ADSL-LINE-MIB", "adslAturThreshInterleaveRateDown"))
)
if mibBuilder.loadTexts:
    adslAturLineAlarmConfProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturLineAlarmConfProfileGroup.setDescription("A collection of objects providing alarm provisioning information about an ADSL Line provided by the ATU-R agent.")

adslAturLineProfileControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 1, 25)
)
adslAturLineProfileControlGroup.setObjects(
      *(("ADSL-LINE-MIB", "adslLineAlarmConfProfile"),
        ("ADSL-LINE-MIB", "adslLineAlarmConfProfileRowStatus"))
)
if mibBuilder.loadTexts:
    adslAturLineProfileControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    adslAturLineProfileControlGroup.setDescription("A collection of objects providing profile control for the ADSL system by the ATU-R agent.")


# Notification objects

adslAtucPerfLofsThreshTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 1, 0, 1)
)
adslAtucPerfLofsThreshTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAtucThresh15MinLofs")
)
if mibBuilder.loadTexts:
    adslAtucPerfLofsThreshTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAtucPerfLofsThreshTrap.setDescription("Loss of Framing 15-minute interval threshold reached.")

adslAtucPerfLossThreshTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 1, 0, 2)
)
adslAtucPerfLossThreshTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAtucThresh15MinLoss")
)
if mibBuilder.loadTexts:
    adslAtucPerfLossThreshTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAtucPerfLossThreshTrap.setDescription("Loss of Signal 15-minute interval threshold reached.")

adslAtucPerfLprsThreshTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 1, 0, 3)
)
adslAtucPerfLprsThreshTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAtucThresh15MinLprs")
)
if mibBuilder.loadTexts:
    adslAtucPerfLprsThreshTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAtucPerfLprsThreshTrap.setDescription("Loss of Power 15-minute interval threshold reached.")

adslAtucPerfESsThreshTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 1, 0, 4)
)
adslAtucPerfESsThreshTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAtucThresh15MinESs")
)
if mibBuilder.loadTexts:
    adslAtucPerfESsThreshTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAtucPerfESsThreshTrap.setDescription("Errored Second 15-minute interval threshold reached.")

adslAtucRateChangeTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 1, 0, 5)
)
adslAtucRateChangeTrap.setObjects(
      *(("ADSL-LINE-MIB", "adslAtucChanCurrTxRate"),
        ("ADSL-LINE-MIB", "adslAtucChanPrevTxRate"))
)
if mibBuilder.loadTexts:
    adslAtucRateChangeTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAtucRateChangeTrap.setDescription("The ATUCs transmit rate has changed (RADSL mode only)")

adslAtucPerfLolsThreshTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 1, 0, 6)
)
adslAtucPerfLolsThreshTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAtucThresh15MinLols")
)
if mibBuilder.loadTexts:
    adslAtucPerfLolsThreshTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAtucPerfLolsThreshTrap.setDescription("Loss of Link 15-minute interval threshold reached.")

adslAtucInitFailureTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 1, 0, 7)
)
adslAtucInitFailureTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAtucCurrStatus")
)
if mibBuilder.loadTexts:
    adslAtucInitFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAtucInitFailureTrap.setDescription("ATUC initialization failed. See adslAtucCurrStatus for potential reasons.")

adslAturPerfLofsThreshTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 2, 0, 1)
)
adslAturPerfLofsThreshTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAturThresh15MinLofs")
)
if mibBuilder.loadTexts:
    adslAturPerfLofsThreshTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAturPerfLofsThreshTrap.setDescription("Loss of Framing 15-minute interval threshold reached.")

adslAturPerfLossThreshTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 2, 0, 2)
)
adslAturPerfLossThreshTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAturThresh15MinLoss")
)
if mibBuilder.loadTexts:
    adslAturPerfLossThreshTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAturPerfLossThreshTrap.setDescription("Loss of Signal 15-minute interval threshold reached.")

adslAturPerfLprsThreshTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 2, 0, 3)
)
adslAturPerfLprsThreshTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAturThresh15MinLprs")
)
if mibBuilder.loadTexts:
    adslAturPerfLprsThreshTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAturPerfLprsThreshTrap.setDescription("Loss of Power 15-minute interval threshold reached.")

adslAturPerfESsThreshTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 2, 0, 4)
)
adslAturPerfESsThreshTrap.setObjects(
    ("ADSL-LINE-MIB", "adslAturThresh15MinESs")
)
if mibBuilder.loadTexts:
    adslAturPerfESsThreshTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAturPerfESsThreshTrap.setDescription("Errored Second 15-minute interval threshold reached.")

adslAturRateChangeTrap = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 2, 2, 0, 5)
)
adslAturRateChangeTrap.setObjects(
      *(("ADSL-LINE-MIB", "adslAturChanCurrTxRate"),
        ("ADSL-LINE-MIB", "adslAturChanPrevTxRate"))
)
if mibBuilder.loadTexts:
    adslAturRateChangeTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslAturRateChangeTrap.setDescription("The ATURs transmit rate has changed (RADSL mode only)")


# Notifications groups


# Agent capabilities


# Module compliance

adslLineMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 2, 1)
)
adslLineMibCompliance.setObjects(
      *(("ADSL-LINE-MIB", "adslLineGroup"),
        ("ADSL-LINE-MIB", "adslPhysicalGroup"),
        ("ADSL-LINE-MIB", "adslChannelGroup"),
        ("ADSL-LINE-MIB", "adslAtucPhysPerfIntervalGroup"),
        ("ADSL-LINE-MIB", "adslAturPhysPerfIntervalGroup"),
        ("ADSL-LINE-MIB", "adslLineProfileGroup"),
        ("ADSL-LINE-MIB", "adslLineAlarmConfProfileGroup"),
        ("ADSL-LINE-MIB", "adslLineProfileControlGroup"),
        ("ADSL-LINE-MIB", "adslAtucPhysPerfRawCounterGroup"),
        ("ADSL-LINE-MIB", "adslAturPhysPerfRawCounterGroup"),
        ("ADSL-LINE-MIB", "adslAtucChanPerformanceGroup"),
        ("ADSL-LINE-MIB", "adslAturChanPerformanceGroup"))
)
if mibBuilder.loadTexts:
    adslLineMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslLineMibCompliance.setDescription("The compliance statement for SNMP entities which have ADSL interfaces.")

adslLineMibAturCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 94, 1, 3, 2, 2)
)
adslLineMibAturCompliance.setObjects(
      *(("ADSL-LINE-MIB", "adslAturLineGroup"),
        ("ADSL-LINE-MIB", "adslAturPhysicalGroup"),
        ("ADSL-LINE-MIB", "adslAturChannelGroup"),
        ("ADSL-LINE-MIB", "adslAturAtucPhysPerfIntervalGroup"),
        ("ADSL-LINE-MIB", "adslAturAturPhysPerfIntervalGroup"),
        ("ADSL-LINE-MIB", "adslAturLineProfileGroup"),
        ("ADSL-LINE-MIB", "adslAturLineAlarmConfProfileGroup"),
        ("ADSL-LINE-MIB", "adslAturLineProfileControlGroup"),
        ("ADSL-LINE-MIB", "adslAturAtucPhysPerfRawCounterGroup"),
        ("ADSL-LINE-MIB", "adslAturAturPhysPerfRawCounterGroup"),
        ("ADSL-LINE-MIB", "adslAturAtucChanPerformanceGroup"),
        ("ADSL-LINE-MIB", "adslAturAturChanPerformanceGroup"))
)
if mibBuilder.loadTexts:
    adslLineMibAturCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    adslLineMibAturCompliance.setDescription("The compliance statement for SNMP entities which manage ADSL ATU-R interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ADSL-LINE-MIB",
    **{"AdslLineProfileName": AdslLineProfileName,
       "adslMIB": adslMIB,
       "adslLineMib": adslLineMib,
       "adslMibObjects": adslMibObjects,
       "adslLineTable": adslLineTable,
       "adslLineEntry": adslLineEntry,
       "adslLineCoding": adslLineCoding,
       "adslLineType": adslLineType,
       "adslLineSpecific": adslLineSpecific,
       "adslLineConfProfile": adslLineConfProfile,
       "adslLineAlarmConfProfile": adslLineAlarmConfProfile,
       "adslAtucPhysTable": adslAtucPhysTable,
       "adslAtucPhysEntry": adslAtucPhysEntry,
       "adslAtucInvSerialNumber": adslAtucInvSerialNumber,
       "adslAtucInvVendorID": adslAtucInvVendorID,
       "adslAtucInvVersionNumber": adslAtucInvVersionNumber,
       "adslAtucCurrSnrMgn": adslAtucCurrSnrMgn,
       "adslAtucCurrAtn": adslAtucCurrAtn,
       "adslAtucCurrStatus": adslAtucCurrStatus,
       "adslAtucCurrOutputPwr": adslAtucCurrOutputPwr,
       "adslAtucCurrAttainableRate": adslAtucCurrAttainableRate,
       "adslAturPhysTable": adslAturPhysTable,
       "adslAturPhysEntry": adslAturPhysEntry,
       "adslAturInvSerialNumber": adslAturInvSerialNumber,
       "adslAturInvVendorID": adslAturInvVendorID,
       "adslAturInvVersionNumber": adslAturInvVersionNumber,
       "adslAturCurrSnrMgn": adslAturCurrSnrMgn,
       "adslAturCurrAtn": adslAturCurrAtn,
       "adslAturCurrStatus": adslAturCurrStatus,
       "adslAturCurrOutputPwr": adslAturCurrOutputPwr,
       "adslAturCurrAttainableRate": adslAturCurrAttainableRate,
       "adslAtucChanTable": adslAtucChanTable,
       "adslAtucChanEntry": adslAtucChanEntry,
       "adslAtucChanInterleaveDelay": adslAtucChanInterleaveDelay,
       "adslAtucChanCurrTxRate": adslAtucChanCurrTxRate,
       "adslAtucChanPrevTxRate": adslAtucChanPrevTxRate,
       "adslAtucChanCrcBlockLength": adslAtucChanCrcBlockLength,
       "adslAturChanTable": adslAturChanTable,
       "adslAturChanEntry": adslAturChanEntry,
       "adslAturChanInterleaveDelay": adslAturChanInterleaveDelay,
       "adslAturChanCurrTxRate": adslAturChanCurrTxRate,
       "adslAturChanPrevTxRate": adslAturChanPrevTxRate,
       "adslAturChanCrcBlockLength": adslAturChanCrcBlockLength,
       "adslAtucPerfDataTable": adslAtucPerfDataTable,
       "adslAtucPerfDataEntry": adslAtucPerfDataEntry,
       "adslAtucPerfLofs": adslAtucPerfLofs,
       "adslAtucPerfLoss": adslAtucPerfLoss,
       "adslAtucPerfLols": adslAtucPerfLols,
       "adslAtucPerfLprs": adslAtucPerfLprs,
       "adslAtucPerfESs": adslAtucPerfESs,
       "adslAtucPerfInits": adslAtucPerfInits,
       "adslAtucPerfValidIntervals": adslAtucPerfValidIntervals,
       "adslAtucPerfInvalidIntervals": adslAtucPerfInvalidIntervals,
       "adslAtucPerfCurr15MinTimeElapsed": adslAtucPerfCurr15MinTimeElapsed,
       "adslAtucPerfCurr15MinLofs": adslAtucPerfCurr15MinLofs,
       "adslAtucPerfCurr15MinLoss": adslAtucPerfCurr15MinLoss,
       "adslAtucPerfCurr15MinLols": adslAtucPerfCurr15MinLols,
       "adslAtucPerfCurr15MinLprs": adslAtucPerfCurr15MinLprs,
       "adslAtucPerfCurr15MinESs": adslAtucPerfCurr15MinESs,
       "adslAtucPerfCurr15MinInits": adslAtucPerfCurr15MinInits,
       "adslAtucPerfCurr1DayTimeElapsed": adslAtucPerfCurr1DayTimeElapsed,
       "adslAtucPerfCurr1DayLofs": adslAtucPerfCurr1DayLofs,
       "adslAtucPerfCurr1DayLoss": adslAtucPerfCurr1DayLoss,
       "adslAtucPerfCurr1DayLols": adslAtucPerfCurr1DayLols,
       "adslAtucPerfCurr1DayLprs": adslAtucPerfCurr1DayLprs,
       "adslAtucPerfCurr1DayESs": adslAtucPerfCurr1DayESs,
       "adslAtucPerfCurr1DayInits": adslAtucPerfCurr1DayInits,
       "adslAtucPerfPrev1DayMoniSecs": adslAtucPerfPrev1DayMoniSecs,
       "adslAtucPerfPrev1DayLofs": adslAtucPerfPrev1DayLofs,
       "adslAtucPerfPrev1DayLoss": adslAtucPerfPrev1DayLoss,
       "adslAtucPerfPrev1DayLols": adslAtucPerfPrev1DayLols,
       "adslAtucPerfPrev1DayLprs": adslAtucPerfPrev1DayLprs,
       "adslAtucPerfPrev1DayESs": adslAtucPerfPrev1DayESs,
       "adslAtucPerfPrev1DayInits": adslAtucPerfPrev1DayInits,
       "adslAturPerfDataTable": adslAturPerfDataTable,
       "adslAturPerfDataEntry": adslAturPerfDataEntry,
       "adslAturPerfLofs": adslAturPerfLofs,
       "adslAturPerfLoss": adslAturPerfLoss,
       "adslAturPerfLprs": adslAturPerfLprs,
       "adslAturPerfESs": adslAturPerfESs,
       "adslAturPerfValidIntervals": adslAturPerfValidIntervals,
       "adslAturPerfInvalidIntervals": adslAturPerfInvalidIntervals,
       "adslAturPerfCurr15MinTimeElapsed": adslAturPerfCurr15MinTimeElapsed,
       "adslAturPerfCurr15MinLofs": adslAturPerfCurr15MinLofs,
       "adslAturPerfCurr15MinLoss": adslAturPerfCurr15MinLoss,
       "adslAturPerfCurr15MinLprs": adslAturPerfCurr15MinLprs,
       "adslAturPerfCurr15MinESs": adslAturPerfCurr15MinESs,
       "adslAturPerfCurr1DayTimeElapsed": adslAturPerfCurr1DayTimeElapsed,
       "adslAturPerfCurr1DayLofs": adslAturPerfCurr1DayLofs,
       "adslAturPerfCurr1DayLoss": adslAturPerfCurr1DayLoss,
       "adslAturPerfCurr1DayLprs": adslAturPerfCurr1DayLprs,
       "adslAturPerfCurr1DayESs": adslAturPerfCurr1DayESs,
       "adslAturPerfPrev1DayMoniSecs": adslAturPerfPrev1DayMoniSecs,
       "adslAturPerfPrev1DayLofs": adslAturPerfPrev1DayLofs,
       "adslAturPerfPrev1DayLoss": adslAturPerfPrev1DayLoss,
       "adslAturPerfPrev1DayLprs": adslAturPerfPrev1DayLprs,
       "adslAturPerfPrev1DayESs": adslAturPerfPrev1DayESs,
       "adslAtucIntervalTable": adslAtucIntervalTable,
       "adslAtucIntervalEntry": adslAtucIntervalEntry,
       "adslAtucIntervalNumber": adslAtucIntervalNumber,
       "adslAtucIntervalLofs": adslAtucIntervalLofs,
       "adslAtucIntervalLoss": adslAtucIntervalLoss,
       "adslAtucIntervalLols": adslAtucIntervalLols,
       "adslAtucIntervalLprs": adslAtucIntervalLprs,
       "adslAtucIntervalESs": adslAtucIntervalESs,
       "adslAtucIntervalInits": adslAtucIntervalInits,
       "adslAtucIntervalValidData": adslAtucIntervalValidData,
       "adslAturIntervalTable": adslAturIntervalTable,
       "adslAturIntervalEntry": adslAturIntervalEntry,
       "adslAturIntervalNumber": adslAturIntervalNumber,
       "adslAturIntervalLofs": adslAturIntervalLofs,
       "adslAturIntervalLoss": adslAturIntervalLoss,
       "adslAturIntervalLprs": adslAturIntervalLprs,
       "adslAturIntervalESs": adslAturIntervalESs,
       "adslAturIntervalValidData": adslAturIntervalValidData,
       "adslAtucChanPerfDataTable": adslAtucChanPerfDataTable,
       "adslAtucChanPerfDataEntry": adslAtucChanPerfDataEntry,
       "adslAtucChanReceivedBlks": adslAtucChanReceivedBlks,
       "adslAtucChanTransmittedBlks": adslAtucChanTransmittedBlks,
       "adslAtucChanCorrectedBlks": adslAtucChanCorrectedBlks,
       "adslAtucChanUncorrectBlks": adslAtucChanUncorrectBlks,
       "adslAtucChanPerfValidIntervals": adslAtucChanPerfValidIntervals,
       "adslAtucChanPerfInvalidIntervals": adslAtucChanPerfInvalidIntervals,
       "adslAtucChanPerfCurr15MinTimeElapsed": adslAtucChanPerfCurr15MinTimeElapsed,
       "adslAtucChanPerfCurr15MinReceivedBlks": adslAtucChanPerfCurr15MinReceivedBlks,
       "adslAtucChanPerfCurr15MinTransmittedBlks": adslAtucChanPerfCurr15MinTransmittedBlks,
       "adslAtucChanPerfCurr15MinCorrectedBlks": adslAtucChanPerfCurr15MinCorrectedBlks,
       "adslAtucChanPerfCurr15MinUncorrectBlks": adslAtucChanPerfCurr15MinUncorrectBlks,
       "adslAtucChanPerfCurr1DayTimeElapsed": adslAtucChanPerfCurr1DayTimeElapsed,
       "adslAtucChanPerfCurr1DayReceivedBlks": adslAtucChanPerfCurr1DayReceivedBlks,
       "adslAtucChanPerfCurr1DayTransmittedBlks": adslAtucChanPerfCurr1DayTransmittedBlks,
       "adslAtucChanPerfCurr1DayCorrectedBlks": adslAtucChanPerfCurr1DayCorrectedBlks,
       "adslAtucChanPerfCurr1DayUncorrectBlks": adslAtucChanPerfCurr1DayUncorrectBlks,
       "adslAtucChanPerfPrev1DayMoniSecs": adslAtucChanPerfPrev1DayMoniSecs,
       "adslAtucChanPerfPrev1DayReceivedBlks": adslAtucChanPerfPrev1DayReceivedBlks,
       "adslAtucChanPerfPrev1DayTransmittedBlks": adslAtucChanPerfPrev1DayTransmittedBlks,
       "adslAtucChanPerfPrev1DayCorrectedBlks": adslAtucChanPerfPrev1DayCorrectedBlks,
       "adslAtucChanPerfPrev1DayUncorrectBlks": adslAtucChanPerfPrev1DayUncorrectBlks,
       "adslAturChanPerfDataTable": adslAturChanPerfDataTable,
       "adslAturChanPerfDataEntry": adslAturChanPerfDataEntry,
       "adslAturChanReceivedBlks": adslAturChanReceivedBlks,
       "adslAturChanTransmittedBlks": adslAturChanTransmittedBlks,
       "adslAturChanCorrectedBlks": adslAturChanCorrectedBlks,
       "adslAturChanUncorrectBlks": adslAturChanUncorrectBlks,
       "adslAturChanPerfValidIntervals": adslAturChanPerfValidIntervals,
       "adslAturChanPerfInvalidIntervals": adslAturChanPerfInvalidIntervals,
       "adslAturChanPerfCurr15MinTimeElapsed": adslAturChanPerfCurr15MinTimeElapsed,
       "adslAturChanPerfCurr15MinReceivedBlks": adslAturChanPerfCurr15MinReceivedBlks,
       "adslAturChanPerfCurr15MinTransmittedBlks": adslAturChanPerfCurr15MinTransmittedBlks,
       "adslAturChanPerfCurr15MinCorrectedBlks": adslAturChanPerfCurr15MinCorrectedBlks,
       "adslAturChanPerfCurr15MinUncorrectBlks": adslAturChanPerfCurr15MinUncorrectBlks,
       "adslAturChanPerfCurr1DayTimeElapsed": adslAturChanPerfCurr1DayTimeElapsed,
       "adslAturChanPerfCurr1DayReceivedBlks": adslAturChanPerfCurr1DayReceivedBlks,
       "adslAturChanPerfCurr1DayTransmittedBlks": adslAturChanPerfCurr1DayTransmittedBlks,
       "adslAturChanPerfCurr1DayCorrectedBlks": adslAturChanPerfCurr1DayCorrectedBlks,
       "adslAturChanPerfCurr1DayUncorrectBlks": adslAturChanPerfCurr1DayUncorrectBlks,
       "adslAturChanPerfPrev1DayMoniSecs": adslAturChanPerfPrev1DayMoniSecs,
       "adslAturChanPerfPrev1DayReceivedBlks": adslAturChanPerfPrev1DayReceivedBlks,
       "adslAturChanPerfPrev1DayTransmittedBlks": adslAturChanPerfPrev1DayTransmittedBlks,
       "adslAturChanPerfPrev1DayCorrectedBlks": adslAturChanPerfPrev1DayCorrectedBlks,
       "adslAturChanPerfPrev1DayUncorrectBlks": adslAturChanPerfPrev1DayUncorrectBlks,
       "adslAtucChanIntervalTable": adslAtucChanIntervalTable,
       "adslAtucChanIntervalEntry": adslAtucChanIntervalEntry,
       "adslAtucChanIntervalNumber": adslAtucChanIntervalNumber,
       "adslAtucChanIntervalReceivedBlks": adslAtucChanIntervalReceivedBlks,
       "adslAtucChanIntervalTransmittedBlks": adslAtucChanIntervalTransmittedBlks,
       "adslAtucChanIntervalCorrectedBlks": adslAtucChanIntervalCorrectedBlks,
       "adslAtucChanIntervalUncorrectBlks": adslAtucChanIntervalUncorrectBlks,
       "adslAtucChanIntervalValidData": adslAtucChanIntervalValidData,
       "adslAturChanIntervalTable": adslAturChanIntervalTable,
       "adslAturChanIntervalEntry": adslAturChanIntervalEntry,
       "adslAturChanIntervalNumber": adslAturChanIntervalNumber,
       "adslAturChanIntervalReceivedBlks": adslAturChanIntervalReceivedBlks,
       "adslAturChanIntervalTransmittedBlks": adslAturChanIntervalTransmittedBlks,
       "adslAturChanIntervalCorrectedBlks": adslAturChanIntervalCorrectedBlks,
       "adslAturChanIntervalUncorrectBlks": adslAturChanIntervalUncorrectBlks,
       "adslAturChanIntervalValidData": adslAturChanIntervalValidData,
       "adslLineConfProfileTable": adslLineConfProfileTable,
       "adslLineConfProfileEntry": adslLineConfProfileEntry,
       "adslLineConfProfileName": adslLineConfProfileName,
       "adslAtucConfRateMode": adslAtucConfRateMode,
       "adslAtucConfRateChanRatio": adslAtucConfRateChanRatio,
       "adslAtucConfTargetSnrMgn": adslAtucConfTargetSnrMgn,
       "adslAtucConfMaxSnrMgn": adslAtucConfMaxSnrMgn,
       "adslAtucConfMinSnrMgn": adslAtucConfMinSnrMgn,
       "adslAtucConfDownshiftSnrMgn": adslAtucConfDownshiftSnrMgn,
       "adslAtucConfUpshiftSnrMgn": adslAtucConfUpshiftSnrMgn,
       "adslAtucConfMinUpshiftTime": adslAtucConfMinUpshiftTime,
       "adslAtucConfMinDownshiftTime": adslAtucConfMinDownshiftTime,
       "adslAtucChanConfFastMinTxRate": adslAtucChanConfFastMinTxRate,
       "adslAtucChanConfInterleaveMinTxRate": adslAtucChanConfInterleaveMinTxRate,
       "adslAtucChanConfFastMaxTxRate": adslAtucChanConfFastMaxTxRate,
       "adslAtucChanConfInterleaveMaxTxRate": adslAtucChanConfInterleaveMaxTxRate,
       "adslAtucChanConfMaxInterleaveDelay": adslAtucChanConfMaxInterleaveDelay,
       "adslAturConfRateMode": adslAturConfRateMode,
       "adslAturConfRateChanRatio": adslAturConfRateChanRatio,
       "adslAturConfTargetSnrMgn": adslAturConfTargetSnrMgn,
       "adslAturConfMaxSnrMgn": adslAturConfMaxSnrMgn,
       "adslAturConfMinSnrMgn": adslAturConfMinSnrMgn,
       "adslAturConfDownshiftSnrMgn": adslAturConfDownshiftSnrMgn,
       "adslAturConfUpshiftSnrMgn": adslAturConfUpshiftSnrMgn,
       "adslAturConfMinUpshiftTime": adslAturConfMinUpshiftTime,
       "adslAturConfMinDownshiftTime": adslAturConfMinDownshiftTime,
       "adslAturChanConfFastMinTxRate": adslAturChanConfFastMinTxRate,
       "adslAturChanConfInterleaveMinTxRate": adslAturChanConfInterleaveMinTxRate,
       "adslAturChanConfFastMaxTxRate": adslAturChanConfFastMaxTxRate,
       "adslAturChanConfInterleaveMaxTxRate": adslAturChanConfInterleaveMaxTxRate,
       "adslAturChanConfMaxInterleaveDelay": adslAturChanConfMaxInterleaveDelay,
       "adslLineConfProfileRowStatus": adslLineConfProfileRowStatus,
       "adslLineAlarmConfProfileTable": adslLineAlarmConfProfileTable,
       "adslLineAlarmConfProfileEntry": adslLineAlarmConfProfileEntry,
       "adslLineAlarmConfProfileName": adslLineAlarmConfProfileName,
       "adslAtucThresh15MinLofs": adslAtucThresh15MinLofs,
       "adslAtucThresh15MinLoss": adslAtucThresh15MinLoss,
       "adslAtucThresh15MinLols": adslAtucThresh15MinLols,
       "adslAtucThresh15MinLprs": adslAtucThresh15MinLprs,
       "adslAtucThresh15MinESs": adslAtucThresh15MinESs,
       "adslAtucThreshFastRateUp": adslAtucThreshFastRateUp,
       "adslAtucThreshInterleaveRateUp": adslAtucThreshInterleaveRateUp,
       "adslAtucThreshFastRateDown": adslAtucThreshFastRateDown,
       "adslAtucThreshInterleaveRateDown": adslAtucThreshInterleaveRateDown,
       "adslAtucInitFailureTrapEnable": adslAtucInitFailureTrapEnable,
       "adslAturThresh15MinLofs": adslAturThresh15MinLofs,
       "adslAturThresh15MinLoss": adslAturThresh15MinLoss,
       "adslAturThresh15MinLprs": adslAturThresh15MinLprs,
       "adslAturThresh15MinESs": adslAturThresh15MinESs,
       "adslAturThreshFastRateUp": adslAturThreshFastRateUp,
       "adslAturThreshInterleaveRateUp": adslAturThreshInterleaveRateUp,
       "adslAturThreshFastRateDown": adslAturThreshFastRateDown,
       "adslAturThreshInterleaveRateDown": adslAturThreshInterleaveRateDown,
       "adslLineAlarmConfProfileRowStatus": adslLineAlarmConfProfileRowStatus,
       "adslLCSMib": adslLCSMib,
       "adslTraps": adslTraps,
       "adslAtucTraps": adslAtucTraps,
       "adslAtucPerfLofsThreshTrap": adslAtucPerfLofsThreshTrap,
       "adslAtucPerfLossThreshTrap": adslAtucPerfLossThreshTrap,
       "adslAtucPerfLprsThreshTrap": adslAtucPerfLprsThreshTrap,
       "adslAtucPerfESsThreshTrap": adslAtucPerfESsThreshTrap,
       "adslAtucRateChangeTrap": adslAtucRateChangeTrap,
       "adslAtucPerfLolsThreshTrap": adslAtucPerfLolsThreshTrap,
       "adslAtucInitFailureTrap": adslAtucInitFailureTrap,
       "adslAturTraps": adslAturTraps,
       "adslAturPerfLofsThreshTrap": adslAturPerfLofsThreshTrap,
       "adslAturPerfLossThreshTrap": adslAturPerfLossThreshTrap,
       "adslAturPerfLprsThreshTrap": adslAturPerfLprsThreshTrap,
       "adslAturPerfESsThreshTrap": adslAturPerfESsThreshTrap,
       "adslAturRateChangeTrap": adslAturRateChangeTrap,
       "adslConformance": adslConformance,
       "adslGroups": adslGroups,
       "adslLineGroup": adslLineGroup,
       "adslPhysicalGroup": adslPhysicalGroup,
       "adslChannelGroup": adslChannelGroup,
       "adslAtucPhysPerfRawCounterGroup": adslAtucPhysPerfRawCounterGroup,
       "adslAtucPhysPerfIntervalGroup": adslAtucPhysPerfIntervalGroup,
       "adslAturPhysPerfRawCounterGroup": adslAturPhysPerfRawCounterGroup,
       "adslAturPhysPerfIntervalGroup": adslAturPhysPerfIntervalGroup,
       "adslAtucChanPerformanceGroup": adslAtucChanPerformanceGroup,
       "adslAturChanPerformanceGroup": adslAturChanPerformanceGroup,
       "adslLineProfileGroup": adslLineProfileGroup,
       "adslLineAlarmConfProfileGroup": adslLineAlarmConfProfileGroup,
       "adslLineProfileControlGroup": adslLineProfileControlGroup,
       "adslAturLineGroup": adslAturLineGroup,
       "adslAturPhysicalGroup": adslAturPhysicalGroup,
       "adslAturChannelGroup": adslAturChannelGroup,
       "adslAturAtucPhysPerfRawCounterGroup": adslAturAtucPhysPerfRawCounterGroup,
       "adslAturAtucPhysPerfIntervalGroup": adslAturAtucPhysPerfIntervalGroup,
       "adslAturAturPhysPerfRawCounterGroup": adslAturAturPhysPerfRawCounterGroup,
       "adslAturAturPhysPerfIntervalGroup": adslAturAturPhysPerfIntervalGroup,
       "adslAturAtucChanPerformanceGroup": adslAturAtucChanPerformanceGroup,
       "adslAturAturChanPerformanceGroup": adslAturAturChanPerformanceGroup,
       "adslAturLineProfileGroup": adslAturLineProfileGroup,
       "adslAturLineAlarmConfProfileGroup": adslAturLineAlarmConfProfileGroup,
       "adslAturLineProfileControlGroup": adslAturLineProfileControlGroup,
       "adslCompliances": adslCompliances,
       "adslLineMibCompliance": adslLineMibCompliance,
       "adslLineMibAturCompliance": adslLineMibAturCompliance}
)
