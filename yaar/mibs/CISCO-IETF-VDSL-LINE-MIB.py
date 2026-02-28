# SNMP MIB module (CISCO-IETF-VDSL-LINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-VDSL-LINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:22 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoIetfVdslMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 87)
)
if mibBuilder.loadTexts:
    ciscoIetfVdslMIB.setRevisions(
        ("2002-04-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIetfVdslMIB.setLastUpdated("200204180000Z")
if mibBuilder.loadTexts:
    ciscoIetfVdslMIB.setOrganization("Cisco Systems")
if mibBuilder.loadTexts:
    ciscoIetfVdslMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-2900lre@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfVdslMIB.setDescription("The MIB module defining objects for the management of a pair of VDSL modems at each end of the VDSL line. Each VDSL line has an entry in an ifTable. An agent may reside at either end of the VDSL line however the MIB is designed to require no management communication between them beyond that inherent in the low-level VDSL line protocol. The agent may monitor and control this protocol for its needs. VDSL lines may support optional Fast or Interleaved channels. If these are supported, additional entries corresponding to the supported channels must be created in the ifTable. Thus a VDSL line that supports both channels will have three entries in the ifTable, one for each physical, fast, and interleaved, whose ifType values are equal to vdsl(97), fast(125), and interleaved(124), respectively. The ifStackTable is used to represent the relationship between the entries. Naming Conventions: Vtuc -- (VTUC) modem at near (Central) end of line Vtur -- (VTUR) modem at Remote end of line Vtu -- One of either Vtuc or Vtur Curr -- Current Prev -- Previous Atn -- Attenuation ES -- Errored Second. LCS -- Line Code Specific Lof -- Loss of Frame Lol -- Loss of Link Los -- Loss of Signal Lpr -- Loss of Power xyzs -- interval of Seconds in which xyz occurs (e.g., xyz=Lof, Los, Lpr) Max -- Maximum Mgn -- Margin Min -- Minimum Psd -- Power Spectral Density Snr -- Signal to Noise Ratio Tx -- Transmit Blks -- Blocks, a data unit, see cvdslVtuXChanCrcBlockLength ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CVdslLineCodingType(TextualConvention, Integer32):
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
        *(("other", 1),
          ("mcm", 2),
          ("scm", 3))
    )

    if mibBuilder.loadTexts:
        description = "This data type is used as the syntax for the VDSL Line Code."


class CVdslLineEntity(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("vtuc", 1),
          ("vtur", 2))
    )

    if mibBuilder.loadTexts:
        description = "Identifies a modem as being either Vtuc or Vtur. A VDSL line consists of two modems, a Vtuc and a Vtur."


# MIB Managed Objects in the order of their OIDs

_CvdslLineMib_ObjectIdentity = ObjectIdentity
cvdslLineMib = _CvdslLineMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1)
)
_CvdslNotifications_ObjectIdentity = ObjectIdentity
cvdslNotifications = _CvdslNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 0)
)
_CvdslMibObjects_ObjectIdentity = ObjectIdentity
cvdslMibObjects = _CvdslMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1)
)
_CvdslLineTable_Object = MibTable
cvdslLineTable = _CvdslLineTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvdslLineTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineTable.setDescription("This table includes common attributes describing both ends of the line. It is required for all VDSL physical interfaces. VDSL physical interfaces are those ifEntries where ifType is equal to vdsl(97).")
_CvdslLineEntry_Object = MibTableRow
cvdslLineEntry = _CvdslLineEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 1, 1)
)
cvdslLineEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvdslLineEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineEntry.setDescription("An entry in the cvdslLineTable.")
_CvdslLineCoding_Type = CVdslLineCodingType
_CvdslLineCoding_Object = MibTableColumn
cvdslLineCoding = _CvdslLineCoding_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 1, 1, 1),
    _CvdslLineCoding_Type()
)
cvdslLineCoding.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslLineCoding.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineCoding.setDescription("Specifies the VDSL coding type used on this line.")


class _CvdslLineType_Type(Integer32):
    """Custom type cvdslLineType based on Integer32"""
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
          ("slowOnly", 3),
          ("either", 4),
          ("both", 5))
    )


_CvdslLineType_Type.__name__ = "Integer32"
_CvdslLineType_Object = MibTableColumn
cvdslLineType = _CvdslLineType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 1, 1, 2),
    _CvdslLineType_Type()
)
cvdslLineType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslLineType.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineType.setDescription("Defines the type of VDSL physical line entity that exists, by defining whether and how the line is channelized. If the line is channelized, the value will be other than noChannel(1). This object defines which channel type(s) are supported. In the case that the line is channelized, the manager can use the ifStackTable to determine the ifIndex for the associated channel(s).")
_CvdslLineConfProfile_Type = Integer32
_CvdslLineConfProfile_Object = MibTableColumn
cvdslLineConfProfile = _CvdslLineConfProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 1, 1, 3),
    _CvdslLineConfProfile_Type()
)
cvdslLineConfProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvdslLineConfProfile.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineConfProfile.setDescription("The value of this object identifies the rows in the VDSL Line Configuration Profile Table, ( cvdslLineConfProfileTable ), which apply for this VDSL line, and channels if applicable.")
_CvdslLineAlarmConfProfile_Type = Integer32
_CvdslLineAlarmConfProfile_Object = MibTableColumn
cvdslLineAlarmConfProfile = _CvdslLineAlarmConfProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 1, 1, 4),
    _CvdslLineAlarmConfProfile_Type()
)
cvdslLineAlarmConfProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfile.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfile.setDescription("The value of this object identifies the rows in the VDSL Line Alarm Configuration Profile Table, ( cvdslLineAlarmConfProfileTable ), which apply to this VDSL line, and channels if applicable.")
_CvdslPhysTable_Object = MibTable
cvdslPhysTable = _CvdslPhysTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cvdslPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslPhysTable.setDescription("This table provides one row for each Vtu. Each row contains the Physical Layer Parameters table for that Vtu. VDSL physical interfaces are those ifEntries where ifType is equal to vdsl(97).")
_CvdslPhysEntry_Object = MibTableRow
cvdslPhysEntry = _CvdslPhysEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1)
)
cvdslPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
)
if mibBuilder.loadTexts:
    cvdslPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslPhysEntry.setDescription("An entry in the cvdslPhysTable.")
_CvdslPhysSide_Type = CVdslLineEntity
_CvdslPhysSide_Object = MibTableColumn
cvdslPhysSide = _CvdslPhysSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1, 1),
    _CvdslPhysSide_Type()
)
cvdslPhysSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvdslPhysSide.setStatus("current")
if mibBuilder.loadTexts:
    cvdslPhysSide.setDescription("Identifies whether the modem is the Vtuc or Vtur.")


class _CvdslInvSerialNumber_Type(SnmpAdminString):
    """Custom type cvdslInvSerialNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CvdslInvSerialNumber_Type.__name__ = "SnmpAdminString"
_CvdslInvSerialNumber_Object = MibTableColumn
cvdslInvSerialNumber = _CvdslInvSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1, 2),
    _CvdslInvSerialNumber_Type()
)
cvdslInvSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslInvSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvdslInvSerialNumber.setDescription("The vendor specific string that identifies the vendor equipment.")


class _CvdslInvVendorID_Type(SnmpAdminString):
    """Custom type cvdslInvVendorID based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CvdslInvVendorID_Type.__name__ = "SnmpAdminString"
_CvdslInvVendorID_Object = MibTableColumn
cvdslInvVendorID = _CvdslInvVendorID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1, 3),
    _CvdslInvVendorID_Type()
)
cvdslInvVendorID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslInvVendorID.setStatus("current")
if mibBuilder.loadTexts:
    cvdslInvVendorID.setDescription("The vendor ID code is a copy of the binary vendor identification field defined by the PHY[10] and expressed as readable characters.")


class _CvdslInvVersionNumber_Type(SnmpAdminString):
    """Custom type cvdslInvVersionNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CvdslInvVersionNumber_Type.__name__ = "SnmpAdminString"
_CvdslInvVersionNumber_Object = MibTableColumn
cvdslInvVersionNumber = _CvdslInvVersionNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1, 4),
    _CvdslInvVersionNumber_Type()
)
cvdslInvVersionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslInvVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvdslInvVersionNumber.setDescription("The vendor specific version number sent by this Vtu as part of the initialization messages. It is a copy of the binary version number field defined by the PHY[10] and expressed as readable characters.")


class _CvdslCurrSnrMgn_Type(Integer32):
    """Custom type cvdslCurrSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-640, 640),
    )


_CvdslCurrSnrMgn_Type.__name__ = "Integer32"
_CvdslCurrSnrMgn_Object = MibTableColumn
cvdslCurrSnrMgn = _CvdslCurrSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1, 5),
    _CvdslCurrSnrMgn_Type()
)
cvdslCurrSnrMgn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslCurrSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cvdslCurrSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cvdslCurrSnrMgn.setDescription("Noise Margin as seen by this Vtu with respect to its received signal in tenth dB.")


class _CvdslCurrAtn_Type(Gauge32):
    """Custom type cvdslCurrAtn based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 630),
    )


_CvdslCurrAtn_Type.__name__ = "Gauge32"
_CvdslCurrAtn_Object = MibTableColumn
cvdslCurrAtn = _CvdslCurrAtn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1, 6),
    _CvdslCurrAtn_Type()
)
cvdslCurrAtn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslCurrAtn.setStatus("current")
if mibBuilder.loadTexts:
    cvdslCurrAtn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cvdslCurrAtn.setDescription("Measured difference in the total power transmitted by the peer Vtu and the total power received by this Vtu.")


class _CvdslCurrStatus_Type(Bits):
    """Custom type cvdslCurrStatus based on Bits"""
    namedValues = NamedValues(
        *(("noDefect", 0),
          ("lossOfFraming", 1),
          ("lossOfSignal", 2),
          ("lossOfPower", 3),
          ("lossOfSignalQuality", 4),
          ("lossOfLink", 5),
          ("dataInitFailure", 6),
          ("configInitFailure", 7),
          ("protocolInitFailure", 8),
          ("noPeerVtuPresent", 9))
    )

_CvdslCurrStatus_Type.__name__ = "Bits"
_CvdslCurrStatus_Object = MibTableColumn
cvdslCurrStatus = _CvdslCurrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1, 7),
    _CvdslCurrStatus_Type()
)
cvdslCurrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslCurrStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslCurrStatus.setDescription("Indicates current state of the Vtu line. This is a bit-map of possible conditions. The various bit positions are: 0 noDefect There no defects on the line 1 lossOfFraming Vtu failure due to not receiving valid frame. 2 lossOfSignal Vtu failure due to not receiving signal. 3 lossOfPower Vtu failure due to loss of power. 4 lossOfSignalQuality Loss of Signal Quality is declared when the Noise Margin falls below the Minimum Noise Margin, or the bit-error-rate exceeds 10^-7. 5 lossOfLink Vtu failure due to inability to link with peer Vtu. 6 dataInitFailure Vtu failure during initialization due to bit errors corrupting startup exchange data. 7 configInitFailure Vtu failure during initialization due to peer Vtu not able to support requested configuration. 8 protocolInitFailure Vtu failure during initialization due to incompatible protocol used by the peer Vtu. 9 noPeerVtuPresent Vtu failure during initialization due to no activation sequence detected from peer Vtu. This is intended to supplement ifOperStatus.")


class _CvdslCurrOutputPwr_Type(Integer32):
    """Custom type cvdslCurrOutputPwr based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-310, 310),
    )


_CvdslCurrOutputPwr_Type.__name__ = "Integer32"
_CvdslCurrOutputPwr_Object = MibTableColumn
cvdslCurrOutputPwr = _CvdslCurrOutputPwr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1, 8),
    _CvdslCurrOutputPwr_Type()
)
cvdslCurrOutputPwr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslCurrOutputPwr.setStatus("current")
if mibBuilder.loadTexts:
    cvdslCurrOutputPwr.setUnits("tenth dBm")
if mibBuilder.loadTexts:
    cvdslCurrOutputPwr.setDescription("Measured total output power transmitted by this ATU. This is the measurement that was reported during the last activation sequence.")
_CvdslCurrAttainableRate_Type = Gauge32
_CvdslCurrAttainableRate_Object = MibTableColumn
cvdslCurrAttainableRate = _CvdslCurrAttainableRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 2, 1, 9),
    _CvdslCurrAttainableRate_Type()
)
cvdslCurrAttainableRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslCurrAttainableRate.setStatus("current")
if mibBuilder.loadTexts:
    cvdslCurrAttainableRate.setUnits("bps")
if mibBuilder.loadTexts:
    cvdslCurrAttainableRate.setDescription("Indicates the maximum currently attainable data rate by the Vtu. This value will be equal or greater than the current line rate.")
_CvdslChanTable_Object = MibTable
cvdslChanTable = _CvdslChanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cvdslChanTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslChanTable.setDescription("This table provides one row for each Vtu channel. VDSL channel interfaces are those ifEntries where ifType is equal to interleave(124) or fast(125).")
_CvdslChanEntry_Object = MibTableRow
cvdslChanEntry = _CvdslChanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 3, 1)
)
cvdslChanEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
)
if mibBuilder.loadTexts:
    cvdslChanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslChanEntry.setDescription("An entry in the cvdslChanTable.")
_CvdslChanInterleaveDelay_Type = Gauge32
_CvdslChanInterleaveDelay_Object = MibTableColumn
cvdslChanInterleaveDelay = _CvdslChanInterleaveDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 3, 1, 1),
    _CvdslChanInterleaveDelay_Type()
)
cvdslChanInterleaveDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslChanInterleaveDelay.setStatus("current")
if mibBuilder.loadTexts:
    cvdslChanInterleaveDelay.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    cvdslChanInterleaveDelay.setDescription("Interleave Delay for this channel. Interleave delay applies only to the interleave (slow) channel and defines the mapping (relative spacing) between subsequent input bytes at the interleaver input and their placement in the bit stream at the interleaver output. Larger numbers provide greater separation between consecutive input bytes in the output bit stream allowing for improved impulse noise immunity at the expense of payload latency. In the case where the ifType is fast(125), the object is not instantiated.")
_CvdslChanCrcBlockLength_Type = Gauge32
_CvdslChanCrcBlockLength_Object = MibTableColumn
cvdslChanCrcBlockLength = _CvdslChanCrcBlockLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 3, 1, 2),
    _CvdslChanCrcBlockLength_Type()
)
cvdslChanCrcBlockLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvdslChanCrcBlockLength.setStatus("current")
if mibBuilder.loadTexts:
    cvdslChanCrcBlockLength.setUnits("byte")
if mibBuilder.loadTexts:
    cvdslChanCrcBlockLength.setDescription("Indicates the length of the channel data-block on which the CRC operates.")
_CvdslLineConfProfileTable_Object = MibTable
cvdslLineConfProfileTable = _CvdslLineConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 8)
)
if mibBuilder.loadTexts:
    cvdslLineConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineConfProfileTable.setDescription("This table contains information on the VDSL line configuration. One entry in this table reflects a profile defined by a manager which can be used to configure the VDSL line.")
_CvdslLineConfProfileEntry_Object = MibTableRow
cvdslLineConfProfileEntry = _CvdslLineConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 8, 1)
)
cvdslLineConfProfileEntry.setIndexNames(
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileIndex"),
)
if mibBuilder.loadTexts:
    cvdslLineConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineConfProfileEntry.setDescription("Each entry consists of a list of parameters that represents the configuration of a VDSL modem. A default profile with an index of 1 will always exist and its parameters will be set to vendor specific values, unless otherwise specified in this document.")


class _CvdslLineConfProfileIndex_Type(Integer32):
    """Custom type cvdslLineConfProfileIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslLineConfProfileIndex_Type.__name__ = "Integer32"
_CvdslLineConfProfileIndex_Object = MibTableColumn
cvdslLineConfProfileIndex = _CvdslLineConfProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 8, 1, 1),
    _CvdslLineConfProfileIndex_Type()
)
cvdslLineConfProfileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvdslLineConfProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineConfProfileIndex.setDescription("This object is used by the line configuration table in order to identify a row in that table. The system will always provide a default profile whose value is 1.")


class _CvdslLineConfProfileName_Type(SnmpAdminString):
    """Custom type cvdslLineConfProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CvdslLineConfProfileName_Type.__name__ = "SnmpAdminString"
_CvdslLineConfProfileName_Object = MibTableColumn
cvdslLineConfProfileName = _CvdslLineConfProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 8, 1, 2),
    _CvdslLineConfProfileName_Type()
)
cvdslLineConfProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslLineConfProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineConfProfileName.setDescription("The name for this profile as specified by a user.")


class _CvdslLineConfTargetSnrMgn_Type(Integer32):
    """Custom type cvdslLineConfTargetSnrMgn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 310),
    )


_CvdslLineConfTargetSnrMgn_Type.__name__ = "Integer32"
_CvdslLineConfTargetSnrMgn_Object = MibTableColumn
cvdslLineConfTargetSnrMgn = _CvdslLineConfTargetSnrMgn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 8, 1, 3),
    _CvdslLineConfTargetSnrMgn_Type()
)
cvdslLineConfTargetSnrMgn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslLineConfTargetSnrMgn.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineConfTargetSnrMgn.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cvdslLineConfTargetSnrMgn.setDescription("Configured Target Signal/Noise Margin. This is the Noise Margin the modem must achieve with a BER of 10-7 or better to successfully complete initialization.")


class _CvdslLineConfTxSpeed_Type(Integer32):
    """Custom type cvdslLineConfTxSpeed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslLineConfTxSpeed_Type.__name__ = "Integer32"
_CvdslLineConfTxSpeed_Object = MibTableColumn
cvdslLineConfTxSpeed = _CvdslLineConfTxSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 8, 1, 4),
    _CvdslLineConfTxSpeed_Type()
)
cvdslLineConfTxSpeed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslLineConfTxSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineConfTxSpeed.setUnits("bits per second")
if mibBuilder.loadTexts:
    cvdslLineConfTxSpeed.setDescription("Transmit speed for this modem. The corresponding modem on the other end of the VDSL line will have an equal cvdslLineConfRxSpeed value.")


class _CvdslLineConfRxSpeed_Type(Integer32):
    """Custom type cvdslLineConfRxSpeed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslLineConfRxSpeed_Type.__name__ = "Integer32"
_CvdslLineConfRxSpeed_Object = MibTableColumn
cvdslLineConfRxSpeed = _CvdslLineConfRxSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 8, 1, 5),
    _CvdslLineConfRxSpeed_Type()
)
cvdslLineConfRxSpeed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslLineConfRxSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineConfRxSpeed.setUnits("bits per second")
if mibBuilder.loadTexts:
    cvdslLineConfRxSpeed.setDescription("Receive speed for this modem. The corresponding modem on the other end of the VDSL line will have an equal cvdslLineConfTxSpeed value.")
_CvdslLineConfProfileRowStatus_Type = RowStatus
_CvdslLineConfProfileRowStatus_Object = MibTableColumn
cvdslLineConfProfileRowStatus = _CvdslLineConfProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 8, 1, 6),
    _CvdslLineConfProfileRowStatus_Type()
)
cvdslLineConfProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslLineConfProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineConfProfileRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines. The DEFVAL profile cannot be deleted.")
_CvdslLineMCMConfProfileTable_Object = MibTable
cvdslLineMCMConfProfileTable = _CvdslLineMCMConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 9)
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTable.setDescription("This table contains information on the VDSL line configuration. One entry in this table reflects a profile defined by a manager which can be used to configure the VDSL line.")
_CvdslLineMCMConfProfileEntry_Object = MibTableRow
cvdslLineMCMConfProfileEntry = _CvdslLineMCMConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 9, 1)
)
cvdslLineMCMConfProfileEntry.setIndexNames(
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileIndex"),
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileEntry.setDescription("Each entry consists of a list of parameters that represents the configuration of a multiple carrier modulation VDSL modem. A default profile with an index of 1 will always exist and its parameters will be set to vendor specific values, unless otherwise specified in this document.")


class _CvdslMCMConfProfileTxWindowLength_Type(Integer32):
    """Custom type cvdslMCMConfProfileTxWindowLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CvdslMCMConfProfileTxWindowLength_Type.__name__ = "Integer32"
_CvdslMCMConfProfileTxWindowLength_Object = MibTableColumn
cvdslMCMConfProfileTxWindowLength = _CvdslMCMConfProfileTxWindowLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 9, 1, 1),
    _CvdslMCMConfProfileTxWindowLength_Type()
)
cvdslMCMConfProfileTxWindowLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxWindowLength.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxWindowLength.setUnits("samples")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxWindowLength.setDescription("Specifies the length of the transmit window, counted in samples at the sampling rate corresponding to the negotiated value of N.")
_CvdslMCMConfProfileRowStatus_Type = RowStatus
_CvdslMCMConfProfileRowStatus_Object = MibTableColumn
cvdslMCMConfProfileRowStatus = _CvdslMCMConfProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 9, 1, 2),
    _CvdslMCMConfProfileRowStatus_Type()
)
cvdslMCMConfProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines.")
_CvdslLineMCMConfProfileTxBandTable_Object = MibTable
cvdslLineMCMConfProfileTxBandTable = _CvdslLineMCMConfProfileTxBandTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 10)
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTxBandTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTxBandTable.setDescription("This table contains transmit band descriptor configuration information for a VDSL line. Each entry in this table reflects the configuration for one of possibly many bands with a multiple carrier modulation (MCM) VDSL line. These entries are defined by a manager and can be used to configure the VDSL line.")
_CvdslLineMCMConfProfileTxBandEntry_Object = MibTableRow
cvdslLineMCMConfProfileTxBandEntry = _CvdslLineMCMConfProfileTxBandEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 10, 1)
)
cvdslLineMCMConfProfileTxBandEntry.setIndexNames(
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileIndex"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileTxBandNumber"),
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTxBandEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTxBandEntry.setDescription("Each entry consists of a transmit band descriptor, which is defined by a start and a stop tone index. A default profile with an index of 1 will always exist and its parameters will be set to vendor specific values, unless otherwise specified in this document.")


class _CvdslMCMConfProfileTxBandNumber_Type(Integer32):
    """Custom type cvdslMCMConfProfileTxBandNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileTxBandNumber_Type.__name__ = "Integer32"
_CvdslMCMConfProfileTxBandNumber_Object = MibTableColumn
cvdslMCMConfProfileTxBandNumber = _CvdslMCMConfProfileTxBandNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 10, 1, 1),
    _CvdslMCMConfProfileTxBandNumber_Type()
)
cvdslMCMConfProfileTxBandNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxBandNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxBandNumber.setDescription("The index for this band descriptor entry.")


class _CvdslMCMConfProfileTxBandStart_Type(Integer32):
    """Custom type cvdslMCMConfProfileTxBandStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileTxBandStart_Type.__name__ = "Integer32"
_CvdslMCMConfProfileTxBandStart_Object = MibTableColumn
cvdslMCMConfProfileTxBandStart = _CvdslMCMConfProfileTxBandStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 10, 1, 2),
    _CvdslMCMConfProfileTxBandStart_Type()
)
cvdslMCMConfProfileTxBandStart.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxBandStart.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxBandStart.setDescription("Start tone index for this band.")


class _CvdslMCMConfProfileTxBandStop_Type(Integer32):
    """Custom type cvdslMCMConfProfileTxBandStop based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileTxBandStop_Type.__name__ = "Integer32"
_CvdslMCMConfProfileTxBandStop_Object = MibTableColumn
cvdslMCMConfProfileTxBandStop = _CvdslMCMConfProfileTxBandStop_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 10, 1, 3),
    _CvdslMCMConfProfileTxBandStop_Type()
)
cvdslMCMConfProfileTxBandStop.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxBandStop.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxBandStop.setDescription("Stop tone index for this band.")
_CvdslMCMConfProfileTxBandRowStatus_Type = RowStatus
_CvdslMCMConfProfileTxBandRowStatus_Object = MibTableColumn
cvdslMCMConfProfileTxBandRowStatus = _CvdslMCMConfProfileTxBandRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 10, 1, 4),
    _CvdslMCMConfProfileTxBandRowStatus_Type()
)
cvdslMCMConfProfileTxBandRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxBandRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxBandRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines.")
_CvdslLineMCMConfProfileRxBandTable_Object = MibTable
cvdslLineMCMConfProfileRxBandTable = _CvdslLineMCMConfProfileRxBandTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 11)
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileRxBandTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileRxBandTable.setDescription("This table contains receive band descriptor configuration information for a VDSL line. Each entry in this table reflects the configuration for one of possibly many bands with a multiple carrier modulation (MCM) VDSL line. These entries are defined by a manager and can be used to configure the VDSL line.")
_CvdslLineMCMConfProfileRxBandEntry_Object = MibTableRow
cvdslLineMCMConfProfileRxBandEntry = _CvdslLineMCMConfProfileRxBandEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 11, 1)
)
cvdslLineMCMConfProfileRxBandEntry.setIndexNames(
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileIndex"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileRxBandNumber"),
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileRxBandEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileRxBandEntry.setDescription("Each entry consists of a transmit band descriptor, which defines the start and stop bands and the power spectral density (PSD) for that band. A default profile with an index of 1 will always exist and its parameters will be set to vendor specific values, unless otherwise specified in this document.")


class _CvdslMCMConfProfileRxBandNumber_Type(Integer32):
    """Custom type cvdslMCMConfProfileRxBandNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileRxBandNumber_Type.__name__ = "Integer32"
_CvdslMCMConfProfileRxBandNumber_Object = MibTableColumn
cvdslMCMConfProfileRxBandNumber = _CvdslMCMConfProfileRxBandNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 11, 1, 1),
    _CvdslMCMConfProfileRxBandNumber_Type()
)
cvdslMCMConfProfileRxBandNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRxBandNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRxBandNumber.setDescription("The index for this band descriptor entry.")


class _CvdslMCMConfProfileRxBandStart_Type(Integer32):
    """Custom type cvdslMCMConfProfileRxBandStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileRxBandStart_Type.__name__ = "Integer32"
_CvdslMCMConfProfileRxBandStart_Object = MibTableColumn
cvdslMCMConfProfileRxBandStart = _CvdslMCMConfProfileRxBandStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 11, 1, 2),
    _CvdslMCMConfProfileRxBandStart_Type()
)
cvdslMCMConfProfileRxBandStart.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRxBandStart.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRxBandStart.setDescription("Start tone index for this band.")


class _CvdslMCMConfProfileRxBandStop_Type(Integer32):
    """Custom type cvdslMCMConfProfileRxBandStop based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileRxBandStop_Type.__name__ = "Integer32"
_CvdslMCMConfProfileRxBandStop_Object = MibTableColumn
cvdslMCMConfProfileRxBandStop = _CvdslMCMConfProfileRxBandStop_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 11, 1, 3),
    _CvdslMCMConfProfileRxBandStop_Type()
)
cvdslMCMConfProfileRxBandStop.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRxBandStop.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRxBandStop.setDescription("Stop tone index for this band.")
_CvdslMCMConfProfileRxBandRowStatus_Type = RowStatus
_CvdslMCMConfProfileRxBandRowStatus_Object = MibTableColumn
cvdslMCMConfProfileRxBandRowStatus = _CvdslMCMConfProfileRxBandRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 11, 1, 4),
    _CvdslMCMConfProfileRxBandRowStatus_Type()
)
cvdslMCMConfProfileRxBandRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRxBandRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileRxBandRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines.")
_CvdslLineMCMConfProfileTxPSDTable_Object = MibTable
cvdslLineMCMConfProfileTxPSDTable = _CvdslLineMCMConfProfileTxPSDTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 12)
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTxPSDTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTxPSDTable.setDescription("This table contains transmit PSD mask descriptor configuration information for a VDSL line. Each entry in this table reflects the configuration for one tone within a multiple carrier modulation (MCM) VDSL line. These entries are defined by a manager and can be used to configure the VDSL line.")
_CvdslLineMCMConfProfileTxPSDEntry_Object = MibTableRow
cvdslLineMCMConfProfileTxPSDEntry = _CvdslLineMCMConfProfileTxPSDEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 12, 1)
)
cvdslLineMCMConfProfileTxPSDEntry.setIndexNames(
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileIndex"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileTxPSDNumber"),
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTxPSDEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileTxPSDEntry.setDescription("Each entry consists of a transmit PSD mask descriptor, which defines the power spectral density (PSD) for a tone. A default profile with an index of 1 will always exist and its parameters will be set to vendor specific values, unless otherwise specified in this document.")


class _CvdslMCMConfProfileTxPSDNumber_Type(Integer32):
    """Custom type cvdslMCMConfProfileTxPSDNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileTxPSDNumber_Type.__name__ = "Integer32"
_CvdslMCMConfProfileTxPSDNumber_Object = MibTableColumn
cvdslMCMConfProfileTxPSDNumber = _CvdslMCMConfProfileTxPSDNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 12, 1, 1),
    _CvdslMCMConfProfileTxPSDNumber_Type()
)
cvdslMCMConfProfileTxPSDNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxPSDNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxPSDNumber.setDescription("The index for this mask descriptor entry.")


class _CvdslMCMConfProfileTxPSDTone_Type(Integer32):
    """Custom type cvdslMCMConfProfileTxPSDTone based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileTxPSDTone_Type.__name__ = "Integer32"
_CvdslMCMConfProfileTxPSDTone_Object = MibTableColumn
cvdslMCMConfProfileTxPSDTone = _CvdslMCMConfProfileTxPSDTone_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 12, 1, 2),
    _CvdslMCMConfProfileTxPSDTone_Type()
)
cvdslMCMConfProfileTxPSDTone.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxPSDTone.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxPSDTone.setDescription("The tone index for which the PSD is being specified.")


class _CvdslMCMConfProfileTxPSDPSD_Type(Integer32):
    """Custom type cvdslMCMConfProfileTxPSDPSD based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileTxPSDPSD_Type.__name__ = "Integer32"
_CvdslMCMConfProfileTxPSDPSD_Object = MibTableColumn
cvdslMCMConfProfileTxPSDPSD = _CvdslMCMConfProfileTxPSDPSD_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 12, 1, 3),
    _CvdslMCMConfProfileTxPSDPSD_Type()
)
cvdslMCMConfProfileTxPSDPSD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxPSDPSD.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxPSDPSD.setUnits("0.5dB")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxPSDPSD.setDescription("Power Spectral Density level in steps of 0.5dB with an offset of -140dbm/Hz.")
_CvdslMCMConfProfileTxPSDRowStatus_Type = RowStatus
_CvdslMCMConfProfileTxPSDRowStatus_Object = MibTableColumn
cvdslMCMConfProfileTxPSDRowStatus = _CvdslMCMConfProfileTxPSDRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 12, 1, 4),
    _CvdslMCMConfProfileTxPSDRowStatus_Type()
)
cvdslMCMConfProfileTxPSDRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxPSDRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileTxPSDRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines.")
_CvdslLineMCMConfProfileMaxTxPSDTable_Object = MibTable
cvdslLineMCMConfProfileMaxTxPSDTable = _CvdslLineMCMConfProfileMaxTxPSDTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 13)
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileMaxTxPSDTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileMaxTxPSDTable.setDescription("This table contains transmit maximum PSD mask descriptor configuration information for a VDSL line. Each entry in this table reflects the configuration for one tone within a multiple carrier modulation (MCM) VDSL modem. These entries are defined by a manager and can be used to configure the VDSL line.")
_CvdslLineMCMConfProfileMaxTxPSDEntry_Object = MibTableRow
cvdslLineMCMConfProfileMaxTxPSDEntry = _CvdslLineMCMConfProfileMaxTxPSDEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 13, 1)
)
cvdslLineMCMConfProfileMaxTxPSDEntry.setIndexNames(
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileIndex"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileMaxTxPSDNumber"),
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileMaxTxPSDEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileMaxTxPSDEntry.setDescription("Each entry consists of a transmit PSD mask descriptor, which defines the maximum power spectral density (PSD) for a tone. A default profile with an index of 1 will always exist and its parameters will be set to vendor specific values, unless otherwise specified in this document.")


class _CvdslMCMConfProfileMaxTxPSDNumber_Type(Integer32):
    """Custom type cvdslMCMConfProfileMaxTxPSDNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileMaxTxPSDNumber_Type.__name__ = "Integer32"
_CvdslMCMConfProfileMaxTxPSDNumber_Object = MibTableColumn
cvdslMCMConfProfileMaxTxPSDNumber = _CvdslMCMConfProfileMaxTxPSDNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 13, 1, 1),
    _CvdslMCMConfProfileMaxTxPSDNumber_Type()
)
cvdslMCMConfProfileMaxTxPSDNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxTxPSDNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxTxPSDNumber.setDescription("The index for this band descriptor entry.")


class _CvdslMCMConfProfileMaxTxPSDTone_Type(Integer32):
    """Custom type cvdslMCMConfProfileMaxTxPSDTone based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileMaxTxPSDTone_Type.__name__ = "Integer32"
_CvdslMCMConfProfileMaxTxPSDTone_Object = MibTableColumn
cvdslMCMConfProfileMaxTxPSDTone = _CvdslMCMConfProfileMaxTxPSDTone_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 13, 1, 2),
    _CvdslMCMConfProfileMaxTxPSDTone_Type()
)
cvdslMCMConfProfileMaxTxPSDTone.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxTxPSDTone.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxTxPSDTone.setDescription("The tone index for which the PSD is being specified.")


class _CvdslMCMConfProfileMaxTxPSDPSD_Type(Integer32):
    """Custom type cvdslMCMConfProfileMaxTxPSDPSD based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileMaxTxPSDPSD_Type.__name__ = "Integer32"
_CvdslMCMConfProfileMaxTxPSDPSD_Object = MibTableColumn
cvdslMCMConfProfileMaxTxPSDPSD = _CvdslMCMConfProfileMaxTxPSDPSD_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 13, 1, 3),
    _CvdslMCMConfProfileMaxTxPSDPSD_Type()
)
cvdslMCMConfProfileMaxTxPSDPSD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxTxPSDPSD.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxTxPSDPSD.setUnits("0.5dB")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxTxPSDPSD.setDescription("Power Spectral Density level in steps of 0.5dB with an offset of -140dbm/Hz.")
_CvdslMCMConfProfileMaxTxPSDRowStatus_Type = RowStatus
_CvdslMCMConfProfileMaxTxPSDRowStatus_Object = MibTableColumn
cvdslMCMConfProfileMaxTxPSDRowStatus = _CvdslMCMConfProfileMaxTxPSDRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 13, 1, 4),
    _CvdslMCMConfProfileMaxTxPSDRowStatus_Type()
)
cvdslMCMConfProfileMaxTxPSDRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxTxPSDRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxTxPSDRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines.")
_CvdslLineMCMConfProfileMaxRxPSDTable_Object = MibTable
cvdslLineMCMConfProfileMaxRxPSDTable = _CvdslLineMCMConfProfileMaxRxPSDTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 14)
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileMaxRxPSDTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileMaxRxPSDTable.setDescription("This table contains maximum receive PSD mask descriptor configuration information for a VDSL line. Each entry in this table reflects the configuration for one tone within a multiple carrier modulation (MCM) VDSL modem. These entries are defined by a manager and can be used to configure the VDSL line.")
_CvdslLineMCMConfProfileMaxRxPSDEntry_Object = MibTableRow
cvdslLineMCMConfProfileMaxRxPSDEntry = _CvdslLineMCMConfProfileMaxRxPSDEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 14, 1)
)
cvdslLineMCMConfProfileMaxRxPSDEntry.setIndexNames(
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileIndex"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileMaxRxPSDNumber"),
)
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileMaxRxPSDEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineMCMConfProfileMaxRxPSDEntry.setDescription("Each entry consists of a transmit PSD mask descriptor, which defines the power spectral density (PSD) for a tone. A default profile with an index of 1 will always exist and its parameters will be set to vendor specific values, unless otherwise specified in this document.")


class _CvdslMCMConfProfileMaxRxPSDNumber_Type(Integer32):
    """Custom type cvdslMCMConfProfileMaxRxPSDNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileMaxRxPSDNumber_Type.__name__ = "Integer32"
_CvdslMCMConfProfileMaxRxPSDNumber_Object = MibTableColumn
cvdslMCMConfProfileMaxRxPSDNumber = _CvdslMCMConfProfileMaxRxPSDNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 14, 1, 1),
    _CvdslMCMConfProfileMaxRxPSDNumber_Type()
)
cvdslMCMConfProfileMaxRxPSDNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxRxPSDNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxRxPSDNumber.setDescription("The index for this band descriptor entry.")


class _CvdslMCMConfProfileMaxRxPSDTone_Type(Integer32):
    """Custom type cvdslMCMConfProfileMaxRxPSDTone based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileMaxRxPSDTone_Type.__name__ = "Integer32"
_CvdslMCMConfProfileMaxRxPSDTone_Object = MibTableColumn
cvdslMCMConfProfileMaxRxPSDTone = _CvdslMCMConfProfileMaxRxPSDTone_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 14, 1, 2),
    _CvdslMCMConfProfileMaxRxPSDTone_Type()
)
cvdslMCMConfProfileMaxRxPSDTone.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxRxPSDTone.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxRxPSDTone.setDescription("The tone index for which the PSD is being specified.")


class _CvdslMCMConfProfileMaxRxPSDPSD_Type(Integer32):
    """Custom type cvdslMCMConfProfileMaxRxPSDPSD based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslMCMConfProfileMaxRxPSDPSD_Type.__name__ = "Integer32"
_CvdslMCMConfProfileMaxRxPSDPSD_Object = MibTableColumn
cvdslMCMConfProfileMaxRxPSDPSD = _CvdslMCMConfProfileMaxRxPSDPSD_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 14, 1, 3),
    _CvdslMCMConfProfileMaxRxPSDPSD_Type()
)
cvdslMCMConfProfileMaxRxPSDPSD.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxRxPSDPSD.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxRxPSDPSD.setUnits("0.5dB")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxRxPSDPSD.setDescription("Power Spectral Density level in steps of 0.5dB with an offset of -140dbm/Hz.")
_CvdslMCMConfProfileMaxRxPSDRowStatus_Type = RowStatus
_CvdslMCMConfProfileMaxRxPSDRowStatus_Object = MibTableColumn
cvdslMCMConfProfileMaxRxPSDRowStatus = _CvdslMCMConfProfileMaxRxPSDRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 14, 1, 4),
    _CvdslMCMConfProfileMaxRxPSDRowStatus_Type()
)
cvdslMCMConfProfileMaxRxPSDRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxRxPSDRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMConfProfileMaxRxPSDRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines.")
_CvdslLineSCMConfProfileTable_Object = MibTable
cvdslLineSCMConfProfileTable = _CvdslLineSCMConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15)
)
if mibBuilder.loadTexts:
    cvdslLineSCMConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineSCMConfProfileTable.setDescription("This table contains information on the VDSL line configuration. One entry in this table reflects a profile defined by a manager which can be used to configure the VDSL line.")
_CvdslLineSCMConfProfileEntry_Object = MibTableRow
cvdslLineSCMConfProfileEntry = _CvdslLineSCMConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15, 1)
)
cvdslLineSCMConfProfileEntry.setIndexNames(
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileIndex"),
)
if mibBuilder.loadTexts:
    cvdslLineSCMConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineSCMConfProfileEntry.setDescription("Each entry consists of a list of parameters that represents the configuration of a single carrier modulation VDSL modem. A default profile with an index of 1 will always exist and its parameters will be set to vendor specific values, unless otherwise specified in this document.")


class _CvdslSCMConfProfileInterleaveDepth_Type(Integer32):
    """Custom type cvdslSCMConfProfileInterleaveDepth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslSCMConfProfileInterleaveDepth_Type.__name__ = "Integer32"
_CvdslSCMConfProfileInterleaveDepth_Object = MibTableColumn
cvdslSCMConfProfileInterleaveDepth = _CvdslSCMConfProfileInterleaveDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15, 1, 1),
    _CvdslSCMConfProfileInterleaveDepth_Type()
)
cvdslSCMConfProfileInterleaveDepth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileInterleaveDepth.setStatus("current")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileInterleaveDepth.setUnits("octets")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileInterleaveDepth.setDescription("Specifies the interleaving depth.")


class _CvdslSCMConfProfileFastCodewordSize_Type(Integer32):
    """Custom type cvdslSCMConfProfileFastCodewordSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 180),
    )


_CvdslSCMConfProfileFastCodewordSize_Type.__name__ = "Integer32"
_CvdslSCMConfProfileFastCodewordSize_Object = MibTableColumn
cvdslSCMConfProfileFastCodewordSize = _CvdslSCMConfProfileFastCodewordSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15, 1, 2),
    _CvdslSCMConfProfileFastCodewordSize_Type()
)
cvdslSCMConfProfileFastCodewordSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileFastCodewordSize.setStatus("current")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileFastCodewordSize.setUnits("octets")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileFastCodewordSize.setDescription("Specifies the length in octets of the fast codeword. A value of 0 indicates that the single latency transport class is to be utilized.")


class _CvdslSCMConfProfileTransmitPSDMask_Type(Bits):
    """Custom type cvdslSCMConfProfileTransmitPSDMask based on Bits"""
    namedValues = NamedValues(
        *(("vendorNotch1", 0),
          ("vendorNotch2", 1),
          ("amateurBand30m", 2),
          ("amateurBand40m", 3),
          ("amateurBand80m", 4),
          ("amateurBand160m", 5))
    )

_CvdslSCMConfProfileTransmitPSDMask_Type.__name__ = "Bits"
_CvdslSCMConfProfileTransmitPSDMask_Object = MibTableColumn
cvdslSCMConfProfileTransmitPSDMask = _CvdslSCMConfProfileTransmitPSDMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15, 1, 3),
    _CvdslSCMConfProfileTransmitPSDMask_Type()
)
cvdslSCMConfProfileTransmitPSDMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileTransmitPSDMask.setStatus("current")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileTransmitPSDMask.setDescription("The transmit power spectral density mask code.")


class _CvdslSCMConfProfileTransmitPSDLevel_Type(Integer32):
    """Custom type cvdslSCMConfProfileTransmitPSDLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslSCMConfProfileTransmitPSDLevel_Type.__name__ = "Integer32"
_CvdslSCMConfProfileTransmitPSDLevel_Object = MibTableColumn
cvdslSCMConfProfileTransmitPSDLevel = _CvdslSCMConfProfileTransmitPSDLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15, 1, 4),
    _CvdslSCMConfProfileTransmitPSDLevel_Type()
)
cvdslSCMConfProfileTransmitPSDLevel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileTransmitPSDLevel.setStatus("current")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileTransmitPSDLevel.setUnits("dBm/Hz")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileTransmitPSDLevel.setDescription("The transmit power spectral density for the VDSL modem.")


class _CvdslSCMConfProfileSymbolRateProfile_Type(Integer32):
    """Custom type cvdslSCMConfProfileSymbolRateProfile based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslSCMConfProfileSymbolRateProfile_Type.__name__ = "Integer32"
_CvdslSCMConfProfileSymbolRateProfile_Object = MibTableColumn
cvdslSCMConfProfileSymbolRateProfile = _CvdslSCMConfProfileSymbolRateProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15, 1, 5),
    _CvdslSCMConfProfileSymbolRateProfile_Type()
)
cvdslSCMConfProfileSymbolRateProfile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileSymbolRateProfile.setStatus("current")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileSymbolRateProfile.setUnits("kbaud")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileSymbolRateProfile.setDescription("The symbol rate profile calculated as S = SR/BSR, where SR is the required symbol rate in kbaud, BSR = 67.5.")


class _CvdslSCMConfProfileConstellationSize_Type(Integer32):
    """Custom type cvdslSCMConfProfileConstellationSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CvdslSCMConfProfileConstellationSize_Type.__name__ = "Integer32"
_CvdslSCMConfProfileConstellationSize_Object = MibTableColumn
cvdslSCMConfProfileConstellationSize = _CvdslSCMConfProfileConstellationSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15, 1, 6),
    _CvdslSCMConfProfileConstellationSize_Type()
)
cvdslSCMConfProfileConstellationSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileConstellationSize.setStatus("current")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileConstellationSize.setUnits("log2")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileConstellationSize.setDescription("Specifies the constellation size.")


class _CvdslSCMConfProfileCenterFrequency_Type(Integer32):
    """Custom type cvdslSCMConfProfileCenterFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 511),
    )


_CvdslSCMConfProfileCenterFrequency_Type.__name__ = "Integer32"
_CvdslSCMConfProfileCenterFrequency_Object = MibTableColumn
cvdslSCMConfProfileCenterFrequency = _CvdslSCMConfProfileCenterFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15, 1, 7),
    _CvdslSCMConfProfileCenterFrequency_Type()
)
cvdslSCMConfProfileCenterFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileCenterFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileCenterFrequency.setUnits("kHz")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileCenterFrequency.setDescription("Specifies the center frequency profile K.")
_CvdslSCMConfProfileRowStatus_Type = RowStatus
_CvdslSCMConfProfileRowStatus_Object = MibTableColumn
cvdslSCMConfProfileRowStatus = _CvdslSCMConfProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 15, 1, 8),
    _CvdslSCMConfProfileRowStatus_Type()
)
cvdslSCMConfProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslSCMConfProfileRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines.")
_CvdslLineAlarmConfProfileTable_Object = MibTable
cvdslLineAlarmConfProfileTable = _CvdslLineAlarmConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 16)
)
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileTable.setDescription("This table contains information on the VDSL line alarm configuration. One entry in this table reflects a profile defined by a manager which can be used to configure the VDSL line alarm thresholds.")
_CvdslLineAlarmConfProfileEntry_Object = MibTableRow
cvdslLineAlarmConfProfileEntry = _CvdslLineAlarmConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 16, 1)
)
cvdslLineAlarmConfProfileEntry.setIndexNames(
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslPhysSide"),
    (0, "CISCO-IETF-VDSL-LINE-MIB", "cvdslLineAlarmConfProfileIndex"),
)
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileEntry.setDescription("Each entry consists of a list of parameters that represents the configuration of a VDSL line alarm profile. A default profile with an index of 1 will always exist and its parameters will be set to vendor specific values, unless otherwise specified in this document.")


class _CvdslLineAlarmConfProfileIndex_Type(Integer32):
    """Custom type cvdslLineAlarmConfProfileIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvdslLineAlarmConfProfileIndex_Type.__name__ = "Integer32"
_CvdslLineAlarmConfProfileIndex_Object = MibTableColumn
cvdslLineAlarmConfProfileIndex = _CvdslLineAlarmConfProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 16, 1, 1),
    _CvdslLineAlarmConfProfileIndex_Type()
)
cvdslLineAlarmConfProfileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileIndex.setDescription("This object is used by the line alarm configuration table in order to identify a row in that table. The system will always provide a default profile whose index is 1.")


class _CvdslLineAlarmConfProfileName_Type(SnmpAdminString):
    """Custom type cvdslLineAlarmConfProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CvdslLineAlarmConfProfileName_Type.__name__ = "SnmpAdminString"
_CvdslLineAlarmConfProfileName_Object = MibTableColumn
cvdslLineAlarmConfProfileName = _CvdslLineAlarmConfProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 16, 1, 2),
    _CvdslLineAlarmConfProfileName_Type()
)
cvdslLineAlarmConfProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileName.setDescription("The name for this profile as specified by a user.")
_CvdslInitFailureNotificationEnable_Type = TruthValue
_CvdslInitFailureNotificationEnable_Object = MibTableColumn
cvdslInitFailureNotificationEnable = _CvdslInitFailureNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 16, 1, 3),
    _CvdslInitFailureNotificationEnable_Type()
)
cvdslInitFailureNotificationEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslInitFailureNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvdslInitFailureNotificationEnable.setDescription("This object specifies if a cvdslInitFailureNotification notification will be generated if an initialization failure occurs.")
_CvdslLineAlarmConfProfileRowStatus_Type = RowStatus
_CvdslLineAlarmConfProfileRowStatus_Object = MibTableColumn
cvdslLineAlarmConfProfileRowStatus = _CvdslLineAlarmConfProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 1, 16, 1, 4),
    _CvdslLineAlarmConfProfileRowStatus_Type()
)
cvdslLineAlarmConfProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvdslLineAlarmConfProfileRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. A profile activated by setting this object to `active'. When `active' is set, the system will validate the profile. Before a profile can be deleted or taken out of service, (by setting this object to `destroy' or `outOfService') it must be first unreferenced from all associated lines.")
_CvdslConformance_ObjectIdentity = ObjectIdentity
cvdslConformance = _CvdslConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 3)
)
_CvdslGroups_ObjectIdentity = ObjectIdentity
cvdslGroups = _CvdslGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 3, 1)
)
_CvdslCompliances_ObjectIdentity = ObjectIdentity
cvdslCompliances = _CvdslCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 3, 2)
)

# Managed Objects groups

cvdslGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 3, 1, 1)
)
cvdslGroup.setObjects(
      *(("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineCoding"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineType"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfile"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineAlarmConfProfile"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslInvSerialNumber"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslInvVendorID"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslInvVersionNumber"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslCurrSnrMgn"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslCurrAtn"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslCurrStatus"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslCurrOutputPwr"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslCurrAttainableRate"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslChanInterleaveDelay"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslChanCrcBlockLength"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileName"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfTargetSnrMgn"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfTxSpeed"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfRxSpeed"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineConfProfileRowStatus"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineAlarmConfProfileName"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslInitFailureNotificationEnable"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslLineAlarmConfProfileRowStatus"))
)
if mibBuilder.loadTexts:
    cvdslGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvdslGroup.setDescription("A collection of objects providing information about a VDSL Line.")

cvdslMCMGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 3, 1, 2)
)
cvdslMCMGroup.setObjects(
      *(("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileTxWindowLength"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileRowStatus"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileTxBandStart"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileTxBandStop"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileTxBandRowStatus"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileRxBandStart"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileRxBandStop"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileRxBandRowStatus"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileTxPSDTone"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileTxPSDPSD"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileTxPSDRowStatus"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileMaxTxPSDTone"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileMaxTxPSDPSD"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileMaxTxPSDRowStatus"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileMaxRxPSDTone"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileMaxRxPSDPSD"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMConfProfileMaxRxPSDRowStatus"))
)
if mibBuilder.loadTexts:
    cvdslMCMGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvdslMCMGroup.setDescription("A collection of objects providing configuration information for a VDSL line based upon multiple carrier modulation modem.")

cvdslSCMGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 3, 1, 3)
)
cvdslSCMGroup.setObjects(
      *(("CISCO-IETF-VDSL-LINE-MIB", "cvdslSCMConfProfileInterleaveDepth"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslSCMConfProfileFastCodewordSize"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslSCMConfProfileTransmitPSDMask"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslSCMConfProfileTransmitPSDLevel"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslSCMConfProfileSymbolRateProfile"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslSCMConfProfileConstellationSize"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslSCMConfProfileCenterFrequency"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslSCMConfProfileRowStatus"))
)
if mibBuilder.loadTexts:
    cvdslSCMGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvdslSCMGroup.setDescription("A collection of objects providing configuration information for a VDSL line based upon single carrier modulation modem.")


# Notification objects

cvdslInitFailureNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 0, 1)
)
cvdslInitFailureNotification.setObjects(
    ("CISCO-IETF-VDSL-LINE-MIB", "cvdslCurrStatus")
)
if mibBuilder.loadTexts:
    cvdslInitFailureNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvdslInitFailureNotification.setDescription("Vtu initialization failed. See cvdslCurrStatus for potential reasons.")


# Notifications groups

cvdslNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 3, 1, 4)
)
cvdslNotificationGroup.setObjects(
    ("CISCO-IETF-VDSL-LINE-MIB", "cvdslInitFailureNotification")
)
if mibBuilder.loadTexts:
    cvdslNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvdslNotificationGroup.setDescription("This group supports notifications of significant conditions associated with VDSL Lines.")


# Agent capabilities


# Module compliance

cvdslLineMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 87, 1, 3, 2, 1)
)
cvdslLineMibCompliance.setObjects(
      *(("CISCO-IETF-VDSL-LINE-MIB", "cvdslGroup"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslMCMGroup"),
        ("CISCO-IETF-VDSL-LINE-MIB", "cvdslSCMGroup"))
)
if mibBuilder.loadTexts:
    cvdslLineMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvdslLineMibCompliance.setDescription("The compliance statement for SNMP entities which manage VDSL interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-VDSL-LINE-MIB",
    **{"CVdslLineCodingType": CVdslLineCodingType,
       "CVdslLineEntity": CVdslLineEntity,
       "ciscoIetfVdslMIB": ciscoIetfVdslMIB,
       "cvdslLineMib": cvdslLineMib,
       "cvdslNotifications": cvdslNotifications,
       "cvdslInitFailureNotification": cvdslInitFailureNotification,
       "cvdslMibObjects": cvdslMibObjects,
       "cvdslLineTable": cvdslLineTable,
       "cvdslLineEntry": cvdslLineEntry,
       "cvdslLineCoding": cvdslLineCoding,
       "cvdslLineType": cvdslLineType,
       "cvdslLineConfProfile": cvdslLineConfProfile,
       "cvdslLineAlarmConfProfile": cvdslLineAlarmConfProfile,
       "cvdslPhysTable": cvdslPhysTable,
       "cvdslPhysEntry": cvdslPhysEntry,
       "cvdslPhysSide": cvdslPhysSide,
       "cvdslInvSerialNumber": cvdslInvSerialNumber,
       "cvdslInvVendorID": cvdslInvVendorID,
       "cvdslInvVersionNumber": cvdslInvVersionNumber,
       "cvdslCurrSnrMgn": cvdslCurrSnrMgn,
       "cvdslCurrAtn": cvdslCurrAtn,
       "cvdslCurrStatus": cvdslCurrStatus,
       "cvdslCurrOutputPwr": cvdslCurrOutputPwr,
       "cvdslCurrAttainableRate": cvdslCurrAttainableRate,
       "cvdslChanTable": cvdslChanTable,
       "cvdslChanEntry": cvdslChanEntry,
       "cvdslChanInterleaveDelay": cvdslChanInterleaveDelay,
       "cvdslChanCrcBlockLength": cvdslChanCrcBlockLength,
       "cvdslLineConfProfileTable": cvdslLineConfProfileTable,
       "cvdslLineConfProfileEntry": cvdslLineConfProfileEntry,
       "cvdslLineConfProfileIndex": cvdslLineConfProfileIndex,
       "cvdslLineConfProfileName": cvdslLineConfProfileName,
       "cvdslLineConfTargetSnrMgn": cvdslLineConfTargetSnrMgn,
       "cvdslLineConfTxSpeed": cvdslLineConfTxSpeed,
       "cvdslLineConfRxSpeed": cvdslLineConfRxSpeed,
       "cvdslLineConfProfileRowStatus": cvdslLineConfProfileRowStatus,
       "cvdslLineMCMConfProfileTable": cvdslLineMCMConfProfileTable,
       "cvdslLineMCMConfProfileEntry": cvdslLineMCMConfProfileEntry,
       "cvdslMCMConfProfileTxWindowLength": cvdslMCMConfProfileTxWindowLength,
       "cvdslMCMConfProfileRowStatus": cvdslMCMConfProfileRowStatus,
       "cvdslLineMCMConfProfileTxBandTable": cvdslLineMCMConfProfileTxBandTable,
       "cvdslLineMCMConfProfileTxBandEntry": cvdslLineMCMConfProfileTxBandEntry,
       "cvdslMCMConfProfileTxBandNumber": cvdslMCMConfProfileTxBandNumber,
       "cvdslMCMConfProfileTxBandStart": cvdslMCMConfProfileTxBandStart,
       "cvdslMCMConfProfileTxBandStop": cvdslMCMConfProfileTxBandStop,
       "cvdslMCMConfProfileTxBandRowStatus": cvdslMCMConfProfileTxBandRowStatus,
       "cvdslLineMCMConfProfileRxBandTable": cvdslLineMCMConfProfileRxBandTable,
       "cvdslLineMCMConfProfileRxBandEntry": cvdslLineMCMConfProfileRxBandEntry,
       "cvdslMCMConfProfileRxBandNumber": cvdslMCMConfProfileRxBandNumber,
       "cvdslMCMConfProfileRxBandStart": cvdslMCMConfProfileRxBandStart,
       "cvdslMCMConfProfileRxBandStop": cvdslMCMConfProfileRxBandStop,
       "cvdslMCMConfProfileRxBandRowStatus": cvdslMCMConfProfileRxBandRowStatus,
       "cvdslLineMCMConfProfileTxPSDTable": cvdslLineMCMConfProfileTxPSDTable,
       "cvdslLineMCMConfProfileTxPSDEntry": cvdslLineMCMConfProfileTxPSDEntry,
       "cvdslMCMConfProfileTxPSDNumber": cvdslMCMConfProfileTxPSDNumber,
       "cvdslMCMConfProfileTxPSDTone": cvdslMCMConfProfileTxPSDTone,
       "cvdslMCMConfProfileTxPSDPSD": cvdslMCMConfProfileTxPSDPSD,
       "cvdslMCMConfProfileTxPSDRowStatus": cvdslMCMConfProfileTxPSDRowStatus,
       "cvdslLineMCMConfProfileMaxTxPSDTable": cvdslLineMCMConfProfileMaxTxPSDTable,
       "cvdslLineMCMConfProfileMaxTxPSDEntry": cvdslLineMCMConfProfileMaxTxPSDEntry,
       "cvdslMCMConfProfileMaxTxPSDNumber": cvdslMCMConfProfileMaxTxPSDNumber,
       "cvdslMCMConfProfileMaxTxPSDTone": cvdslMCMConfProfileMaxTxPSDTone,
       "cvdslMCMConfProfileMaxTxPSDPSD": cvdslMCMConfProfileMaxTxPSDPSD,
       "cvdslMCMConfProfileMaxTxPSDRowStatus": cvdslMCMConfProfileMaxTxPSDRowStatus,
       "cvdslLineMCMConfProfileMaxRxPSDTable": cvdslLineMCMConfProfileMaxRxPSDTable,
       "cvdslLineMCMConfProfileMaxRxPSDEntry": cvdslLineMCMConfProfileMaxRxPSDEntry,
       "cvdslMCMConfProfileMaxRxPSDNumber": cvdslMCMConfProfileMaxRxPSDNumber,
       "cvdslMCMConfProfileMaxRxPSDTone": cvdslMCMConfProfileMaxRxPSDTone,
       "cvdslMCMConfProfileMaxRxPSDPSD": cvdslMCMConfProfileMaxRxPSDPSD,
       "cvdslMCMConfProfileMaxRxPSDRowStatus": cvdslMCMConfProfileMaxRxPSDRowStatus,
       "cvdslLineSCMConfProfileTable": cvdslLineSCMConfProfileTable,
       "cvdslLineSCMConfProfileEntry": cvdslLineSCMConfProfileEntry,
       "cvdslSCMConfProfileInterleaveDepth": cvdslSCMConfProfileInterleaveDepth,
       "cvdslSCMConfProfileFastCodewordSize": cvdslSCMConfProfileFastCodewordSize,
       "cvdslSCMConfProfileTransmitPSDMask": cvdslSCMConfProfileTransmitPSDMask,
       "cvdslSCMConfProfileTransmitPSDLevel": cvdslSCMConfProfileTransmitPSDLevel,
       "cvdslSCMConfProfileSymbolRateProfile": cvdslSCMConfProfileSymbolRateProfile,
       "cvdslSCMConfProfileConstellationSize": cvdslSCMConfProfileConstellationSize,
       "cvdslSCMConfProfileCenterFrequency": cvdslSCMConfProfileCenterFrequency,
       "cvdslSCMConfProfileRowStatus": cvdslSCMConfProfileRowStatus,
       "cvdslLineAlarmConfProfileTable": cvdslLineAlarmConfProfileTable,
       "cvdslLineAlarmConfProfileEntry": cvdslLineAlarmConfProfileEntry,
       "cvdslLineAlarmConfProfileIndex": cvdslLineAlarmConfProfileIndex,
       "cvdslLineAlarmConfProfileName": cvdslLineAlarmConfProfileName,
       "cvdslInitFailureNotificationEnable": cvdslInitFailureNotificationEnable,
       "cvdslLineAlarmConfProfileRowStatus": cvdslLineAlarmConfProfileRowStatus,
       "cvdslConformance": cvdslConformance,
       "cvdslGroups": cvdslGroups,
       "cvdslGroup": cvdslGroup,
       "cvdslMCMGroup": cvdslMCMGroup,
       "cvdslSCMGroup": cvdslSCMGroup,
       "cvdslNotificationGroup": cvdslNotificationGroup,
       "cvdslCompliances": cvdslCompliances,
       "cvdslLineMibCompliance": cvdslLineMibCompliance}
)
