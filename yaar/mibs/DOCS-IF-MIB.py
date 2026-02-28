# SNMP MIB module (DOCS-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:07 2026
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

(IANAifType,) = mibBuilder.importSymbols(
    "IANAifType-MIB",
    "IANAifType")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

docsIfMib = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127)
)
if mibBuilder.loadTexts:
    docsIfMib.setRevisions(
        ("2006-05-24 00:00",
         "1999-08-19 00:00")
    )
if mibBuilder.loadTexts:
    docsIfMib.setLastUpdated("200605240000Z")
if mibBuilder.loadTexts:
    docsIfMib.setOrganization("IETF IPCDN Working Group")
if mibBuilder.loadTexts:
    docsIfMib.setContactInfo(" David Raftus Postal: ATI Technologies Inc. 340 Terry Fox Drive, Suite 202 Ottawa Ontario Canada Phone: +1 613 592 1052 ext.222 E-mail: david.raftus@ati.com Eduardo Cardona Postal: Cable Television Laboratories, Inc. 858 Coal Creek Circle Louisville, CO 80027-9750 U.S.A. Phone: Tel: +1 303 661 9100 Fax: +1 303 661 9199 E-mail: e.cardona@cablelabs.com;mibs@cablelabs.com IETF IPCDN Working Group General Discussion: ipcdn@ietf.org Subscribe: http://www.ietf.org/mailman/listinfo/ipcdn Archive: ftp://ftp.ietf.org/ietf-mail-archive/ipcdn Co-chairs: Richard Woundy, Richard_Woundy@cable.comcast.com Jean-Francois Mule, jf.mule@cablelabs.com")
if mibBuilder.loadTexts:
    docsIfMib.setDescription("This is the MIB Module for DOCSIS 2.0-compliant Radio Frequency (RF) interfaces in Cable Modems and Cable Modem Termination Systems. Copyright (C) The Internet Society (2006). This version of this MIB module is part of RFC 4546; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class TenthdBmV(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-1"
    if mibBuilder.loadTexts:
        description = "This data type represents power levels that are normally expressed in dBmV. Units are in tenths of a dBmV; for example, 5.1 dBmV will be represented as 51."


class TenthdB(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-1"
    if mibBuilder.loadTexts:
        description = "This data type represents power levels that are normally expressed in dB. Units are in tenths of a dB; for example, 5.1 dB will be represented as 51."


class DocsisVersion(TextualConvention, Integer32):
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
        *(("docsis10", 1),
          ("docsis11", 2),
          ("docsis20", 3))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the DOCSIS Radio Frequency specification being referenced. 'docsis10' indicates DOCSIS 1.0. 'docsis11' indicates DOCSIS 1.1. 'docsis20' indicates DOCSIS 2.0."


class DocsisQosVersion(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("docsis10", 1),
          ("docsis11", 2))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the referenced quality-of-service level. 'docsis10 refers to DOCSIS 1.0 Class of Service queuing services, and 'docsis11' refers to DOCSIS 1.1 Quality of Service."


class DocsisUpstreamType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("tdma", 1),
          ("atdma", 2),
          ("scdma", 3),
          ("tdmaAndAtdma", 4))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the DOCSIS Upstream Channel Type. 'unknown' means information not available. 'tdma' is related to TDMA, Time Division Multiple Access; 'atdma' is related to A-TDMA, Advanced Time Division Multiple Access, 'scdma' is related to S-CDMA, Synchronous Code Division Multiple Access. 'tdmaAndAtdma is related to simultaneous support of TDMA and A-TDMA modes."


class DocsEqualizerData(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(36, 260),
    )

    if mibBuilder.loadTexts:
        description = "This data type represents the equalizer data as measured at the receiver interface. The format of the equalizer follows the structure of the Transmit Equalization Adjust RNG-RSP TLV of DOCSIS RFI v2.0 : 1 byte Main tap location 1..(n + m) 1 byte Number of forward taps per symbol 1 byte Number of forward taps: n 1 byte Number of reverse taps: m Following are the equalizer coefficients: First, forward taps coefficients: 2 bytes F1 (real), 2 bytes F1 (imag) ... 2 bytes Fn (real), 2 bytes Fn (imag) Then, reverse taps coefficients: 2 bytes D1 (real), 2 bytes D1 (imag) ... 2 bytes Dm (real), 2 bytes Dm (imag) The equalizer coefficients are considered signed 16-bit integers in the range from -32768 (0x8000) to 32767 (0x7FFF). DOCSIS specifications require up to a maximum of 64 equalizer taps (n + m); therefore, this object size can get up 260 bytes (4 + 4x64). The minimum object size (other than zero) for a t-spaced tap with a minimum of 8 symbols will be 36 (4 + 4x8)."
    if mibBuilder.loadTexts:
        reference = "Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Figure 8-23."


# MIB Managed Objects in the order of their OIDs

_DocsIfMibObjects_ObjectIdentity = ObjectIdentity
docsIfMibObjects = _DocsIfMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 1)
)
_DocsIfBaseObjects_ObjectIdentity = ObjectIdentity
docsIfBaseObjects = _DocsIfBaseObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1)
)
_DocsIfDownstreamChannelTable_Object = MibTable
docsIfDownstreamChannelTable = _DocsIfDownstreamChannelTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1)
)
if mibBuilder.loadTexts:
    docsIfDownstreamChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownstreamChannelTable.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-16, and 6-17.")
if mibBuilder.loadTexts:
    docsIfDownstreamChannelTable.setDescription("This table describes the attributes of downstream channels (frequency bands).")
_DocsIfDownstreamChannelEntry_Object = MibTableRow
docsIfDownstreamChannelEntry = _DocsIfDownstreamChannelEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1, 1)
)
docsIfDownstreamChannelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfDownstreamChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownstreamChannelEntry.setDescription("An entry provides a list of attributes for a single downstream channel. An entry in this table exists for each ifEntry with an ifType of docsCableDownstream(128).")


class _DocsIfDownChannelId_Type(Integer32):
    """Custom type docsIfDownChannelId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIfDownChannelId_Type.__name__ = "Integer32"
_DocsIfDownChannelId_Object = MibTableColumn
docsIfDownChannelId = _DocsIfDownChannelId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1, 1, 1),
    _DocsIfDownChannelId_Type()
)
docsIfDownChannelId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfDownChannelId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownChannelId.setDescription("The Cable Modem Termination System identification of the downstream channel within this particular MAC interface. if the interface is down, the object returns the most current value. If the downstream channel ID is unknown, this object returns a value of 0.")


class _DocsIfDownChannelFrequency_Type(Integer32):
    """Custom type docsIfDownChannelFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_DocsIfDownChannelFrequency_Type.__name__ = "Integer32"
_DocsIfDownChannelFrequency_Object = MibTableColumn
docsIfDownChannelFrequency = _DocsIfDownChannelFrequency_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1, 1, 2),
    _DocsIfDownChannelFrequency_Type()
)
docsIfDownChannelFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfDownChannelFrequency.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownChannelFrequency.setUnits("hertz")
if mibBuilder.loadTexts:
    docsIfDownChannelFrequency.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.3.3.")
if mibBuilder.loadTexts:
    docsIfDownChannelFrequency.setDescription("The center of the downstream frequency associated with this channel. This object will return the current tuner frequency. If a CMTS provides IF output, this object will return 0, unless this CMTS is in control of the final downstream frequency. See the associated compliance object for a description of valid frequencies that may be written to this object.")


class _DocsIfDownChannelWidth_Type(Integer32):
    """Custom type docsIfDownChannelWidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16000000),
    )


_DocsIfDownChannelWidth_Type.__name__ = "Integer32"
_DocsIfDownChannelWidth_Object = MibTableColumn
docsIfDownChannelWidth = _DocsIfDownChannelWidth_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1, 1, 3),
    _DocsIfDownChannelWidth_Type()
)
docsIfDownChannelWidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfDownChannelWidth.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownChannelWidth.setUnits("hertz")
if mibBuilder.loadTexts:
    docsIfDownChannelWidth.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 6-17.")
if mibBuilder.loadTexts:
    docsIfDownChannelWidth.setDescription("The bandwidth of this downstream channel. Most implementations are expected to support a channel width of 6 MHz (North America) and/or 8 MHz (Europe). See the associated compliance object for a description of the valid channel widths for this object.")


class _DocsIfDownChannelModulation_Type(Integer32):
    """Custom type docsIfDownChannelModulation based on Integer32"""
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
          ("other", 2),
          ("qam64", 3),
          ("qam256", 4))
    )


_DocsIfDownChannelModulation_Type.__name__ = "Integer32"
_DocsIfDownChannelModulation_Object = MibTableColumn
docsIfDownChannelModulation = _DocsIfDownChannelModulation_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1, 1, 4),
    _DocsIfDownChannelModulation_Type()
)
docsIfDownChannelModulation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfDownChannelModulation.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownChannelModulation.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 6-17.")
if mibBuilder.loadTexts:
    docsIfDownChannelModulation.setDescription("The modulation type associated with this downstream channel. If the interface is down, this object either returns the configured value (CMTS), the most current value (CM), or the value of unknown(1). See the associated conformance object for write conditions and limitations. See the reference for specifics on the modulation profiles implied by qam64 and qam256.")


class _DocsIfDownChannelInterleave_Type(Integer32):
    """Custom type docsIfDownChannelInterleave based on Integer32"""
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
          ("other", 2),
          ("taps8Increment16", 3),
          ("taps16Increment8", 4),
          ("taps32Increment4", 5),
          ("taps64Increment2", 6),
          ("taps128Increment1", 7),
          ("taps12increment17", 8))
    )


_DocsIfDownChannelInterleave_Type.__name__ = "Integer32"
_DocsIfDownChannelInterleave_Object = MibTableColumn
docsIfDownChannelInterleave = _DocsIfDownChannelInterleave_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1, 1, 5),
    _DocsIfDownChannelInterleave_Type()
)
docsIfDownChannelInterleave.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfDownChannelInterleave.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownChannelInterleave.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 6-15.")
if mibBuilder.loadTexts:
    docsIfDownChannelInterleave.setDescription("The Forward Error Correction (FEC) interleaving used for this downstream channel. Values are defined as follows: taps8Increment16(3): protection 5.9/4.1 usec, latency .22/.15 msec taps16Increment8(4): protection 12/8.2 usec, latency .48/.33 msec taps32Increment4(5): protection 24/16 usec, latency .98/.68 msec taps64Increment2(6): protection 47/33 usec, latency 2/1.4 msec taps128Increment1(7): protection 95/66 usec, latency 4/2.8 msec taps12increment17(8): protection 18/14 usec, latency 0.43/0.32 msec The value 'taps12increment17' is supported by EuroDOCSIS cable systems only, and the others by DOCSIS cable systems. If the interface is down, this object either returns the configured value (CMTS), the most current value (CM), or the value of unknown(1). The value of other(2) is returned if the interleave is known but not defined in the above list. See the associated conformance object for write conditions and limitations. See the reference for the FEC configuration described by the setting of this object.")
_DocsIfDownChannelPower_Type = TenthdBmV
_DocsIfDownChannelPower_Object = MibTableColumn
docsIfDownChannelPower = _DocsIfDownChannelPower_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1, 1, 6),
    _DocsIfDownChannelPower_Type()
)
docsIfDownChannelPower.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfDownChannelPower.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownChannelPower.setUnits("dBmV")
if mibBuilder.loadTexts:
    docsIfDownChannelPower.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-16, 6-17.")
if mibBuilder.loadTexts:
    docsIfDownChannelPower.setDescription("At the CMTS, the operational transmit power. At the CM, the received power level. If the interface is down, this object either returns the configured value (CMTS), the most current value (CM) or the value of 0. See the associated conformance object for write conditions and limitations. See the reference for recommended and required power levels.")


class _DocsIfDownChannelAnnex_Type(Integer32):
    """Custom type docsIfDownChannelAnnex based on Integer32"""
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
          ("other", 2),
          ("annexA", 3),
          ("annexB", 4),
          ("annexC", 5))
    )


_DocsIfDownChannelAnnex_Type.__name__ = "Integer32"
_DocsIfDownChannelAnnex_Object = MibTableColumn
docsIfDownChannelAnnex = _DocsIfDownChannelAnnex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1, 1, 7),
    _DocsIfDownChannelAnnex_Type()
)
docsIfDownChannelAnnex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfDownChannelAnnex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownChannelAnnex.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Sections 6.3.1, and H.3.1.")
if mibBuilder.loadTexts:
    docsIfDownChannelAnnex.setDescription("The value of this object indicates the conformance of the implementation to important regional cable standards. annexA : Annex A from ITU-T J.83 is used. (equivalent to EN 300 429) annexB : Annex B from ITU-T J.83 is used. annexC : Annex C from ITU-T J.83 is used.")
_DocsIfDownChannelStorageType_Type = StorageType
_DocsIfDownChannelStorageType_Object = MibTableColumn
docsIfDownChannelStorageType = _DocsIfDownChannelStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 1, 1, 8),
    _DocsIfDownChannelStorageType_Type()
)
docsIfDownChannelStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfDownChannelStorageType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDownChannelStorageType.setDescription("The storage type for this conceptual row. Entries with this object set to permanent(4) do not require write operations for read-write objects.")
_DocsIfUpstreamChannelTable_Object = MibTable
docsIfUpstreamChannelTable = _DocsIfUpstreamChannelTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2)
)
if mibBuilder.loadTexts:
    docsIfUpstreamChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpstreamChannelTable.setDescription("This table describes the attributes of attached upstream channels.")
_DocsIfUpstreamChannelEntry_Object = MibTableRow
docsIfUpstreamChannelEntry = _DocsIfUpstreamChannelEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1)
)
docsIfUpstreamChannelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfUpstreamChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpstreamChannelEntry.setDescription("List of attributes for a single upstream channel. For DOCSIS 2.0 CMTSs, an entry in this table exists for each ifEntry with an ifType of docsCableUpstreamChannel (205). For DOCSIS 1.x CM/CMTSs and DOCSIS 2.0 CMs, an entry in this table exists for each ifEntry with an ifType of docsCableUpstream (129). For DOCSIS 2.0 CMTSs, two classes of interfaces can be defined for this table: o Upstream Physical Interfaces: The traditional DOCSIS 1.x CMTS upstream interface ifType 129 and the DOCSIS 2.0 ifType 205 that are functional. In other words, interfaces that represent upstream receivers within an RF MAC interface. Entries of physical interfaces are exposed to the management interface with their corresponding ifStack hierarchy and are not administratively created by this table. o Upstream Temporary Interfaces: A fictitious interface created for the purpose of manipulating physical interface parameters offline, then validating prior to updating the target physical interface. In case of a reinitialization of the managed system, physical interfaces values persist while the temporary interfaces are not recreated. This mechanism helps to minimize service disruptions originating in situations where a group of interface parameter values need to be consistent with each other in SET operations. A temporary buffer (temporary interface) is provided to allow the CMTS to validate the parameters offline.")


class _DocsIfUpChannelId_Type(Integer32):
    """Custom type docsIfUpChannelId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIfUpChannelId_Type.__name__ = "Integer32"
_DocsIfUpChannelId_Object = MibTableColumn
docsIfUpChannelId = _DocsIfUpChannelId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 1),
    _DocsIfUpChannelId_Type()
)
docsIfUpChannelId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfUpChannelId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelId.setDescription("The CMTS identification of the upstream channel.")


class _DocsIfUpChannelFrequency_Type(Integer32):
    """Custom type docsIfUpChannelFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_DocsIfUpChannelFrequency_Type.__name__ = "Integer32"
_DocsIfUpChannelFrequency_Object = MibTableColumn
docsIfUpChannelFrequency = _DocsIfUpChannelFrequency_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 2),
    _DocsIfUpChannelFrequency_Type()
)
docsIfUpChannelFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelFrequency.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelFrequency.setUnits("hertz")
if mibBuilder.loadTexts:
    docsIfUpChannelFrequency.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 4-2.")
if mibBuilder.loadTexts:
    docsIfUpChannelFrequency.setDescription("The center of the frequency band associated with this upstream interface. This object returns 0 if the frequency is undefined or unknown. Minimum permitted upstream frequency is 5,000,000 Hz for current technology. See the associated conformance object for write conditions and limitations.")


class _DocsIfUpChannelWidth_Type(Integer32):
    """Custom type docsIfUpChannelWidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 64000000),
    )


_DocsIfUpChannelWidth_Type.__name__ = "Integer32"
_DocsIfUpChannelWidth_Object = MibTableColumn
docsIfUpChannelWidth = _DocsIfUpChannelWidth_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 3),
    _DocsIfUpChannelWidth_Type()
)
docsIfUpChannelWidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelWidth.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelWidth.setUnits("hertz")
if mibBuilder.loadTexts:
    docsIfUpChannelWidth.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 6-5.")
if mibBuilder.loadTexts:
    docsIfUpChannelWidth.setDescription("The bandwidth of this upstream interface. This object returns 0 if the interface width is undefined or unknown. Minimum permitted interface width is currently 200,000 Hz. See the associated conformance object for write conditions and limitations.")
_DocsIfUpChannelModulationProfile_Type = Unsigned32
_DocsIfUpChannelModulationProfile_Object = MibTableColumn
docsIfUpChannelModulationProfile = _DocsIfUpChannelModulationProfile_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 4),
    _DocsIfUpChannelModulationProfile_Type()
)
docsIfUpChannelModulationProfile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelModulationProfile.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelModulationProfile.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 8-19.")
if mibBuilder.loadTexts:
    docsIfUpChannelModulationProfile.setDescription("An entry identical to the docsIfModIndex in the docsIfCmtsModulationTable that describes this channel. This channel is further instantiated there by a grouping of interval usage codes (IUCs) that, together, fully describe the channel modulation. This object returns 0 if the docsIfCmtsModulationTable entry does not exist or is empty. See the associated conformance object for write conditions and limitations. Setting this object returns an 'inconsistentValue' error if the following conditions are not satisfied: 1. All the IUC entries in the selected modulation profile MUST have the same value of docsIfCmtsModChannelType. 2. All of the Modulation parameters in the selected modulation profile MUST be consistent with the other parameters in this docsIfUpstreamChannelEntry.")
_DocsIfUpChannelSlotSize_Type = Unsigned32
_DocsIfUpChannelSlotSize_Object = MibTableColumn
docsIfUpChannelSlotSize = _DocsIfUpChannelSlotSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 5),
    _DocsIfUpChannelSlotSize_Type()
)
docsIfUpChannelSlotSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelSlotSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelSlotSize.setUnits("ticks")
if mibBuilder.loadTexts:
    docsIfUpChannelSlotSize.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.1.2.4.")
if mibBuilder.loadTexts:
    docsIfUpChannelSlotSize.setDescription("Applicable to TDMA and ATDMA channel types only. The number of 6.25 microsecond ticks in each upstream mini-slot. Returns zero if the value is undefined or unknown or in case of an SCDMA channel. See the associated conformance object for write conditions and limitations.")
_DocsIfUpChannelTxTimingOffset_Type = Unsigned32
_DocsIfUpChannelTxTimingOffset_Object = MibTableColumn
docsIfUpChannelTxTimingOffset = _DocsIfUpChannelTxTimingOffset_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 6),
    _DocsIfUpChannelTxTimingOffset_Type()
)
docsIfUpChannelTxTimingOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfUpChannelTxTimingOffset.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelTxTimingOffset.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.19.")
if mibBuilder.loadTexts:
    docsIfUpChannelTxTimingOffset.setDescription("At the CM, a measure of the current round trip time obtained from the ranging offset (initial ranging offset + ranging offset adjustments). At the CMTS, the maximum of timing offset, among all the CMs that are/were present on the channel, taking into account all ( initial + periodic ) timing offset corrections that were sent for each of the CMs. Generally, these measurements are positive, but if the measurements are negative, the value of this object is zero. Used for timing of CM upstream transmissions to ensure synchronized arrivals at the CMTS. Units are one 64th fraction of 6.25 microseconds.")


class _DocsIfUpChannelRangingBackoffStart_Type(Integer32):
    """Custom type docsIfUpChannelRangingBackoffStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_DocsIfUpChannelRangingBackoffStart_Type.__name__ = "Integer32"
_DocsIfUpChannelRangingBackoffStart_Object = MibTableColumn
docsIfUpChannelRangingBackoffStart = _DocsIfUpChannelRangingBackoffStart_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 7),
    _DocsIfUpChannelRangingBackoffStart_Type()
)
docsIfUpChannelRangingBackoffStart.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelRangingBackoffStart.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelRangingBackoffStart.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Sections 8.3.4, and 9.4.")
if mibBuilder.loadTexts:
    docsIfUpChannelRangingBackoffStart.setDescription("The initial random backoff window to use when retrying Ranging Requests. Expressed as a power of 2. A value of 16 at the CMTS indicates that a proprietary adaptive retry mechanism is to be used. See the associated conformance object for write conditions and limitations.")


class _DocsIfUpChannelRangingBackoffEnd_Type(Integer32):
    """Custom type docsIfUpChannelRangingBackoffEnd based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_DocsIfUpChannelRangingBackoffEnd_Type.__name__ = "Integer32"
_DocsIfUpChannelRangingBackoffEnd_Object = MibTableColumn
docsIfUpChannelRangingBackoffEnd = _DocsIfUpChannelRangingBackoffEnd_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 8),
    _DocsIfUpChannelRangingBackoffEnd_Type()
)
docsIfUpChannelRangingBackoffEnd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelRangingBackoffEnd.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelRangingBackoffEnd.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.4, and 9.4.")
if mibBuilder.loadTexts:
    docsIfUpChannelRangingBackoffEnd.setDescription("The final random backoff window to use when retrying Ranging Requests. Expressed as a power of 2. A value of 16 at the CMTS indicates that a proprietary adaptive retry mechanism is to be used. See the associated conformance object for write conditions and limitations.")


class _DocsIfUpChannelTxBackoffStart_Type(Integer32):
    """Custom type docsIfUpChannelTxBackoffStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_DocsIfUpChannelTxBackoffStart_Type.__name__ = "Integer32"
_DocsIfUpChannelTxBackoffStart_Object = MibTableColumn
docsIfUpChannelTxBackoffStart = _DocsIfUpChannelTxBackoffStart_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 9),
    _DocsIfUpChannelTxBackoffStart_Type()
)
docsIfUpChannelTxBackoffStart.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelTxBackoffStart.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelTxBackoffStart.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.4, and 9.4.")
if mibBuilder.loadTexts:
    docsIfUpChannelTxBackoffStart.setDescription("The initial random backoff window to use when retrying transmissions. Expressed as a power of 2. A value of 16 at the CMTS indicates that a proprietary adaptive retry mechanism is to be used. See the associated conformance object for write conditions and limitations.")


class _DocsIfUpChannelTxBackoffEnd_Type(Integer32):
    """Custom type docsIfUpChannelTxBackoffEnd based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_DocsIfUpChannelTxBackoffEnd_Type.__name__ = "Integer32"
_DocsIfUpChannelTxBackoffEnd_Object = MibTableColumn
docsIfUpChannelTxBackoffEnd = _DocsIfUpChannelTxBackoffEnd_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 10),
    _DocsIfUpChannelTxBackoffEnd_Type()
)
docsIfUpChannelTxBackoffEnd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelTxBackoffEnd.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelTxBackoffEnd.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.4, and 9.4.")
if mibBuilder.loadTexts:
    docsIfUpChannelTxBackoffEnd.setDescription("The final random backoff window to use when retrying transmissions. Expressed as a power of 2. A value of 16 at the CMTS indicates that a proprietary adaptive retry mechanism is to be used. See the associated conformance object for write conditions and limitations.")


class _DocsIfUpChannelScdmaActiveCodes_Type(Unsigned32):
    """Custom type docsIfUpChannelScdmaActiveCodes based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(64, 66),
        ValueRangeConstraint(68, 70),
        ValueRangeConstraint(72, 72),
        ValueRangeConstraint(74, 78),
        ValueRangeConstraint(80, 82),
        ValueRangeConstraint(84, 88),
        ValueRangeConstraint(90, 96),
        ValueRangeConstraint(98, 100),
        ValueRangeConstraint(102, 102),
        ValueRangeConstraint(104, 106),
        ValueRangeConstraint(108, 108),
        ValueRangeConstraint(110, 112),
        ValueRangeConstraint(114, 126),
        ValueRangeConstraint(128, 128),
    )


_DocsIfUpChannelScdmaActiveCodes_Type.__name__ = "Unsigned32"
_DocsIfUpChannelScdmaActiveCodes_Object = MibTableColumn
docsIfUpChannelScdmaActiveCodes = _DocsIfUpChannelScdmaActiveCodes_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 11),
    _DocsIfUpChannelScdmaActiveCodes_Type()
)
docsIfUpChannelScdmaActiveCodes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaActiveCodes.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaActiveCodes.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.11.2.1.")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaActiveCodes.setDescription("Applicable for SCDMA channel types only. Number of active codes. Returns zero for Non-SCDMA channel types. Note that legal values from 64..128 MUST be non-prime.")


class _DocsIfUpChannelScdmaCodesPerSlot_Type(Integer32):
    """Custom type docsIfUpChannelScdmaCodesPerSlot based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(2, 32),
    )


_DocsIfUpChannelScdmaCodesPerSlot_Type.__name__ = "Integer32"
_DocsIfUpChannelScdmaCodesPerSlot_Object = MibTableColumn
docsIfUpChannelScdmaCodesPerSlot = _DocsIfUpChannelScdmaCodesPerSlot_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 12),
    _DocsIfUpChannelScdmaCodesPerSlot_Type()
)
docsIfUpChannelScdmaCodesPerSlot.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaCodesPerSlot.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaCodesPerSlot.setUnits("codesperMinislots")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaCodesPerSlot.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.11.2.1.")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaCodesPerSlot.setDescription("Applicable for SCDMA channel types only. The number of SCDMA codes per mini-slot. Returns zero if the value is undefined or unknown or in case of a TDMA or ATDMA channel.")


class _DocsIfUpChannelScdmaFrameSize_Type(Unsigned32):
    """Custom type docsIfUpChannelScdmaFrameSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_DocsIfUpChannelScdmaFrameSize_Type.__name__ = "Unsigned32"
_DocsIfUpChannelScdmaFrameSize_Object = MibTableColumn
docsIfUpChannelScdmaFrameSize = _DocsIfUpChannelScdmaFrameSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 13),
    _DocsIfUpChannelScdmaFrameSize_Type()
)
docsIfUpChannelScdmaFrameSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaFrameSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaFrameSize.setUnits("spreadIntervals")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaFrameSize.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.12.")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaFrameSize.setDescription("Applicable for SCDMA channel types only. SCDMA Frame size in units of spreading intervals. This value returns zero for non-SCDMA Profiles.")


class _DocsIfUpChannelScdmaHoppingSeed_Type(Unsigned32):
    """Custom type docsIfUpChannelScdmaHoppingSeed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_DocsIfUpChannelScdmaHoppingSeed_Type.__name__ = "Unsigned32"
_DocsIfUpChannelScdmaHoppingSeed_Object = MibTableColumn
docsIfUpChannelScdmaHoppingSeed = _DocsIfUpChannelScdmaHoppingSeed_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 14),
    _DocsIfUpChannelScdmaHoppingSeed_Type()
)
docsIfUpChannelScdmaHoppingSeed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaHoppingSeed.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaHoppingSeed.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.14.1.")
if mibBuilder.loadTexts:
    docsIfUpChannelScdmaHoppingSeed.setDescription("Applicable for SCDMA channel types only. 15-bit seed used for code hopping sequence initialization. Returns zero for non-SCDMA channel types. Setting this value to a value different than zero for non-SCDMA channel types returns the error 'wrongValue'.")
_DocsIfUpChannelType_Type = DocsisUpstreamType
_DocsIfUpChannelType_Object = MibTableColumn
docsIfUpChannelType = _DocsIfUpChannelType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 15),
    _DocsIfUpChannelType_Type()
)
docsIfUpChannelType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfUpChannelType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelType.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.1.")
if mibBuilder.loadTexts:
    docsIfUpChannelType.setDescription("Reflects the Upstream channel type. This object returns the value of docsIfCmtsModChannelType for the modulation profile selected in docsIfUpChannelModulationProfile for this row.")
_DocsIfUpChannelCloneFrom_Type = InterfaceIndexOrZero
_DocsIfUpChannelCloneFrom_Object = MibTableColumn
docsIfUpChannelCloneFrom = _DocsIfUpChannelCloneFrom_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 16),
    _DocsIfUpChannelCloneFrom_Type()
)
docsIfUpChannelCloneFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelCloneFrom.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelCloneFrom.setDescription("This object contains the ifIndex value of the physical interface row entry whose parameters are to be adjusted. Upon setting this object to the ifIndex value of a physical interface, the following interface objects values are copied to this entry: docsIfUpChannelFrequency, docsIfUpChannelWidth, docsIfUpChannelModulationProfile, docsIfUpChannelSlotSize, docsIfUpChannelRangingBackoffStart, docsIfUpChannelRangingBackoffEnd, docsIfUpChannelTxBackoffStart, docsIfUpChannelTxBackoffEnd, docsIfUpChannelScdmaActiveCodes, docsIfUpChannelScdmaCodesPerSlot, docsIfUpChannelScdmaFrameSize, docsIfUpChannelScdmaHoppingSeed, docsIfUpChannelType, and docsIfUpChannelPreEqEnable Setting this object to the value of a non-existent or a temporary upstream interface returns the error 'wrongValue'. This object MUST contain a value of zero for physical interfaces entries. Setting this object in row entries that correspond to physical interfaces returns the error 'wrongValue'.")
_DocsIfUpChannelUpdate_Type = TruthValue
_DocsIfUpChannelUpdate_Object = MibTableColumn
docsIfUpChannelUpdate = _DocsIfUpChannelUpdate_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 17),
    _DocsIfUpChannelUpdate_Type()
)
docsIfUpChannelUpdate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelUpdate.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelUpdate.setDescription("Used to perform the copy of adjusted parameters from the temporary interface entry to the physical interface indicated by the docsIfUpChannelCloneFrom object. The transfer is initiated through an SNMP SET to 'true' of this object. A SET to 'true' fails and returns error 'commitFailed' if docsIfUpChannelStatus value is 'notInService', which means that the interface parameters values are not compatible with each other or have not been validated yet. Reading this object always returns 'false'.")
_DocsIfUpChannelStatus_Type = RowStatus
_DocsIfUpChannelStatus_Object = MibTableColumn
docsIfUpChannelStatus = _DocsIfUpChannelStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 18),
    _DocsIfUpChannelStatus_Type()
)
docsIfUpChannelStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelStatus.setDescription("This object is only used for the creation of a temporary upstream row with the purpose of updating the parameters of a physical upstream channel entry. The following restrictions apply to this object: 1. This object is not writable for physical interfaces. 2. Temporary interface entries are only created by a SET of this object to createandWait(5). 3. ifAdminStatus from the Interface MIB RFC 2863 is used to take a physical upstream channel offline, to be consistent with DOCSIS 1.x operation, as indicated in RFC 2670. In addition, o ifAdminStatus 'down' is reflected in this object as 'notInService'. o ifOperStatus 'down' while ifAdminStatus 'up' is reflected in this object as 'notInservice'. 4. Temporary created rows MUST be set to 'active' with the purpose of validating upstream parameter consistency prior to transferring the parameters to the physical interface. Below is a mandatory procedure for adjusting the values of a physical interface: 1. Create a temporary interface entry through an SNMP SET using 'createAndWait'. At this point, the RowStatus reports 'notReady'. The Manager entity uses an ifIndex value outside the operational range of the physical interfaces for the creation of a temporary interface. 2. Set the docsIfUpChannelCloneFrom object to the ifIndex value of the physical row to update. Now docsIfUpChannelStatus reports 'notInService'. 3. Change the upstream parameters to the desired values in the temporary row. 4. Validate that all parameters are consistent by setting docsIfUpChannelStatus to 'active'. A failure to set the RowStatus to 'active' returns the error 'commitFailed', which means the parameters are not compatible with the target physical interface. 5. With docsIfUpChannelStatus 'active', transfer the parameters to the target physical interface by setting the object docsIfUpChannelUpdate to 'true'. 6. Delete the temporary row by setting docsIfUpChannelStatus to 'destroy'.")


class _DocsIfUpChannelPreEqEnable_Type(TruthValue):
    """Custom type docsIfUpChannelPreEqEnable based on TruthValue"""
    defaultValue = 2


_DocsIfUpChannelPreEqEnable_Type.__name__ = "TruthValue"
_DocsIfUpChannelPreEqEnable_Object = MibTableColumn
docsIfUpChannelPreEqEnable = _DocsIfUpChannelPreEqEnable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 2, 1, 19),
    _DocsIfUpChannelPreEqEnable_Type()
)
docsIfUpChannelPreEqEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfUpChannelPreEqEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfUpChannelPreEqEnable.setDescription("At the CMTS, this object is used to enable or disable pre-equalization on the upstream channel represented by this table instance. At the CM, this object is read-only and reflects the status of pre-equalization as represented in the RNG-RSP. Pre-equalization is considered enabled at the CM if a RNG-RSP with pre-equalization data has been received at least once since the last mac reinitialization.")
_DocsIfQosProfileTable_Object = MibTable
docsIfQosProfileTable = _DocsIfQosProfileTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3)
)
if mibBuilder.loadTexts:
    docsIfQosProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfileTable.setDescription("Describes the attributes for each class of service.")
_DocsIfQosProfileEntry_Object = MibTableRow
docsIfQosProfileEntry = _DocsIfQosProfileEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1)
)
docsIfQosProfileEntry.setIndexNames(
    (0, "DOCS-IF-MIB", "docsIfQosProfIndex"),
)
if mibBuilder.loadTexts:
    docsIfQosProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfileEntry.setDescription("Describes the attributes for a single class of service. If implemented as read-create in the Cable Modem Termination System, creation of entries in this table is controlled by the value of docsIfCmtsQosProfilePermissions. If implemented as read-only, entries are created based on information in REG-REQ MAC messages received from cable modems (for Cable Modem Termination System), or based on information extracted from the TFTP option file (for Cable Modem). In the Cable Modem Termination System, read-only entries are removed if no longer referenced by docsIfCmtsServiceTable. An entry in this table MUST not be removed while it is referenced by an entry in docsIfCmServiceTable (Cable Modem) or docsIfCmtsServiceTable (Cable Modem Termination System). An entry in this table SHOULD NOT be changeable while it is referenced by an entry in docsIfCmtsServiceTable. If this table is created automatically, there SHOULD only be a single entry for each Class of Service. Multiple entries with the same Class of Service parameters are NOT RECOMMENDED.")


class _DocsIfQosProfIndex_Type(Integer32):
    """Custom type docsIfQosProfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_DocsIfQosProfIndex_Type.__name__ = "Integer32"
_DocsIfQosProfIndex_Object = MibTableColumn
docsIfQosProfIndex = _DocsIfQosProfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 1),
    _DocsIfQosProfIndex_Type()
)
docsIfQosProfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfQosProfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfIndex.setDescription("The index value that uniquely identifies an entry in the docsIfQosProfileTable.")


class _DocsIfQosProfPriority_Type(Integer32):
    """Custom type docsIfQosProfPriority based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_DocsIfQosProfPriority_Type.__name__ = "Integer32"
_DocsIfQosProfPriority_Object = MibTableColumn
docsIfQosProfPriority = _DocsIfQosProfPriority_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 2),
    _DocsIfQosProfPriority_Type()
)
docsIfQosProfPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfQosProfPriority.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfPriority.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex C.1.1.4.")
if mibBuilder.loadTexts:
    docsIfQosProfPriority.setDescription("A relative priority assigned to this service when allocating bandwidth. Zero indicates lowest priority and seven indicates highest priority. Interpretation of priority is device-specific. MUST NOT be changed while this row is active.")


class _DocsIfQosProfMaxUpBandwidth_Type(Integer32):
    """Custom type docsIfQosProfMaxUpBandwidth based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_DocsIfQosProfMaxUpBandwidth_Type.__name__ = "Integer32"
_DocsIfQosProfMaxUpBandwidth_Object = MibTableColumn
docsIfQosProfMaxUpBandwidth = _DocsIfQosProfMaxUpBandwidth_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 3),
    _DocsIfQosProfMaxUpBandwidth_Type()
)
docsIfQosProfMaxUpBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfQosProfMaxUpBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfMaxUpBandwidth.setUnits("bits per second")
if mibBuilder.loadTexts:
    docsIfQosProfMaxUpBandwidth.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex C.1.1.4.")
if mibBuilder.loadTexts:
    docsIfQosProfMaxUpBandwidth.setDescription("The maximum upstream bandwidth, in bits per second, allowed for a service with this service class. Zero if there is no restriction of upstream bandwidth. MUST NOT be changed while this row is active.")


class _DocsIfQosProfGuarUpBandwidth_Type(Integer32):
    """Custom type docsIfQosProfGuarUpBandwidth based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_DocsIfQosProfGuarUpBandwidth_Type.__name__ = "Integer32"
_DocsIfQosProfGuarUpBandwidth_Object = MibTableColumn
docsIfQosProfGuarUpBandwidth = _DocsIfQosProfGuarUpBandwidth_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 4),
    _DocsIfQosProfGuarUpBandwidth_Type()
)
docsIfQosProfGuarUpBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfQosProfGuarUpBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfGuarUpBandwidth.setUnits("bits per second")
if mibBuilder.loadTexts:
    docsIfQosProfGuarUpBandwidth.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex C.1.1.4.")
if mibBuilder.loadTexts:
    docsIfQosProfGuarUpBandwidth.setDescription("Minimum guaranteed upstream bandwidth, in bits per second, allowed for a service with this service class. MUST NOT be changed while this row is active.")


class _DocsIfQosProfMaxDownBandwidth_Type(Integer32):
    """Custom type docsIfQosProfMaxDownBandwidth based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_DocsIfQosProfMaxDownBandwidth_Type.__name__ = "Integer32"
_DocsIfQosProfMaxDownBandwidth_Object = MibTableColumn
docsIfQosProfMaxDownBandwidth = _DocsIfQosProfMaxDownBandwidth_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 5),
    _DocsIfQosProfMaxDownBandwidth_Type()
)
docsIfQosProfMaxDownBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfQosProfMaxDownBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfMaxDownBandwidth.setUnits("bits per second")
if mibBuilder.loadTexts:
    docsIfQosProfMaxDownBandwidth.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex C.1.1.4.")
if mibBuilder.loadTexts:
    docsIfQosProfMaxDownBandwidth.setDescription("The maximum downstream bandwidth, in bits per second, allowed for a service with this service class. Zero if there is no restriction of downstream bandwidth. MUST NOT be changed while this row is active.")


class _DocsIfQosProfMaxTxBurst_Type(Integer32):
    """Custom type docsIfQosProfMaxTxBurst based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIfQosProfMaxTxBurst_Type.__name__ = "Integer32"
_DocsIfQosProfMaxTxBurst_Object = MibTableColumn
docsIfQosProfMaxTxBurst = _DocsIfQosProfMaxTxBurst_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 6),
    _DocsIfQosProfMaxTxBurst_Type()
)
docsIfQosProfMaxTxBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfQosProfMaxTxBurst.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsIfQosProfMaxTxBurst.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfQosProfMaxTxBurst.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, C.1.1.4.")
if mibBuilder.loadTexts:
    docsIfQosProfMaxTxBurst.setDescription("The maximum number of mini-slots that may be requested for a single upstream transmission. A value of zero means there is no limit. MUST NOT be changed while this row is active. This object has been deprecated and replaced by docsIfQosProfMaxTransmitBurst, to fix a mismatch of the units and value range with respect to the DOCSIS Maximum Upstream Channel Transmit Burst Configuration Setting.")


class _DocsIfQosProfBaselinePrivacy_Type(TruthValue):
    """Custom type docsIfQosProfBaselinePrivacy based on TruthValue"""
    defaultValue = 2


_DocsIfQosProfBaselinePrivacy_Type.__name__ = "TruthValue"
_DocsIfQosProfBaselinePrivacy_Object = MibTableColumn
docsIfQosProfBaselinePrivacy = _DocsIfQosProfBaselinePrivacy_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 7),
    _DocsIfQosProfBaselinePrivacy_Type()
)
docsIfQosProfBaselinePrivacy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfQosProfBaselinePrivacy.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfBaselinePrivacy.setDescription("Indicates whether Baseline Privacy is enabled for this service class. MUST NOT be changed while this row is active.")
_DocsIfQosProfStatus_Type = RowStatus
_DocsIfQosProfStatus_Object = MibTableColumn
docsIfQosProfStatus = _DocsIfQosProfStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 8),
    _DocsIfQosProfStatus_Type()
)
docsIfQosProfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfQosProfStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfStatus.setDescription("This is object is used to create or delete rows in this table. This object MUST NOT be changed from active while the row is referenced by any entry in either docsIfCmServiceTable (on the CM) or docsIfCmtsServiceTable (on the CMTS).")


class _DocsIfQosProfMaxTransmitBurst_Type(Integer32):
    """Custom type docsIfQosProfMaxTransmitBurst based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIfQosProfMaxTransmitBurst_Type.__name__ = "Integer32"
_DocsIfQosProfMaxTransmitBurst_Object = MibTableColumn
docsIfQosProfMaxTransmitBurst = _DocsIfQosProfMaxTransmitBurst_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 9),
    _DocsIfQosProfMaxTransmitBurst_Type()
)
docsIfQosProfMaxTransmitBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfQosProfMaxTransmitBurst.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfMaxTransmitBurst.setUnits("bytes")
if mibBuilder.loadTexts:
    docsIfQosProfMaxTransmitBurst.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex C.1.1.4.")
if mibBuilder.loadTexts:
    docsIfQosProfMaxTransmitBurst.setDescription("The maximum number of bytes that may be requested for a single upstream transmission. A value of zero means there is no limit. Note: This value does not include any physical layer overhead. MUST NOT be changed while this row is active.")
_DocsIfQosProfStorageType_Type = StorageType
_DocsIfQosProfStorageType_Object = MibTableColumn
docsIfQosProfStorageType = _DocsIfQosProfStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 3, 1, 10),
    _DocsIfQosProfStorageType_Type()
)
docsIfQosProfStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfQosProfStorageType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfQosProfStorageType.setDescription("The storage type for this conceptual row. Entries with this object set to permanent(4) do not require write operations for writable objects.")
_DocsIfSignalQualityTable_Object = MibTable
docsIfSignalQualityTable = _DocsIfSignalQualityTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4)
)
if mibBuilder.loadTexts:
    docsIfSignalQualityTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSignalQualityTable.setDescription("At the CM, describes the PHY signal quality of downstream channels. At the CMTS, this object describes the PHY signal quality of upstream channels. At the CMTS, this table MAY exclude contention intervals.")
_DocsIfSignalQualityEntry_Object = MibTableRow
docsIfSignalQualityEntry = _DocsIfSignalQualityEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1)
)
docsIfSignalQualityEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfSignalQualityEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSignalQualityEntry.setDescription("At the CM, this object describes the PHY characteristics of a downstream channel. At the CMTS, it describes the PHY signal quality of an upstream channel. An entry in this table exists for each ifEntry with an ifType of docsCableDownstream(128) for Cable Modems. For DOCSIS 1.1 Cable Modem Termination Systems, an entry exists for each ifEntry with an ifType of docsCableUpstream (129). For DOCSIS 2.0 Cable Modem Termination Systems, an entry exists for each ifEntry with an ifType of docsCableUpstreamChannel (205).")
_DocsIfSigQIncludesContention_Type = TruthValue
_DocsIfSigQIncludesContention_Object = MibTableColumn
docsIfSigQIncludesContention = _DocsIfSigQIncludesContention_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 1),
    _DocsIfSigQIncludesContention_Type()
)
docsIfSigQIncludesContention.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQIncludesContention.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQIncludesContention.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.4.1")
if mibBuilder.loadTexts:
    docsIfSigQIncludesContention.setDescription("true(1) if this CMTS includes contention intervals in the counters in this table. Always false(2) for CMs.")
_DocsIfSigQUnerroreds_Type = Counter32
_DocsIfSigQUnerroreds_Object = MibTableColumn
docsIfSigQUnerroreds = _DocsIfSigQUnerroreds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 2),
    _DocsIfSigQUnerroreds_Type()
)
docsIfSigQUnerroreds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQUnerroreds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQUnerroreds.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfSigQUnerroreds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Sections 6.2.4, and 6.3.6.")
if mibBuilder.loadTexts:
    docsIfSigQUnerroreds.setDescription("Codewords received on this channel without error. This includes all codewords, whether or not they were part of frames destined for this device. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfSigQCorrecteds_Type = Counter32
_DocsIfSigQCorrecteds_Object = MibTableColumn
docsIfSigQCorrecteds = _DocsIfSigQCorrecteds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 3),
    _DocsIfSigQCorrecteds_Type()
)
docsIfSigQCorrecteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQCorrecteds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQCorrecteds.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfSigQCorrecteds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Sections 6.2.4, and 6.3.6.")
if mibBuilder.loadTexts:
    docsIfSigQCorrecteds.setDescription("Codewords received on this channel with correctable errors. This includes all codewords, whether or not they were part of frames destined for this device. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfSigQUncorrectables_Type = Counter32
_DocsIfSigQUncorrectables_Object = MibTableColumn
docsIfSigQUncorrectables = _DocsIfSigQUncorrectables_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 4),
    _DocsIfSigQUncorrectables_Type()
)
docsIfSigQUncorrectables.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQUncorrectables.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQUncorrectables.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfSigQUncorrectables.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Sections 6.2.4, and 6.3.6.")
if mibBuilder.loadTexts:
    docsIfSigQUncorrectables.setDescription("Codewords received on this channel with uncorrectable errors. This includes all codewords, whether or not they were part of frames destined for this device. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfSigQSignalNoise_Type = TenthdB
_DocsIfSigQSignalNoise_Object = MibTableColumn
docsIfSigQSignalNoise = _DocsIfSigQSignalNoise_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 5),
    _DocsIfSigQSignalNoise_Type()
)
docsIfSigQSignalNoise.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQSignalNoise.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQSignalNoise.setUnits("TenthdB")
if mibBuilder.loadTexts:
    docsIfSigQSignalNoise.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 4-1 and 4-2")
if mibBuilder.loadTexts:
    docsIfSigQSignalNoise.setDescription("Signal/Noise ratio as perceived for this channel. At the CM, this object describes the Signal/Noise of the downstream channel. At the CMTS, it describes the average Signal/Noise of the upstream channel.")


class _DocsIfSigQMicroreflections_Type(Integer32):
    """Custom type docsIfSigQMicroreflections based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIfSigQMicroreflections_Type.__name__ = "Integer32"
_DocsIfSigQMicroreflections_Object = MibTableColumn
docsIfSigQMicroreflections = _DocsIfSigQMicroreflections_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 6),
    _DocsIfSigQMicroreflections_Type()
)
docsIfSigQMicroreflections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQMicroreflections.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQMicroreflections.setUnits("-dBc")
if mibBuilder.loadTexts:
    docsIfSigQMicroreflections.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 4-1 and 4-2")
if mibBuilder.loadTexts:
    docsIfSigQMicroreflections.setDescription("Microreflections, including in-channel response as perceived on this interface, measured in dBc below the signal level. This object is not assumed to return an absolutely accurate value, but it gives a rough indication of microreflections received on this interface. It is up to the implementer to provide information as accurately as possible.")
_DocsIfSigQEqualizationData_Type = DocsEqualizerData
_DocsIfSigQEqualizationData_Object = MibTableColumn
docsIfSigQEqualizationData = _DocsIfSigQEqualizationData_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 7),
    _DocsIfSigQEqualizationData_Type()
)
docsIfSigQEqualizationData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQEqualizationData.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQEqualizationData.setReference("DOCSIS Radio Frequency Interface Specification, Figure 6-23.")
if mibBuilder.loadTexts:
    docsIfSigQEqualizationData.setDescription("At the CM, this object returns the equalization data for the downstream channel. At the CMTS, this object is not applicable and is not instantiated. Note that previous CMTS implementations may instantiate this object in two ways: - An equalization value indicating an equalization average for the upstream channel. Those values have vendor-dependent interpretations. - Return a zero-length OCTET STRING to indicate that the value is unknown or if there is no equalization data available or defined.")
_DocsIfSigQExtUnerroreds_Type = Counter64
_DocsIfSigQExtUnerroreds_Object = MibTableColumn
docsIfSigQExtUnerroreds = _DocsIfSigQExtUnerroreds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 8),
    _DocsIfSigQExtUnerroreds_Type()
)
docsIfSigQExtUnerroreds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQExtUnerroreds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQExtUnerroreds.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfSigQExtUnerroreds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Sections 6.2.4, and 6.3.6.")
if mibBuilder.loadTexts:
    docsIfSigQExtUnerroreds.setDescription("Codewords received on this channel without error. This includes all codewords, whether or not they were part of frames destined for this device. This is the 64-bit version of docsIfSigQUnerroreds. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfSigQExtCorrecteds_Type = Counter64
_DocsIfSigQExtCorrecteds_Object = MibTableColumn
docsIfSigQExtCorrecteds = _DocsIfSigQExtCorrecteds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 9),
    _DocsIfSigQExtCorrecteds_Type()
)
docsIfSigQExtCorrecteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQExtCorrecteds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQExtCorrecteds.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfSigQExtCorrecteds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Sections 6.2.4, and 6.3.6.")
if mibBuilder.loadTexts:
    docsIfSigQExtCorrecteds.setDescription("Codewords received on this channel with correctable errors. This includes all codewords, whether or not they were part of frames destined for this device. This is the 64-bit version of docsIfSigQCorrecteds. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfSigQExtUncorrectables_Type = Counter64
_DocsIfSigQExtUncorrectables_Object = MibTableColumn
docsIfSigQExtUncorrectables = _DocsIfSigQExtUncorrectables_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 4, 1, 10),
    _DocsIfSigQExtUncorrectables_Type()
)
docsIfSigQExtUncorrectables.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfSigQExtUncorrectables.setStatus("current")
if mibBuilder.loadTexts:
    docsIfSigQExtUncorrectables.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfSigQExtUncorrectables.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Sections 6.2.4, 6.3.6.")
if mibBuilder.loadTexts:
    docsIfSigQExtUncorrectables.setDescription("Codewords received on this channel with uncorrectable errors. This includes all codewords, whether or not they were part of frames destined for this device. This is the 64-bit version of docsIfSigQUncorrectables. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfDocsisBaseCapability_Type = DocsisVersion
_DocsIfDocsisBaseCapability_Object = MibScalar
docsIfDocsisBaseCapability = _DocsIfDocsisBaseCapability_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 1, 5),
    _DocsIfDocsisBaseCapability_Type()
)
docsIfDocsisBaseCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfDocsisBaseCapability.setStatus("current")
if mibBuilder.loadTexts:
    docsIfDocsisBaseCapability.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex G.")
if mibBuilder.loadTexts:
    docsIfDocsisBaseCapability.setDescription("Indication of the DOCSIS capability of the device.")
_DocsIfCmObjects_ObjectIdentity = ObjectIdentity
docsIfCmObjects = _DocsIfCmObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2)
)
_DocsIfCmMacTable_Object = MibTable
docsIfCmMacTable = _DocsIfCmMacTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 1)
)
if mibBuilder.loadTexts:
    docsIfCmMacTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmMacTable.setDescription("Describes the attributes of each CM MAC interface, extending the information available from ifEntry.")
_DocsIfCmMacEntry_Object = MibTableRow
docsIfCmMacEntry = _DocsIfCmMacEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 1, 1)
)
docsIfCmMacEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfCmMacEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmMacEntry.setDescription("An entry containing objects describing attributes of each MAC entry, extending the information in ifEntry. An entry in this table exists for each ifEntry with an ifType of docsCableMaclayer(127).")
_DocsIfCmCmtsAddress_Type = MacAddress
_DocsIfCmCmtsAddress_Object = MibTableColumn
docsIfCmCmtsAddress = _DocsIfCmCmtsAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 1, 1, 1),
    _DocsIfCmCmtsAddress_Type()
)
docsIfCmCmtsAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmCmtsAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmCmtsAddress.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.2.2.")
if mibBuilder.loadTexts:
    docsIfCmCmtsAddress.setDescription("Identifies the CMTS that is believed to control this MAC domain. At the CM, this will be the source address from SYNC, MAP, and other MAC-layer messages. If the CMTS is unknown, returns 00-00-00-00-00-00.")


class _DocsIfCmCapabilities_Type(Bits):
    """Custom type docsIfCmCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("atmCells", 0),
          ("concatenation", 1))
    )

_DocsIfCmCapabilities_Type.__name__ = "Bits"
_DocsIfCmCapabilities_Object = MibTableColumn
docsIfCmCapabilities = _DocsIfCmCapabilities_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 1, 1, 2),
    _DocsIfCmCapabilities_Type()
)
docsIfCmCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmCapabilities.setDescription("Identifies the capabilities of the MAC implementation at this interface. Note that packet transmission is always supported. Therefore, there is no specific bit required to explicitly indicate this capability. Note that BITS objects are encoded most significant bit first. For example, if bit 1 is set, the value of this object is the octet string '40'H.")


class _DocsIfCmRangingRespTimeout_Type(TimeTicks):
    """Custom type docsIfCmRangingRespTimeout based on TimeTicks"""
    defaultValue = 20


_DocsIfCmRangingRespTimeout_Type.__name__ = "TimeTicks"
_DocsIfCmRangingRespTimeout_Object = MibTableColumn
docsIfCmRangingRespTimeout = _DocsIfCmRangingRespTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 1, 1, 3),
    _DocsIfCmRangingRespTimeout_Type()
)
docsIfCmRangingRespTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmRangingRespTimeout.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsIfCmRangingRespTimeout.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.1.6.")
if mibBuilder.loadTexts:
    docsIfCmRangingRespTimeout.setDescription("Waiting time for a Ranging Response packet. This object has been obsoleted and replaced by docsIfCmRangingTimeout to correct the typing to TimeInterval.")


class _DocsIfCmRangingTimeout_Type(TimeInterval):
    """Custom type docsIfCmRangingTimeout based on TimeInterval"""
    defaultValue = 20


_DocsIfCmRangingTimeout_Type.__name__ = "TimeInterval"
_DocsIfCmRangingTimeout_Object = MibTableColumn
docsIfCmRangingTimeout = _DocsIfCmRangingTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 1, 1, 4),
    _DocsIfCmRangingTimeout_Type()
)
docsIfCmRangingTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmRangingTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmRangingTimeout.setUnits("HundredOfSeconds")
if mibBuilder.loadTexts:
    docsIfCmRangingTimeout.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.1.6, timer T3.")
if mibBuilder.loadTexts:
    docsIfCmRangingTimeout.setDescription("Waiting time for a Ranging Response packet. This object MUST NOT persist at reinitialization of the managed system.")
_DocsIfCmStatusTable_Object = MibTable
docsIfCmStatusTable = _DocsIfCmStatusTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2)
)
if mibBuilder.loadTexts:
    docsIfCmStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusTable.setDescription("This table maintains a number of status objects and counters for Cable Modems.")
_DocsIfCmStatusEntry_Object = MibTableRow
docsIfCmStatusEntry = _DocsIfCmStatusEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1)
)
docsIfCmStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfCmStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusEntry.setDescription("A set of status objects and counters for a single MAC layer instance in Cable Modem. An entry in this table exists for each ifEntry with an ifType of docsCableMaclayer(127).")


class _DocsIfCmStatusValue_Type(Integer32):
    """Custom type docsIfCmStatusValue based on Integer32"""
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
              9,
              10,
              11,
              12,
              13)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("notReady", 2),
          ("notSynchronized", 3),
          ("phySynchronized", 4),
          ("usParametersAcquired", 5),
          ("rangingComplete", 6),
          ("ipComplete", 7),
          ("todEstablished", 8),
          ("securityEstablished", 9),
          ("paramTransferComplete", 10),
          ("registrationComplete", 11),
          ("operational", 12),
          ("accessDenied", 13))
    )


_DocsIfCmStatusValue_Type.__name__ = "Integer32"
_DocsIfCmStatusValue_Object = MibTableColumn
docsIfCmStatusValue = _DocsIfCmStatusValue_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 1),
    _DocsIfCmStatusValue_Type()
)
docsIfCmStatusValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusValue.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusValue.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 11.2. Data-Over-Cable Service Interface Specifications: Operations Support System Interface Specification SP-OSSIv2.0-I09-050812, Section 6.3.4.2.")
if mibBuilder.loadTexts:
    docsIfCmStatusValue.setDescription("Current Cable Modem connectivity state, as specified in the RF Interface Specification. Interpretations for state values 1-12 are clearly outlined in the SP-RFI reference given below. The state value accessDenied(13) indicates the CMTS has sent a Registration Aborted message to the CM. The same state is reported as accessDenied(7) by the CMTS object docsIfCmtsCmStatusValue.")


class _DocsIfCmStatusCode_Type(OctetString):
    """Custom type docsIfCmStatusCode based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(5, 5),
        ValueSizeConstraint(6, 6),
    )


_DocsIfCmStatusCode_Type.__name__ = "OctetString"
_DocsIfCmStatusCode_Object = MibTableColumn
docsIfCmStatusCode = _DocsIfCmStatusCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 2),
    _DocsIfCmStatusCode_Type()
)
docsIfCmStatusCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusCode.setReference("Data-Over-Cable Service Interface Specifications: Operations Support System Interface Specification SP-OSSIv2.0-I09-050812, Annex D.")
if mibBuilder.loadTexts:
    docsIfCmStatusCode.setDescription("Status code for a Cable Modem as defined in the OSSI Specification. The status code consists of a single character indicating error groups, followed by a two- or three-digit number indicating the status condition, followed by a decimal. An example of a returned value could be 'T101.0'. The zero-length OCTET STRING indicates no status code yet registered.")
_DocsIfCmStatusTxPower_Type = TenthdBmV
_DocsIfCmStatusTxPower_Object = MibTableColumn
docsIfCmStatusTxPower = _DocsIfCmStatusTxPower_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 3),
    _DocsIfCmStatusTxPower_Type()
)
docsIfCmStatusTxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusTxPower.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusTxPower.setUnits("TenthdBmV")
if mibBuilder.loadTexts:
    docsIfCmStatusTxPower.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.18.")
if mibBuilder.loadTexts:
    docsIfCmStatusTxPower.setDescription("The operational transmit power for the attached upstream channel.")
_DocsIfCmStatusResets_Type = Counter32
_DocsIfCmStatusResets_Object = MibTableColumn
docsIfCmStatusResets = _DocsIfCmStatusResets_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 4),
    _DocsIfCmStatusResets_Type()
)
docsIfCmStatusResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusResets.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusResets.setUnits("resets")
if mibBuilder.loadTexts:
    docsIfCmStatusResets.setDescription("Number of times the CM reset or initialized this interface. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusLostSyncs_Type = Counter32
_DocsIfCmStatusLostSyncs_Object = MibTableColumn
docsIfCmStatusLostSyncs = _DocsIfCmStatusLostSyncs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 5),
    _DocsIfCmStatusLostSyncs_Type()
)
docsIfCmStatusLostSyncs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusLostSyncs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusLostSyncs.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.2.")
if mibBuilder.loadTexts:
    docsIfCmStatusLostSyncs.setDescription("Number of times the CM lost synchronization with the downstream channel. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusInvalidMaps_Type = Counter32
_DocsIfCmStatusInvalidMaps_Object = MibTableColumn
docsIfCmStatusInvalidMaps = _DocsIfCmStatusInvalidMaps_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 6),
    _DocsIfCmStatusInvalidMaps_Type()
)
docsIfCmStatusInvalidMaps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidMaps.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidMaps.setUnits("maps")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidMaps.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.4.")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidMaps.setDescription("Number of times the CM received invalid MAP messages. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusInvalidUcds_Type = Counter32
_DocsIfCmStatusInvalidUcds_Object = MibTableColumn
docsIfCmStatusInvalidUcds = _DocsIfCmStatusInvalidUcds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 7),
    _DocsIfCmStatusInvalidUcds_Type()
)
docsIfCmStatusInvalidUcds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidUcds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidUcds.setUnits("messages")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidUcds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.3.")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidUcds.setDescription("Number of times the CM received invalid UCD messages. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusInvalidRangingResponses_Type = Counter32
_DocsIfCmStatusInvalidRangingResponses_Object = MibTableColumn
docsIfCmStatusInvalidRangingResponses = _DocsIfCmStatusInvalidRangingResponses_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 8),
    _DocsIfCmStatusInvalidRangingResponses_Type()
)
docsIfCmStatusInvalidRangingResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidRangingResponses.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidRangingResponses.setUnits("messages")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidRangingResponses.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.6.")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidRangingResponses.setDescription("Number of times the CM received invalid ranging response messages. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusInvalidRegistrationResponses_Type = Counter32
_DocsIfCmStatusInvalidRegistrationResponses_Object = MibTableColumn
docsIfCmStatusInvalidRegistrationResponses = _DocsIfCmStatusInvalidRegistrationResponses_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 9),
    _DocsIfCmStatusInvalidRegistrationResponses_Type()
)
docsIfCmStatusInvalidRegistrationResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidRegistrationResponses.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidRegistrationResponses.setUnits("messages")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidRegistrationResponses.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.8.")
if mibBuilder.loadTexts:
    docsIfCmStatusInvalidRegistrationResponses.setDescription("Number of times the CM received invalid registration response messages. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusT1Timeouts_Type = Counter32
_DocsIfCmStatusT1Timeouts_Object = MibTableColumn
docsIfCmStatusT1Timeouts = _DocsIfCmStatusT1Timeouts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 10),
    _DocsIfCmStatusT1Timeouts_Type()
)
docsIfCmStatusT1Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusT1Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusT1Timeouts.setUnits("timeouts")
if mibBuilder.loadTexts:
    docsIfCmStatusT1Timeouts.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Figure 9-2.")
if mibBuilder.loadTexts:
    docsIfCmStatusT1Timeouts.setDescription("Number of times counter T1 expired in the CM. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusT2Timeouts_Type = Counter32
_DocsIfCmStatusT2Timeouts_Object = MibTableColumn
docsIfCmStatusT2Timeouts = _DocsIfCmStatusT2Timeouts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 11),
    _DocsIfCmStatusT2Timeouts_Type()
)
docsIfCmStatusT2Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusT2Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusT2Timeouts.setUnits("timeouts")
if mibBuilder.loadTexts:
    docsIfCmStatusT2Timeouts.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Figure 9-2.")
if mibBuilder.loadTexts:
    docsIfCmStatusT2Timeouts.setDescription("Number of times counter T2 expired in the CM. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusT3Timeouts_Type = Counter32
_DocsIfCmStatusT3Timeouts_Object = MibTableColumn
docsIfCmStatusT3Timeouts = _DocsIfCmStatusT3Timeouts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 12),
    _DocsIfCmStatusT3Timeouts_Type()
)
docsIfCmStatusT3Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusT3Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusT3Timeouts.setUnits("timeouts")
if mibBuilder.loadTexts:
    docsIfCmStatusT3Timeouts.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Figure 9-2.")
if mibBuilder.loadTexts:
    docsIfCmStatusT3Timeouts.setDescription("Number of times counter T3 expired in the CM. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusT4Timeouts_Type = Counter32
_DocsIfCmStatusT4Timeouts_Object = MibTableColumn
docsIfCmStatusT4Timeouts = _DocsIfCmStatusT4Timeouts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 13),
    _DocsIfCmStatusT4Timeouts_Type()
)
docsIfCmStatusT4Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusT4Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusT4Timeouts.setUnits("timeouts")
if mibBuilder.loadTexts:
    docsIfCmStatusT4Timeouts.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Figure 9-2.")
if mibBuilder.loadTexts:
    docsIfCmStatusT4Timeouts.setDescription("Number of times counter T4 expired in the CM. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusRangingAborteds_Type = Counter32
_DocsIfCmStatusRangingAborteds_Object = MibTableColumn
docsIfCmStatusRangingAborteds = _DocsIfCmStatusRangingAborteds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 14),
    _DocsIfCmStatusRangingAborteds_Type()
)
docsIfCmStatusRangingAborteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusRangingAborteds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusRangingAborteds.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmStatusRangingAborteds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.3.3.")
if mibBuilder.loadTexts:
    docsIfCmStatusRangingAborteds.setDescription("Number of times the ranging process was aborted by the CMTS. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusDocsisOperMode_Type = DocsisQosVersion
_DocsIfCmStatusDocsisOperMode_Object = MibTableColumn
docsIfCmStatusDocsisOperMode = _DocsIfCmStatusDocsisOperMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 15),
    _DocsIfCmStatusDocsisOperMode_Type()
)
docsIfCmStatusDocsisOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusDocsisOperMode.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusDocsisOperMode.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex G.")
if mibBuilder.loadTexts:
    docsIfCmStatusDocsisOperMode.setDescription("Indication of whether the device has registered using 1.0 Class of Service or 1.1 Quality of Service. An unregistered CM SHOULD indicate 'docsis11' for a docsIfDocsisBaseCapability value of DOCSIS 1.1/2.0. An unregistered CM SHOULD indicate 'docsis10' for a docsIfDocsisBaseCapability value of DOCSIS 1.0.")
_DocsIfCmStatusModulationType_Type = DocsisUpstreamType
_DocsIfCmStatusModulationType_Object = MibTableColumn
docsIfCmStatusModulationType = _DocsIfCmStatusModulationType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 16),
    _DocsIfCmStatusModulationType_Type()
)
docsIfCmStatusModulationType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusModulationType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusModulationType.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.1.")
if mibBuilder.loadTexts:
    docsIfCmStatusModulationType.setDescription("Indicates modulation type status currently used by the CM. Since this object specifically identifies PHY mode, the shared upstream channel type is not permitted.")
_DocsIfCmStatusEqualizationData_Type = DocsEqualizerData
_DocsIfCmStatusEqualizationData_Object = MibTableColumn
docsIfCmStatusEqualizationData = _DocsIfCmStatusEqualizationData_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 17),
    _DocsIfCmStatusEqualizationData_Type()
)
docsIfCmStatusEqualizationData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusEqualizationData.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusEqualizationData.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Figure 8-23.")
if mibBuilder.loadTexts:
    docsIfCmStatusEqualizationData.setDescription("Pre-equalization data for this CM after convolution with data indicated in the RNG-RSP. This data is valid when docsIfUpChannelPreEqEnable is set to true.")
_DocsIfCmStatusUCCs_Type = Counter32
_DocsIfCmStatusUCCs_Object = MibTableColumn
docsIfCmStatusUCCs = _DocsIfCmStatusUCCs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 18),
    _DocsIfCmStatusUCCs_Type()
)
docsIfCmStatusUCCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusUCCs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusUCCs.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmStatusUCCs.setDescription("The number of successful Upstream Channel Change transactions. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmStatusUCCFails_Type = Counter32
_DocsIfCmStatusUCCFails_Object = MibTableColumn
docsIfCmStatusUCCFails = _DocsIfCmStatusUCCFails_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 2, 1, 19),
    _DocsIfCmStatusUCCFails_Type()
)
docsIfCmStatusUCCFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmStatusUCCFails.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmStatusUCCFails.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmStatusUCCFails.setDescription("The number of failed Upstream Channel Change transactions. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmServiceTable_Object = MibTable
docsIfCmServiceTable = _DocsIfCmServiceTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3)
)
if mibBuilder.loadTexts:
    docsIfCmServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceTable.setDescription("Describes the attributes of each upstream service queue on a CM.")
_DocsIfCmServiceEntry_Object = MibTableRow
docsIfCmServiceEntry = _DocsIfCmServiceEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1)
)
docsIfCmServiceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IF-MIB", "docsIfCmServiceId"),
)
if mibBuilder.loadTexts:
    docsIfCmServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceEntry.setDescription("Describes the attributes of an upstream bandwidth service queue. An entry in this table exists for each Service ID. The primary index is an ifIndex with an ifType of docsCableMaclayer(127).")


class _DocsIfCmServiceId_Type(Integer32):
    """Custom type docsIfCmServiceId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_DocsIfCmServiceId_Type.__name__ = "Integer32"
_DocsIfCmServiceId_Object = MibTableColumn
docsIfCmServiceId = _DocsIfCmServiceId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 1),
    _DocsIfCmServiceId_Type()
)
docsIfCmServiceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfCmServiceId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceId.setDescription("Identifies a service queue for upstream bandwidth. The attributes of this service queue are shared between the CM and the CMTS. The CMTS allocates upstream bandwidth to this service queue based on requests from the CM and on the class of service associated with this queue.")


class _DocsIfCmServiceQosProfile_Type(Integer32):
    """Custom type docsIfCmServiceQosProfile based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_DocsIfCmServiceQosProfile_Type.__name__ = "Integer32"
_DocsIfCmServiceQosProfile_Object = MibTableColumn
docsIfCmServiceQosProfile = _DocsIfCmServiceQosProfile_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 2),
    _DocsIfCmServiceQosProfile_Type()
)
docsIfCmServiceQosProfile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmServiceQosProfile.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceQosProfile.setDescription("The index in docsIfQosProfileTable describing the quality of service attributes associated with this particular service. If no associated entry in docsIfQosProfileTable exists, this object returns a value of zero.")
_DocsIfCmServiceTxSlotsImmed_Type = Counter32
_DocsIfCmServiceTxSlotsImmed_Object = MibTableColumn
docsIfCmServiceTxSlotsImmed = _DocsIfCmServiceTxSlotsImmed_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 3),
    _DocsIfCmServiceTxSlotsImmed_Type()
)
docsIfCmServiceTxSlotsImmed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmServiceTxSlotsImmed.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceTxSlotsImmed.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmServiceTxSlotsImmed.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.4.")
if mibBuilder.loadTexts:
    docsIfCmServiceTxSlotsImmed.setDescription("The number of upstream mini-slots that have been used to transmit data PDUs in immediate (contention) mode. This includes only those PDUs that are presumed to have arrived at the head-end (i.e., those that were explicitly acknowledged). It does not include retransmission attempts or mini-slots used by requests. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmServiceTxSlotsDed_Type = Counter32
_DocsIfCmServiceTxSlotsDed_Object = MibTableColumn
docsIfCmServiceTxSlotsDed = _DocsIfCmServiceTxSlotsDed_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 4),
    _DocsIfCmServiceTxSlotsDed_Type()
)
docsIfCmServiceTxSlotsDed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmServiceTxSlotsDed.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceTxSlotsDed.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmServiceTxSlotsDed.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.4.")
if mibBuilder.loadTexts:
    docsIfCmServiceTxSlotsDed.setDescription("The number of upstream mini-slots that have been used to transmit data PDUs in dedicated mode (i.e., as a result of a unicast Data Grant). Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmServiceTxRetries_Type = Counter32
_DocsIfCmServiceTxRetries_Object = MibTableColumn
docsIfCmServiceTxRetries = _DocsIfCmServiceTxRetries_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 5),
    _DocsIfCmServiceTxRetries_Type()
)
docsIfCmServiceTxRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmServiceTxRetries.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceTxRetries.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmServiceTxRetries.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.4.")
if mibBuilder.loadTexts:
    docsIfCmServiceTxRetries.setDescription("The number of attempts to transmit data PDUs containing requests for acknowledgment that did not result in acknowledgment. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmServiceTxExceededs_Type = Counter32
_DocsIfCmServiceTxExceededs_Object = MibTableColumn
docsIfCmServiceTxExceededs = _DocsIfCmServiceTxExceededs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 6),
    _DocsIfCmServiceTxExceededs_Type()
)
docsIfCmServiceTxExceededs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmServiceTxExceededs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceTxExceededs.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmServiceTxExceededs.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.4.")
if mibBuilder.loadTexts:
    docsIfCmServiceTxExceededs.setDescription("The number of data PDU transmission failures due to excessive retries without acknowledgment. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmServiceRqRetries_Type = Counter32
_DocsIfCmServiceRqRetries_Object = MibTableColumn
docsIfCmServiceRqRetries = _DocsIfCmServiceRqRetries_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 7),
    _DocsIfCmServiceRqRetries_Type()
)
docsIfCmServiceRqRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmServiceRqRetries.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceRqRetries.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmServiceRqRetries.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.4.")
if mibBuilder.loadTexts:
    docsIfCmServiceRqRetries.setDescription("The number of attempts to transmit bandwidth requests that did not result in acknowledgment. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmServiceRqExceededs_Type = Counter32
_DocsIfCmServiceRqExceededs_Object = MibTableColumn
docsIfCmServiceRqExceededs = _DocsIfCmServiceRqExceededs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 8),
    _DocsIfCmServiceRqExceededs_Type()
)
docsIfCmServiceRqExceededs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmServiceRqExceededs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceRqExceededs.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmServiceRqExceededs.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.4.")
if mibBuilder.loadTexts:
    docsIfCmServiceRqExceededs.setDescription("The number of requests for bandwidth that failed due to excessive retries without acknowledgment. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmServiceExtTxSlotsImmed_Type = Counter64
_DocsIfCmServiceExtTxSlotsImmed_Object = MibTableColumn
docsIfCmServiceExtTxSlotsImmed = _DocsIfCmServiceExtTxSlotsImmed_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 9),
    _DocsIfCmServiceExtTxSlotsImmed_Type()
)
docsIfCmServiceExtTxSlotsImmed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmServiceExtTxSlotsImmed.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceExtTxSlotsImmed.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmServiceExtTxSlotsImmed.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.4.")
if mibBuilder.loadTexts:
    docsIfCmServiceExtTxSlotsImmed.setDescription("The number of upstream mini-slots that have been used to transmit data PDUs in immediate (contention) mode. This includes only those PDUs that are presumed to have arrived at the head-end (i.e., those that were explicitly acknowledged). It does not include retransmission attempts or mini-slots used by requests. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmServiceExtTxSlotsDed_Type = Counter64
_DocsIfCmServiceExtTxSlotsDed_Object = MibTableColumn
docsIfCmServiceExtTxSlotsDed = _DocsIfCmServiceExtTxSlotsDed_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 2, 3, 1, 10),
    _DocsIfCmServiceExtTxSlotsDed_Type()
)
docsIfCmServiceExtTxSlotsDed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmServiceExtTxSlotsDed.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmServiceExtTxSlotsDed.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmServiceExtTxSlotsDed.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.4.")
if mibBuilder.loadTexts:
    docsIfCmServiceExtTxSlotsDed.setDescription("The number of upstream mini-slots that have been used to transmit data PDUs in dedicated mode (i.e., as a result of a unicast Data Grant). Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsObjects_ObjectIdentity = ObjectIdentity
docsIfCmtsObjects = _DocsIfCmtsObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3)
)
_DocsIfCmtsMacTable_Object = MibTable
docsIfCmtsMacTable = _DocsIfCmtsMacTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1)
)
if mibBuilder.loadTexts:
    docsIfCmtsMacTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsMacTable.setDescription("Describes the attributes of each CMTS MAC interface, extending the information available from ifEntry. Mandatory for all CMTS devices.")
_DocsIfCmtsMacEntry_Object = MibTableRow
docsIfCmtsMacEntry = _DocsIfCmtsMacEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1, 1)
)
docsIfCmtsMacEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfCmtsMacEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsMacEntry.setDescription("An entry containing objects describing attributes of each MAC entry, extending the information in ifEntry. An entry in this table exists for each ifEntry with an ifType of docsCableMaclayer(127).")


class _DocsIfCmtsCapabilities_Type(Bits):
    """Custom type docsIfCmtsCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("atmCells", 0),
          ("concatenation", 1))
    )

_DocsIfCmtsCapabilities_Type.__name__ = "Bits"
_DocsIfCmtsCapabilities_Object = MibTableColumn
docsIfCmtsCapabilities = _DocsIfCmtsCapabilities_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1, 1, 1),
    _DocsIfCmtsCapabilities_Type()
)
docsIfCmtsCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCapabilities.setDescription("Identifies the capabilities of the CMTS MAC implementation at this interface. Note that packet transmission is always supported. Therefore, there is no specific bit required to explicitly indicate this capability. Note that BITS objects are encoded most significant bit first. For example, if bit 1 is set, the value of this object is the octet string '40'H.")


class _DocsIfCmtsSyncInterval_Type(Integer32):
    """Custom type docsIfCmtsSyncInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 200),
    )


_DocsIfCmtsSyncInterval_Type.__name__ = "Integer32"
_DocsIfCmtsSyncInterval_Object = MibTableColumn
docsIfCmtsSyncInterval = _DocsIfCmtsSyncInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1, 1, 2),
    _DocsIfCmtsSyncInterval_Type()
)
docsIfCmtsSyncInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmtsSyncInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsSyncInterval.setUnits("Milliseconds")
if mibBuilder.loadTexts:
    docsIfCmtsSyncInterval.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.3.")
if mibBuilder.loadTexts:
    docsIfCmtsSyncInterval.setDescription("The interval between CMTS transmission of successive SYNC messages at this interface.")


class _DocsIfCmtsUcdInterval_Type(Integer32):
    """Custom type docsIfCmtsUcdInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2000),
    )


_DocsIfCmtsUcdInterval_Type.__name__ = "Integer32"
_DocsIfCmtsUcdInterval_Object = MibTableColumn
docsIfCmtsUcdInterval = _DocsIfCmtsUcdInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1, 1, 3),
    _DocsIfCmtsUcdInterval_Type()
)
docsIfCmtsUcdInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmtsUcdInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUcdInterval.setUnits("Milliseconds")
if mibBuilder.loadTexts:
    docsIfCmtsUcdInterval.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.3")
if mibBuilder.loadTexts:
    docsIfCmtsUcdInterval.setDescription("The interval between CMTS transmission of successive Upstream Channel Descriptor messages for each upstream channel at this interface.")


class _DocsIfCmtsMaxServiceIds_Type(Integer32):
    """Custom type docsIfCmtsMaxServiceIds based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_DocsIfCmtsMaxServiceIds_Type.__name__ = "Integer32"
_DocsIfCmtsMaxServiceIds_Object = MibTableColumn
docsIfCmtsMaxServiceIds = _DocsIfCmtsMaxServiceIds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1, 1, 4),
    _DocsIfCmtsMaxServiceIds_Type()
)
docsIfCmtsMaxServiceIds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsMaxServiceIds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsMaxServiceIds.setUnits("SIDs")
if mibBuilder.loadTexts:
    docsIfCmtsMaxServiceIds.setDescription("The maximum number of service IDs that may be simultaneously active.")
_DocsIfCmtsInsertionInterval_Type = TimeTicks
_DocsIfCmtsInsertionInterval_Object = MibTableColumn
docsIfCmtsInsertionInterval = _DocsIfCmtsInsertionInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1, 1, 5),
    _DocsIfCmtsInsertionInterval_Type()
)
docsIfCmtsInsertionInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmtsInsertionInterval.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsIfCmtsInsertionInterval.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex B.")
if mibBuilder.loadTexts:
    docsIfCmtsInsertionInterval.setDescription("The amount of time to elapse between each broadcast initial maintenance grant. Broadcast initial maintenance grants are used to allow new cable modems to join the network. Zero indicates that a vendor-specific algorithm is used instead of a fixed time. The maximum amount of time permitted by the specification is 2 seconds. This object has been obsoleted and replaced by docsIfCmtsInsertInterval to fix a SYNTAX typing problem.")


class _DocsIfCmtsInvitedRangingAttempts_Type(Integer32):
    """Custom type docsIfCmtsInvitedRangingAttempts based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsIfCmtsInvitedRangingAttempts_Type.__name__ = "Integer32"
_DocsIfCmtsInvitedRangingAttempts_Object = MibTableColumn
docsIfCmtsInvitedRangingAttempts = _DocsIfCmtsInvitedRangingAttempts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1, 1, 6),
    _DocsIfCmtsInvitedRangingAttempts_Type()
)
docsIfCmtsInvitedRangingAttempts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmtsInvitedRangingAttempts.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsInvitedRangingAttempts.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmtsInvitedRangingAttempts.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 9.3.3 and Annex B.")
if mibBuilder.loadTexts:
    docsIfCmtsInvitedRangingAttempts.setDescription("The maximum number of attempts to make on invitations for ranging requests. A value of zero means the system SHOULD attempt to range forever.")
_DocsIfCmtsInsertInterval_Type = TimeInterval
_DocsIfCmtsInsertInterval_Object = MibTableColumn
docsIfCmtsInsertInterval = _DocsIfCmtsInsertInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1, 1, 7),
    _DocsIfCmtsInsertInterval_Type()
)
docsIfCmtsInsertInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmtsInsertInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsInsertInterval.setUnits("HundredOfSeconds")
if mibBuilder.loadTexts:
    docsIfCmtsInsertInterval.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex B.")
if mibBuilder.loadTexts:
    docsIfCmtsInsertInterval.setDescription("The amount of time to elapse between each broadcast initial maintenance grant. Broadcast initial maintenance grants are used to allow new cable modems to join the network. Zero indicates that a vendor-specific algorithm is used instead of a fixed time. The maximum amount of time permitted by the specification is 2 seconds.")
_DocsIfCmtsMacStorageType_Type = StorageType
_DocsIfCmtsMacStorageType_Object = MibTableColumn
docsIfCmtsMacStorageType = _DocsIfCmtsMacStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 1, 1, 8),
    _DocsIfCmtsMacStorageType_Type()
)
docsIfCmtsMacStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsMacStorageType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsMacStorageType.setDescription("The storage type for this conceptual row. Entries with this object set to permanent(4) do not require write operations for read-write objects.")
_DocsIfCmtsStatusTable_Object = MibTable
docsIfCmtsStatusTable = _DocsIfCmtsStatusTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 2)
)
if mibBuilder.loadTexts:
    docsIfCmtsStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsStatusTable.setDescription("For the MAC layer, this group maintains a number of status objects and counters.")
_DocsIfCmtsStatusEntry_Object = MibTableRow
docsIfCmtsStatusEntry = _DocsIfCmtsStatusEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 2, 1)
)
docsIfCmtsStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfCmtsStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsStatusEntry.setDescription("Status entry for a single MAC layer. An entry in this table exists for each ifEntry with an ifType of docsCableMaclayer(127).")
_DocsIfCmtsStatusInvalidRangeReqs_Type = Counter32
_DocsIfCmtsStatusInvalidRangeReqs_Object = MibTableColumn
docsIfCmtsStatusInvalidRangeReqs = _DocsIfCmtsStatusInvalidRangeReqs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 2, 1, 1),
    _DocsIfCmtsStatusInvalidRangeReqs_Type()
)
docsIfCmtsStatusInvalidRangeReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidRangeReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidRangeReqs.setUnits("messages")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidRangeReqs.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.5.")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidRangeReqs.setDescription("This object counts invalid RNG-REQ messages received on this interface. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsStatusRangingAborteds_Type = Counter32
_DocsIfCmtsStatusRangingAborteds_Object = MibTableColumn
docsIfCmtsStatusRangingAborteds = _DocsIfCmtsStatusRangingAborteds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 2, 1, 2),
    _DocsIfCmtsStatusRangingAborteds_Type()
)
docsIfCmtsStatusRangingAborteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsStatusRangingAborteds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsStatusRangingAborteds.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmtsStatusRangingAborteds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.6.")
if mibBuilder.loadTexts:
    docsIfCmtsStatusRangingAborteds.setDescription("This object counts ranging attempts that were explicitly aborted by the CMTS. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsStatusInvalidRegReqs_Type = Counter32
_DocsIfCmtsStatusInvalidRegReqs_Object = MibTableColumn
docsIfCmtsStatusInvalidRegReqs = _DocsIfCmtsStatusInvalidRegReqs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 2, 1, 3),
    _DocsIfCmtsStatusInvalidRegReqs_Type()
)
docsIfCmtsStatusInvalidRegReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidRegReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidRegReqs.setUnits("messages")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidRegReqs.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.7.")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidRegReqs.setDescription("This object counts invalid REG-REQ messages received on this interface; that is, syntax, out of range parameters, or erroneous requests. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsStatusFailedRegReqs_Type = Counter32
_DocsIfCmtsStatusFailedRegReqs_Object = MibTableColumn
docsIfCmtsStatusFailedRegReqs = _DocsIfCmtsStatusFailedRegReqs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 2, 1, 4),
    _DocsIfCmtsStatusFailedRegReqs_Type()
)
docsIfCmtsStatusFailedRegReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsStatusFailedRegReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsStatusFailedRegReqs.setUnits("attempts")
if mibBuilder.loadTexts:
    docsIfCmtsStatusFailedRegReqs.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.3.7.")
if mibBuilder.loadTexts:
    docsIfCmtsStatusFailedRegReqs.setDescription("This object counts failed registration attempts. Included are docsIfCmtsStatusInvalidRegReqs, authentication, and class of service failures. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsStatusInvalidDataReqs_Type = Counter32
_DocsIfCmtsStatusInvalidDataReqs_Object = MibTableColumn
docsIfCmtsStatusInvalidDataReqs = _DocsIfCmtsStatusInvalidDataReqs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 2, 1, 5),
    _DocsIfCmtsStatusInvalidDataReqs_Type()
)
docsIfCmtsStatusInvalidDataReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidDataReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidDataReqs.setUnits("messages")
if mibBuilder.loadTexts:
    docsIfCmtsStatusInvalidDataReqs.setDescription("This object counts invalid data request messages received on this interface. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsStatusT5Timeouts_Type = Counter32
_DocsIfCmtsStatusT5Timeouts_Object = MibTableColumn
docsIfCmtsStatusT5Timeouts = _DocsIfCmtsStatusT5Timeouts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 2, 1, 6),
    _DocsIfCmtsStatusT5Timeouts_Type()
)
docsIfCmtsStatusT5Timeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsStatusT5Timeouts.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsStatusT5Timeouts.setUnits("timeouts")
if mibBuilder.loadTexts:
    docsIfCmtsStatusT5Timeouts.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Figure 9-2.")
if mibBuilder.loadTexts:
    docsIfCmtsStatusT5Timeouts.setDescription("This object counts the number of times counter T5 expired on this interface. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsCmStatusTable_Object = MibTable
docsIfCmtsCmStatusTable = _DocsIfCmtsCmStatusTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3)
)
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusTable.setDescription("A set of objects in the CMTS, maintained for each cable modem connected to this CMTS.")
_DocsIfCmtsCmStatusEntry_Object = MibTableRow
docsIfCmtsCmStatusEntry = _DocsIfCmtsCmStatusEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1)
)
docsIfCmtsCmStatusEntry.setIndexNames(
    (0, "DOCS-IF-MIB", "docsIfCmtsCmStatusIndex"),
)
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusEntry.setDescription("Status information for a single cable modem. An entry in this table exists for each cable modem that is connected to the CMTS implementing this table.")


class _DocsIfCmtsCmStatusIndex_Type(Integer32):
    """Custom type docsIfCmtsCmStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_DocsIfCmtsCmStatusIndex_Type.__name__ = "Integer32"
_DocsIfCmtsCmStatusIndex_Object = MibTableColumn
docsIfCmtsCmStatusIndex = _DocsIfCmtsCmStatusIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 1),
    _DocsIfCmtsCmStatusIndex_Type()
)
docsIfCmtsCmStatusIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusIndex.setDescription("Index value to uniquely identify an entry in this table. For an individual cable modem, this index value SHOULD NOT change during CMTS uptime.")
_DocsIfCmtsCmStatusMacAddress_Type = MacAddress
_DocsIfCmtsCmStatusMacAddress_Object = MibTableColumn
docsIfCmtsCmStatusMacAddress = _DocsIfCmtsCmStatusMacAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 2),
    _DocsIfCmtsCmStatusMacAddress_Type()
)
docsIfCmtsCmStatusMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusMacAddress.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 8.2.2.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusMacAddress.setDescription("MAC address of the cable modem. If the cable modem has multiple MAC addresses, this is the MAC address associated with the Cable interface.")
_DocsIfCmtsCmStatusIpAddress_Type = IpAddress
_DocsIfCmtsCmStatusIpAddress_Object = MibTableColumn
docsIfCmtsCmStatusIpAddress = _DocsIfCmtsCmStatusIpAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 3),
    _DocsIfCmtsCmStatusIpAddress_Type()
)
docsIfCmtsCmStatusIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusIpAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusIpAddress.setDescription("IP address of this cable modem. If the cable modem has no IP address assigned, or the IP address is unknown, this object returns a value of 0.0.0.0. If the cable modem has multiple IP addresses, this object returns the IP address associated with the Cable interface. This object has been deprecated and replaced by docsIfCmtsCmStatusInetAddressType and docsIfCmtsCmStatusInetAddress, to enable IPv6 addressing in the future.")
_DocsIfCmtsCmStatusDownChannelIfIndex_Type = InterfaceIndexOrZero
_DocsIfCmtsCmStatusDownChannelIfIndex_Object = MibTableColumn
docsIfCmtsCmStatusDownChannelIfIndex = _DocsIfCmtsCmStatusDownChannelIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 4),
    _DocsIfCmtsCmStatusDownChannelIfIndex_Type()
)
docsIfCmtsCmStatusDownChannelIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusDownChannelIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusDownChannelIfIndex.setDescription("IfIndex of the downstream channel that this CM is connected to. If the downstream channel is unknown, this object returns a value of zero.")
_DocsIfCmtsCmStatusUpChannelIfIndex_Type = InterfaceIndexOrZero
_DocsIfCmtsCmStatusUpChannelIfIndex_Object = MibTableColumn
docsIfCmtsCmStatusUpChannelIfIndex = _DocsIfCmtsCmStatusUpChannelIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 5),
    _DocsIfCmtsCmStatusUpChannelIfIndex_Type()
)
docsIfCmtsCmStatusUpChannelIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUpChannelIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUpChannelIfIndex.setDescription("For DOCSIS 2.0, indicates the ifIndex of the logical upstream channel (ifType 205) this CM is connected to. For DOCSIS 1.x, indicates the ifIndex of the upstream channel (ifType 129) this CM is connected to. If the upstream channel is unknown, this object returns a value of zero.")
_DocsIfCmtsCmStatusRxPower_Type = TenthdBmV
_DocsIfCmtsCmStatusRxPower_Object = MibTableColumn
docsIfCmtsCmStatusRxPower = _DocsIfCmtsCmStatusRxPower_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 6),
    _DocsIfCmtsCmStatusRxPower_Type()
)
docsIfCmtsCmStatusRxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusRxPower.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusRxPower.setUnits("ThenthdBmV")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusRxPower.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.18.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusRxPower.setDescription("The receive power as perceived for upstream data from this cable modem. If the receive power is unknown, this object returns a value of zero.")


class _DocsIfCmtsCmStatusTimingOffset_Type(Unsigned32):
    """Custom type docsIfCmtsCmStatusTimingOffset based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DocsIfCmtsCmStatusTimingOffset_Type.__name__ = "Unsigned32"
_DocsIfCmtsCmStatusTimingOffset_Object = MibTableColumn
docsIfCmtsCmStatusTimingOffset = _DocsIfCmtsCmStatusTimingOffset_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 7),
    _DocsIfCmtsCmStatusTimingOffset_Type()
)
docsIfCmtsCmStatusTimingOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusTimingOffset.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusTimingOffset.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.17.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusTimingOffset.setDescription("A measure of the current round trip time for this CM. Used for timing of CM upstream transmissions to ensure synchronized arrivals at the CMTS. Units are in terms of (6.25 microseconds/64). Returns zero if the value is unknown. For channels requiring finer resolution, please refer to object docsIfCmtsCmStatusHighResolutionTimingOffset.")
_DocsIfCmtsCmStatusEqualizationData_Type = DocsEqualizerData
_DocsIfCmtsCmStatusEqualizationData_Object = MibTableColumn
docsIfCmtsCmStatusEqualizationData = _DocsIfCmtsCmStatusEqualizationData_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 8),
    _DocsIfCmtsCmStatusEqualizationData_Type()
)
docsIfCmtsCmStatusEqualizationData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusEqualizationData.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusEqualizationData.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Figure 8-23.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusEqualizationData.setDescription("Equalization data for this CM, as measured by the CMTS. Returns the zero-length OCTET STRING if the value is unknown or if there is no equalization data available or defined.")


class _DocsIfCmtsCmStatusValue_Type(Integer32):
    """Custom type docsIfCmtsCmStatusValue based on Integer32"""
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
        *(("other", 1),
          ("ranging", 2),
          ("rangingAborted", 3),
          ("rangingComplete", 4),
          ("ipComplete", 5),
          ("registrationComplete", 6),
          ("accessDenied", 7),
          ("operational", 8),
          ("registeredBPIInitializing", 9))
    )


_DocsIfCmtsCmStatusValue_Type.__name__ = "Integer32"
_DocsIfCmtsCmStatusValue_Object = MibTableColumn
docsIfCmtsCmStatusValue = _DocsIfCmtsCmStatusValue_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 9),
    _DocsIfCmtsCmStatusValue_Type()
)
docsIfCmtsCmStatusValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusValue.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusValue.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 11.2.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusValue.setDescription("Current cable modem connectivity state, as specified in the RF Interface Specification. Returned status information is the CM status, as assumed by the CMTS, and indicates the following events: other(1) Any state other than below. ranging(2) The CMTS has received an Initial Ranging Request message from the CM, and the ranging process is not yet complete. rangingAborted(3) The CMTS has sent a Ranging Abort message to the CM. rangingComplete(4) The CMTS has sent a Ranging Complete message to the CM. ipComplete(5) The CMTS has received a DHCP reply message and forwarded it to the CM. registrationComplete(6) The CMTS has sent a Registration Response message to the CM. accessDenied(7) The CMTS has sent a Registration Aborted message to the CM. operational(8) Value 8 is considered reserved and should not be defined in future revisions of this MIB module to avoid conflict with documented implementations that support value 8 to indicate operational state after completing the BPI initialization process. registeredBPIInitializing(9) Baseline Privacy (BPI) is enabled and the CMTS is in the process of completing BPI initialization. This state MAY last for a significant length of time if failures occur during the initialization process. After completion of BPI initialization, the CMTS will report registrationComplete(6). The CMTS only needs to report states it is able to detect.")
_DocsIfCmtsCmStatusUnerroreds_Type = Counter32
_DocsIfCmtsCmStatusUnerroreds_Object = MibTableColumn
docsIfCmtsCmStatusUnerroreds = _DocsIfCmtsCmStatusUnerroreds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 10),
    _DocsIfCmtsCmStatusUnerroreds_Type()
)
docsIfCmtsCmStatusUnerroreds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUnerroreds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUnerroreds.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUnerroreds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.4.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUnerroreds.setDescription("Codewords received without error from this cable modem. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsCmStatusCorrecteds_Type = Counter32
_DocsIfCmtsCmStatusCorrecteds_Object = MibTableColumn
docsIfCmtsCmStatusCorrecteds = _DocsIfCmtsCmStatusCorrecteds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 11),
    _DocsIfCmtsCmStatusCorrecteds_Type()
)
docsIfCmtsCmStatusCorrecteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusCorrecteds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusCorrecteds.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusCorrecteds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.4.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusCorrecteds.setDescription("Codewords received with correctable errors from this cable modem. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsCmStatusUncorrectables_Type = Counter32
_DocsIfCmtsCmStatusUncorrectables_Object = MibTableColumn
docsIfCmtsCmStatusUncorrectables = _DocsIfCmtsCmStatusUncorrectables_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 12),
    _DocsIfCmtsCmStatusUncorrectables_Type()
)
docsIfCmtsCmStatusUncorrectables.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUncorrectables.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUncorrectables.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUncorrectables.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.4.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusUncorrectables.setDescription("Codewords received with uncorrectable errors from this cable modem. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsCmStatusSignalNoise_Type = TenthdB
_DocsIfCmtsCmStatusSignalNoise_Object = MibTableColumn
docsIfCmtsCmStatusSignalNoise = _DocsIfCmtsCmStatusSignalNoise_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 13),
    _DocsIfCmtsCmStatusSignalNoise_Type()
)
docsIfCmtsCmStatusSignalNoise.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusSignalNoise.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusSignalNoise.setUnits("TenthdB")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusSignalNoise.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 4-1 and 4-2.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusSignalNoise.setDescription("Signal/Noise ratio as perceived for upstream data from this cable modem. If the Signal/Noise is unknown, this object returns a value of zero.")


class _DocsIfCmtsCmStatusMicroreflections_Type(Integer32):
    """Custom type docsIfCmtsCmStatusMicroreflections based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIfCmtsCmStatusMicroreflections_Type.__name__ = "Integer32"
_DocsIfCmtsCmStatusMicroreflections_Object = MibTableColumn
docsIfCmtsCmStatusMicroreflections = _DocsIfCmtsCmStatusMicroreflections_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 14),
    _DocsIfCmtsCmStatusMicroreflections_Type()
)
docsIfCmtsCmStatusMicroreflections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusMicroreflections.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusMicroreflections.setUnits("-dBc")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusMicroreflections.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 4-1 and 4-2")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusMicroreflections.setDescription("Total microreflections, including in-channel response as perceived on this interface, measured in dBc below the signal level. This object is not assumed to return an absolutely accurate value, but it gives a rough indication of microreflections received on this interface. It is up to the implementer to provide information as accurately as possible. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsCmStatusExtUnerroreds_Type = Counter64
_DocsIfCmtsCmStatusExtUnerroreds_Object = MibTableColumn
docsIfCmtsCmStatusExtUnerroreds = _DocsIfCmtsCmStatusExtUnerroreds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 15),
    _DocsIfCmtsCmStatusExtUnerroreds_Type()
)
docsIfCmtsCmStatusExtUnerroreds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtUnerroreds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtUnerroreds.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtUnerroreds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.5.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtUnerroreds.setDescription("Codewords received without error from this cable modem. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsCmStatusExtCorrecteds_Type = Counter64
_DocsIfCmtsCmStatusExtCorrecteds_Object = MibTableColumn
docsIfCmtsCmStatusExtCorrecteds = _DocsIfCmtsCmStatusExtCorrecteds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 16),
    _DocsIfCmtsCmStatusExtCorrecteds_Type()
)
docsIfCmtsCmStatusExtCorrecteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtCorrecteds.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtCorrecteds.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtCorrecteds.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.5.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtCorrecteds.setDescription("Codewords received with correctable errors from this cable modem. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsCmStatusExtUncorrectables_Type = Counter64
_DocsIfCmtsCmStatusExtUncorrectables_Object = MibTableColumn
docsIfCmtsCmStatusExtUncorrectables = _DocsIfCmtsCmStatusExtUncorrectables_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 17),
    _DocsIfCmtsCmStatusExtUncorrectables_Type()
)
docsIfCmtsCmStatusExtUncorrectables.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtUncorrectables.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtUncorrectables.setUnits("codewords")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtUncorrectables.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.5.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusExtUncorrectables.setDescription("Codewords received with uncorrectable errors from this cable modem. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsCmStatusDocsisRegMode_Type = DocsisQosVersion
_DocsIfCmtsCmStatusDocsisRegMode_Object = MibTableColumn
docsIfCmtsCmStatusDocsisRegMode = _DocsIfCmtsCmStatusDocsisRegMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 18),
    _DocsIfCmtsCmStatusDocsisRegMode_Type()
)
docsIfCmtsCmStatusDocsisRegMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusDocsisRegMode.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusDocsisRegMode.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Annex G.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusDocsisRegMode.setDescription("Indication of whether the CM has registered using 1.0 Class of Service or 1.1 Quality of Service.")
_DocsIfCmtsCmStatusModulationType_Type = DocsisUpstreamType
_DocsIfCmtsCmStatusModulationType_Object = MibTableColumn
docsIfCmtsCmStatusModulationType = _DocsIfCmtsCmStatusModulationType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 19),
    _DocsIfCmtsCmStatusModulationType_Type()
)
docsIfCmtsCmStatusModulationType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusModulationType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusModulationType.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusModulationType.setDescription("Indicates modulation type currently used by the CM. Since this object specifically identifies PHY mode, the shared type is not permitted. If the upstream channel is unknown, this object returns a value of zero.")
_DocsIfCmtsCmStatusInetAddressType_Type = InetAddressType
_DocsIfCmtsCmStatusInetAddressType_Object = MibTableColumn
docsIfCmtsCmStatusInetAddressType = _DocsIfCmtsCmStatusInetAddressType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 20),
    _DocsIfCmtsCmStatusInetAddressType_Type()
)
docsIfCmtsCmStatusInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusInetAddressType.setDescription("The type of internet address of docsIfCmtsCmStatusInetAddress. If the cable modem internet address is unassigned or unknown, then the value of this object is unknown(0).")
_DocsIfCmtsCmStatusInetAddress_Type = InetAddress
_DocsIfCmtsCmStatusInetAddress_Object = MibTableColumn
docsIfCmtsCmStatusInetAddress = _DocsIfCmtsCmStatusInetAddress_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 21),
    _DocsIfCmtsCmStatusInetAddress_Type()
)
docsIfCmtsCmStatusInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusInetAddress.setDescription("Internet address of this cable modem. If the Cable Modem has no Internet address assigned, or the Internet address is unknown, the value of this object is the zero-length OCTET STRING. If the cable modem has multiple Internet addresses, this object returns the Internet address associated with the Cable (i.e., RF MAC) interface.")
_DocsIfCmtsCmStatusValueLastUpdate_Type = TimeStamp
_DocsIfCmtsCmStatusValueLastUpdate_Object = MibTableColumn
docsIfCmtsCmStatusValueLastUpdate = _DocsIfCmtsCmStatusValueLastUpdate_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 22),
    _DocsIfCmtsCmStatusValueLastUpdate_Type()
)
docsIfCmtsCmStatusValueLastUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusValueLastUpdate.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusValueLastUpdate.setDescription("The value of sysUpTime when docsIfCmtsCmStatusValue was last updated.")


class _DocsIfCmtsCmStatusHighResolutionTimingOffset_Type(Unsigned32):
    """Custom type docsIfCmtsCmStatusHighResolutionTimingOffset based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DocsIfCmtsCmStatusHighResolutionTimingOffset_Type.__name__ = "Unsigned32"
_DocsIfCmtsCmStatusHighResolutionTimingOffset_Object = MibTableColumn
docsIfCmtsCmStatusHighResolutionTimingOffset = _DocsIfCmtsCmStatusHighResolutionTimingOffset_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 3, 1, 23),
    _DocsIfCmtsCmStatusHighResolutionTimingOffset_Type()
)
docsIfCmtsCmStatusHighResolutionTimingOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusHighResolutionTimingOffset.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusHighResolutionTimingOffset.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Section 6.2.17.")
if mibBuilder.loadTexts:
    docsIfCmtsCmStatusHighResolutionTimingOffset.setDescription("A measure of the current round trip time for this CM. Used for timing of CM upstream transmissions to ensure synchronized arrivals at the CMTS. Units are in terms of (6.25 microseconds/(64*256)). Returns zero if the value is unknown. This is the high resolution version of object docsIfCmtsCmStatusTimingOffset, for channels requiring finer resolution.")
_DocsIfCmtsServiceTable_Object = MibTable
docsIfCmtsServiceTable = _DocsIfCmtsServiceTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4)
)
if mibBuilder.loadTexts:
    docsIfCmtsServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsServiceTable.setDescription("Describes the attributes of upstream service queues in a Cable Modem Termination System.")
_DocsIfCmtsServiceEntry_Object = MibTableRow
docsIfCmtsServiceEntry = _DocsIfCmtsServiceEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4, 1)
)
docsIfCmtsServiceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IF-MIB", "docsIfCmtsServiceId"),
)
if mibBuilder.loadTexts:
    docsIfCmtsServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsServiceEntry.setDescription("Describes the attributes of a single upstream bandwidth service queue. Entries in this table exist for each ifEntry with an ifType of docsCableMaclayer(127), and for each service queue (Service ID) within this MAC layer. Entries in this table are created with the creation of individual Service IDs by the MAC layer and removed when a Service ID is removed.")


class _DocsIfCmtsServiceId_Type(Integer32):
    """Custom type docsIfCmtsServiceId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_DocsIfCmtsServiceId_Type.__name__ = "Integer32"
_DocsIfCmtsServiceId_Object = MibTableColumn
docsIfCmtsServiceId = _DocsIfCmtsServiceId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4, 1, 1),
    _DocsIfCmtsServiceId_Type()
)
docsIfCmtsServiceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfCmtsServiceId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsServiceId.setDescription("Identifies a service queue for upstream bandwidth. The attributes of this service queue are shared between the Cable Modem and the Cable Modem Termination System. The CMTS allocates upstream bandwidth to this service queue based on requests from the CM and on the class of service associated with this queue.")


class _DocsIfCmtsServiceCmStatusIndex_Type(Integer32):
    """Custom type docsIfCmtsServiceCmStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsIfCmtsServiceCmStatusIndex_Type.__name__ = "Integer32"
_DocsIfCmtsServiceCmStatusIndex_Object = MibTableColumn
docsIfCmtsServiceCmStatusIndex = _DocsIfCmtsServiceCmStatusIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4, 1, 2),
    _DocsIfCmtsServiceCmStatusIndex_Type()
)
docsIfCmtsServiceCmStatusIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsServiceCmStatusIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsIfCmtsServiceCmStatusIndex.setDescription("Pointer to an entry in docsIfCmtsCmStatusTable identifying the cable modem using this Service Queue. If multiple cable modems are using this Service Queue, the value of this object is zero. This object has been deprecated and replaced by docsIfCmtsServiceNewCmStatusIndex, to fix a mismatch of the value range with respect to docsIfCmtsCmStatusIndex (1..2147483647).")


class _DocsIfCmtsServiceAdminStatus_Type(Integer32):
    """Custom type docsIfCmtsServiceAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2),
          ("destroyed", 3))
    )


_DocsIfCmtsServiceAdminStatus_Type.__name__ = "Integer32"
_DocsIfCmtsServiceAdminStatus_Object = MibTableColumn
docsIfCmtsServiceAdminStatus = _DocsIfCmtsServiceAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4, 1, 3),
    _DocsIfCmtsServiceAdminStatus_Type()
)
docsIfCmtsServiceAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmtsServiceAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsServiceAdminStatus.setDescription("Allows a service class for a particular modem to be suppressed, (re-)enabled, or deleted altogether.")


class _DocsIfCmtsServiceQosProfile_Type(Integer32):
    """Custom type docsIfCmtsServiceQosProfile based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_DocsIfCmtsServiceQosProfile_Type.__name__ = "Integer32"
_DocsIfCmtsServiceQosProfile_Object = MibTableColumn
docsIfCmtsServiceQosProfile = _DocsIfCmtsServiceQosProfile_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4, 1, 4),
    _DocsIfCmtsServiceQosProfile_Type()
)
docsIfCmtsServiceQosProfile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsServiceQosProfile.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsServiceQosProfile.setDescription("The index in docsIfQosProfileTable describing the quality of service attributes associated with this particular service. If no associated docsIfQosProfileTable entry exists, this object returns a value of zero.")
_DocsIfCmtsServiceCreateTime_Type = TimeStamp
_DocsIfCmtsServiceCreateTime_Object = MibTableColumn
docsIfCmtsServiceCreateTime = _DocsIfCmtsServiceCreateTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4, 1, 5),
    _DocsIfCmtsServiceCreateTime_Type()
)
docsIfCmtsServiceCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsServiceCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsServiceCreateTime.setDescription("The value of sysUpTime when this entry was created.")
_DocsIfCmtsServiceInOctets_Type = Counter32
_DocsIfCmtsServiceInOctets_Object = MibTableColumn
docsIfCmtsServiceInOctets = _DocsIfCmtsServiceInOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4, 1, 6),
    _DocsIfCmtsServiceInOctets_Type()
)
docsIfCmtsServiceInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsServiceInOctets.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsServiceInOctets.setUnits("Bytes")
if mibBuilder.loadTexts:
    docsIfCmtsServiceInOctets.setDescription("The cumulative number of Packet Data octets received on this Service ID. The count does not include the size of the Cable MAC header. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsServiceInPackets_Type = Counter32
_DocsIfCmtsServiceInPackets_Object = MibTableColumn
docsIfCmtsServiceInPackets = _DocsIfCmtsServiceInPackets_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4, 1, 7),
    _DocsIfCmtsServiceInPackets_Type()
)
docsIfCmtsServiceInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsServiceInPackets.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsServiceInPackets.setUnits("packets")
if mibBuilder.loadTexts:
    docsIfCmtsServiceInPackets.setDescription("The cumulative number of Packet Data packets received on this Service ID. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")


class _DocsIfCmtsServiceNewCmStatusIndex_Type(Integer32):
    """Custom type docsIfCmtsServiceNewCmStatusIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_DocsIfCmtsServiceNewCmStatusIndex_Type.__name__ = "Integer32"
_DocsIfCmtsServiceNewCmStatusIndex_Object = MibTableColumn
docsIfCmtsServiceNewCmStatusIndex = _DocsIfCmtsServiceNewCmStatusIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 4, 1, 8),
    _DocsIfCmtsServiceNewCmStatusIndex_Type()
)
docsIfCmtsServiceNewCmStatusIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsServiceNewCmStatusIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsServiceNewCmStatusIndex.setDescription("Pointer (via docsIfCmtsCmStatusIndex) to an entry in docsIfCmtsCmStatusTable identifying the cable modem using this Service Queue. If multiple cable modems are using this Service Queue, the value of this object is zero.")
_DocsIfCmtsModulationTable_Object = MibTable
docsIfCmtsModulationTable = _DocsIfCmtsModulationTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5)
)
if mibBuilder.loadTexts:
    docsIfCmtsModulationTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModulationTable.setDescription("Describes a modulation profile associated with one or more upstream channels.")
_DocsIfCmtsModulationEntry_Object = MibTableRow
docsIfCmtsModulationEntry = _DocsIfCmtsModulationEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1)
)
docsIfCmtsModulationEntry.setIndexNames(
    (0, "DOCS-IF-MIB", "docsIfCmtsModIndex"),
    (0, "DOCS-IF-MIB", "docsIfCmtsModIntervalUsageCode"),
)
if mibBuilder.loadTexts:
    docsIfCmtsModulationEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModulationEntry.setDescription("Describes a modulation profile for an Interval Usage Code for one or more upstream channels. Entries in this table are created by the operator. Initial default entries MAY be created at system initialization time, which could report a value of 'permanent' or 'readOnly' for docsIfCmtsModStorageType. A CMTS MAY reject the creation of additional Interval Usage Codes for a modulation profile being defined at Initialization time. No individual objects have to be specified in order to create an entry in this table. Note that some objects do not have DEFVAL clauses but do have calculated defaults and need not be specified during row creation.")


class _DocsIfCmtsModIndex_Type(Integer32):
    """Custom type docsIfCmtsModIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_DocsIfCmtsModIndex_Type.__name__ = "Integer32"
_DocsIfCmtsModIndex_Object = MibTableColumn
docsIfCmtsModIndex = _DocsIfCmtsModIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 1),
    _DocsIfCmtsModIndex_Type()
)
docsIfCmtsModIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfCmtsModIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModIndex.setDescription("An index into the Channel Modulation table representing a group of Interval Usage Codes, all associated with the same channel.")


class _DocsIfCmtsModIntervalUsageCode_Type(Integer32):
    """Custom type docsIfCmtsModIntervalUsageCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              9,
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("request", 1),
          ("requestData", 2),
          ("initialRanging", 3),
          ("periodicRanging", 4),
          ("shortData", 5),
          ("longData", 6),
          ("advPhyShortData", 9),
          ("advPhyLongData", 10),
          ("ugs", 11))
    )


_DocsIfCmtsModIntervalUsageCode_Type.__name__ = "Integer32"
_DocsIfCmtsModIntervalUsageCode_Object = MibTableColumn
docsIfCmtsModIntervalUsageCode = _DocsIfCmtsModIntervalUsageCode_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 2),
    _DocsIfCmtsModIntervalUsageCode_Type()
)
docsIfCmtsModIntervalUsageCode.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfCmtsModIntervalUsageCode.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModIntervalUsageCode.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 8-20.")
if mibBuilder.loadTexts:
    docsIfCmtsModIntervalUsageCode.setDescription("An index into the Channel Modulation table that, when grouped with other Interval Usage Codes, fully instantiates all modulation sets for a given upstream channel.")
_DocsIfCmtsModControl_Type = RowStatus
_DocsIfCmtsModControl_Object = MibTableColumn
docsIfCmtsModControl = _DocsIfCmtsModControl_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 3),
    _DocsIfCmtsModControl_Type()
)
docsIfCmtsModControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModControl.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModControl.setDescription("Controls and reflects the status of rows in this table. There is no restriction on the changing of values in this table while their associated rows are active, with the exception of: 1. If a modulation profile is being referenced by one or more upstream channels, an attempt to set the value of docsIfCmtsModChannelType returns an 'inconsistentValue' error. 2. If a modulation profile is being referenced by one or more upstream channels, an attempt to set docsIfCmtsModControl to destroy(6) or notInService(2) returns an 'inconsistentValue' error.")


class _DocsIfCmtsModType_Type(Integer32):
    """Custom type docsIfCmtsModType based on Integer32"""
    defaultValue = 2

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
          ("qpsk", 2),
          ("qam16", 3),
          ("qam8", 4),
          ("qam32", 5),
          ("qam64", 6),
          ("qam128", 7))
    )


_DocsIfCmtsModType_Type.__name__ = "Integer32"
_DocsIfCmtsModType_Object = MibTableColumn
docsIfCmtsModType = _DocsIfCmtsModType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 4),
    _DocsIfCmtsModType_Type()
)
docsIfCmtsModType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModType.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModType.setDescription("The modulation type used on this channel. Returns other(1) if the modulation type is not qpsk, qam16, qam8, qam32, qam64, or qam128. Type qam128 is used for SCDMA channels only. See the reference for the modulation profiles implied by different modulation types.")


class _DocsIfCmtsModPreambleLen_Type(Integer32):
    """Custom type docsIfCmtsModPreambleLen based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1536),
    )


_DocsIfCmtsModPreambleLen_Type.__name__ = "Integer32"
_DocsIfCmtsModPreambleLen_Object = MibTableColumn
docsIfCmtsModPreambleLen = _DocsIfCmtsModPreambleLen_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 5),
    _DocsIfCmtsModPreambleLen_Type()
)
docsIfCmtsModPreambleLen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModPreambleLen.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModPreambleLen.setUnits("bits")
if mibBuilder.loadTexts:
    docsIfCmtsModPreambleLen.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModPreambleLen.setDescription("The preamble length for this modulation profile in bits. Default value is the minimum needed by the implementation at the CMTS for the given modulation profile.")


class _DocsIfCmtsModDifferentialEncoding_Type(TruthValue):
    """Custom type docsIfCmtsModDifferentialEncoding based on TruthValue"""
    defaultValue = 2


_DocsIfCmtsModDifferentialEncoding_Type.__name__ = "TruthValue"
_DocsIfCmtsModDifferentialEncoding_Object = MibTableColumn
docsIfCmtsModDifferentialEncoding = _DocsIfCmtsModDifferentialEncoding_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 6),
    _DocsIfCmtsModDifferentialEncoding_Type()
)
docsIfCmtsModDifferentialEncoding.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModDifferentialEncoding.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModDifferentialEncoding.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModDifferentialEncoding.setDescription("Specifies whether or not differential encoding is used on this channel.")


class _DocsIfCmtsModFECErrorCorrection_Type(Integer32):
    """Custom type docsIfCmtsModFECErrorCorrection based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_DocsIfCmtsModFECErrorCorrection_Type.__name__ = "Integer32"
_DocsIfCmtsModFECErrorCorrection_Object = MibTableColumn
docsIfCmtsModFECErrorCorrection = _DocsIfCmtsModFECErrorCorrection_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 7),
    _DocsIfCmtsModFECErrorCorrection_Type()
)
docsIfCmtsModFECErrorCorrection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModFECErrorCorrection.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModFECErrorCorrection.setUnits("Bytes")
if mibBuilder.loadTexts:
    docsIfCmtsModFECErrorCorrection.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModFECErrorCorrection.setDescription("The number of correctable errored bytes (t) used in forward error correction code. The value of 0 indicates that no correction is employed. The number of check bytes appended will be twice this value.")


class _DocsIfCmtsModFECCodewordLength_Type(Integer32):
    """Custom type docsIfCmtsModFECCodewordLength based on Integer32"""
    defaultValue = 32

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_DocsIfCmtsModFECCodewordLength_Type.__name__ = "Integer32"
_DocsIfCmtsModFECCodewordLength_Object = MibTableColumn
docsIfCmtsModFECCodewordLength = _DocsIfCmtsModFECCodewordLength_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 8),
    _DocsIfCmtsModFECCodewordLength_Type()
)
docsIfCmtsModFECCodewordLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModFECCodewordLength.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModFECCodewordLength.setUnits("Bytes")
if mibBuilder.loadTexts:
    docsIfCmtsModFECCodewordLength.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModFECCodewordLength.setDescription("The number of data bytes (k) in the forward error correction codeword. This object is not used if docsIfCmtsModFECErrorCorrection is zero.")


class _DocsIfCmtsModScramblerSeed_Type(Integer32):
    """Custom type docsIfCmtsModScramblerSeed based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_DocsIfCmtsModScramblerSeed_Type.__name__ = "Integer32"
_DocsIfCmtsModScramblerSeed_Object = MibTableColumn
docsIfCmtsModScramblerSeed = _DocsIfCmtsModScramblerSeed_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 9),
    _DocsIfCmtsModScramblerSeed_Type()
)
docsIfCmtsModScramblerSeed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModScramblerSeed.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModScramblerSeed.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModScramblerSeed.setDescription("The 15-bit seed value for the scrambler polynomial.")


class _DocsIfCmtsModMaxBurstSize_Type(Integer32):
    """Custom type docsIfCmtsModMaxBurstSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIfCmtsModMaxBurstSize_Type.__name__ = "Integer32"
_DocsIfCmtsModMaxBurstSize_Object = MibTableColumn
docsIfCmtsModMaxBurstSize = _DocsIfCmtsModMaxBurstSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 10),
    _DocsIfCmtsModMaxBurstSize_Type()
)
docsIfCmtsModMaxBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModMaxBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModMaxBurstSize.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsModMaxBurstSize.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModMaxBurstSize.setDescription("The maximum number of mini-slots that can be transmitted during this channel's burst time. Returns zero if the burst length is bounded by the allocation MAP rather than by this profile. Default value is 0, except for shortData, where it is 8.")
_DocsIfCmtsModGuardTimeSize_Type = Unsigned32
_DocsIfCmtsModGuardTimeSize_Object = MibTableColumn
docsIfCmtsModGuardTimeSize = _DocsIfCmtsModGuardTimeSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 11),
    _DocsIfCmtsModGuardTimeSize_Type()
)
docsIfCmtsModGuardTimeSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsModGuardTimeSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModGuardTimeSize.setUnits("Symbol-times")
if mibBuilder.loadTexts:
    docsIfCmtsModGuardTimeSize.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModGuardTimeSize.setDescription("The number of symbol-times that MUST follow the end of this channel's burst. Default value is the minimum time needed by the implementation for this modulation profile.")


class _DocsIfCmtsModLastCodewordShortened_Type(TruthValue):
    """Custom type docsIfCmtsModLastCodewordShortened based on TruthValue"""
    defaultValue = 1


_DocsIfCmtsModLastCodewordShortened_Type.__name__ = "TruthValue"
_DocsIfCmtsModLastCodewordShortened_Object = MibTableColumn
docsIfCmtsModLastCodewordShortened = _DocsIfCmtsModLastCodewordShortened_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 12),
    _DocsIfCmtsModLastCodewordShortened_Type()
)
docsIfCmtsModLastCodewordShortened.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModLastCodewordShortened.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModLastCodewordShortened.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModLastCodewordShortened.setDescription("Indicates whether the last FEC codeword is truncated.")


class _DocsIfCmtsModScrambler_Type(TruthValue):
    """Custom type docsIfCmtsModScrambler based on TruthValue"""
    defaultValue = 2


_DocsIfCmtsModScrambler_Type.__name__ = "TruthValue"
_DocsIfCmtsModScrambler_Object = MibTableColumn
docsIfCmtsModScrambler = _DocsIfCmtsModScrambler_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 13),
    _DocsIfCmtsModScrambler_Type()
)
docsIfCmtsModScrambler.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModScrambler.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModScrambler.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModScrambler.setDescription("Indicates whether the scrambler is employed.")


class _DocsIfCmtsModByteInterleaverDepth_Type(Unsigned32):
    """Custom type docsIfCmtsModByteInterleaverDepth based on Unsigned32"""
    defaultValue = 1


_DocsIfCmtsModByteInterleaverDepth_Type.__name__ = "Unsigned32"
_DocsIfCmtsModByteInterleaverDepth_Object = MibTableColumn
docsIfCmtsModByteInterleaverDepth = _DocsIfCmtsModByteInterleaverDepth_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 14),
    _DocsIfCmtsModByteInterleaverDepth_Type()
)
docsIfCmtsModByteInterleaverDepth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModByteInterleaverDepth.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModByteInterleaverDepth.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModByteInterleaverDepth.setDescription("ATDMA Byte Interleaver Depth (Ir). This object returns 1 for non-ATDMA profiles.")


class _DocsIfCmtsModByteInterleaverBlockSize_Type(Unsigned32):
    """Custom type docsIfCmtsModByteInterleaverBlockSize based on Unsigned32"""
    defaultValue = 18


_DocsIfCmtsModByteInterleaverBlockSize_Type.__name__ = "Unsigned32"
_DocsIfCmtsModByteInterleaverBlockSize_Object = MibTableColumn
docsIfCmtsModByteInterleaverBlockSize = _DocsIfCmtsModByteInterleaverBlockSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 15),
    _DocsIfCmtsModByteInterleaverBlockSize_Type()
)
docsIfCmtsModByteInterleaverBlockSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModByteInterleaverBlockSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModByteInterleaverBlockSize.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModByteInterleaverBlockSize.setDescription("ATDMA Byte Interleaver Block size (Br). This object returns zero for non-ATDMA profiles ")


class _DocsIfCmtsModPreambleType_Type(Integer32):
    """Custom type docsIfCmtsModPreambleType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("qpsk0", 1),
          ("qpsk1", 2))
    )


_DocsIfCmtsModPreambleType_Type.__name__ = "Integer32"
_DocsIfCmtsModPreambleType_Object = MibTableColumn
docsIfCmtsModPreambleType = _DocsIfCmtsModPreambleType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 16),
    _DocsIfCmtsModPreambleType_Type()
)
docsIfCmtsModPreambleType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModPreambleType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModPreambleType.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModPreambleType.setDescription("Preamble type for DOCSIS 2.0 bursts. The value 'unknown(0)' represents a row entry consisting only of DOCSIS 1.x bursts")


class _DocsIfCmtsModTcmErrorCorrectionOn_Type(TruthValue):
    """Custom type docsIfCmtsModTcmErrorCorrectionOn based on TruthValue"""
    defaultValue = 2


_DocsIfCmtsModTcmErrorCorrectionOn_Type.__name__ = "TruthValue"
_DocsIfCmtsModTcmErrorCorrectionOn_Object = MibTableColumn
docsIfCmtsModTcmErrorCorrectionOn = _DocsIfCmtsModTcmErrorCorrectionOn_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 17),
    _DocsIfCmtsModTcmErrorCorrectionOn_Type()
)
docsIfCmtsModTcmErrorCorrectionOn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModTcmErrorCorrectionOn.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModTcmErrorCorrectionOn.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModTcmErrorCorrectionOn.setDescription("Trellis Code Modulation (TCM) On/Off. This value returns false for non-S-CDMA profiles.")


class _DocsIfCmtsModScdmaInterleaverStepSize_Type(Unsigned32):
    """Custom type docsIfCmtsModScdmaInterleaverStepSize based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 32),
    )


_DocsIfCmtsModScdmaInterleaverStepSize_Type.__name__ = "Unsigned32"
_DocsIfCmtsModScdmaInterleaverStepSize_Object = MibTableColumn
docsIfCmtsModScdmaInterleaverStepSize = _DocsIfCmtsModScdmaInterleaverStepSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 18),
    _DocsIfCmtsModScdmaInterleaverStepSize_Type()
)
docsIfCmtsModScdmaInterleaverStepSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModScdmaInterleaverStepSize.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModScdmaInterleaverStepSize.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModScdmaInterleaverStepSize.setDescription(" S-CDMA Interleaver step size. This value returns zero for non-S-CDMA profiles.")
_DocsIfCmtsModScdmaSpreaderEnable_Type = TruthValue
_DocsIfCmtsModScdmaSpreaderEnable_Object = MibTableColumn
docsIfCmtsModScdmaSpreaderEnable = _DocsIfCmtsModScdmaSpreaderEnable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 19),
    _DocsIfCmtsModScdmaSpreaderEnable_Type()
)
docsIfCmtsModScdmaSpreaderEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModScdmaSpreaderEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModScdmaSpreaderEnable.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Tables 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModScdmaSpreaderEnable.setDescription(" S-CDMA spreader. This value returns false for non-S-CDMA profiles. Default value for IUC 3 and 4 is OFF; for all other IUCs it is ON.")


class _DocsIfCmtsModScdmaSubframeCodes_Type(Unsigned32):
    """Custom type docsIfCmtsModScdmaSubframeCodes based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 128),
    )


_DocsIfCmtsModScdmaSubframeCodes_Type.__name__ = "Unsigned32"
_DocsIfCmtsModScdmaSubframeCodes_Object = MibTableColumn
docsIfCmtsModScdmaSubframeCodes = _DocsIfCmtsModScdmaSubframeCodes_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 20),
    _DocsIfCmtsModScdmaSubframeCodes_Type()
)
docsIfCmtsModScdmaSubframeCodes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModScdmaSubframeCodes.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModScdmaSubframeCodes.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 6-7, and 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModScdmaSubframeCodes.setDescription(" S-CDMA sub-frame size. This value returns zero for non-S-CDMA profiles.")


class _DocsIfCmtsModChannelType_Type(DocsisUpstreamType):
    """Custom type docsIfCmtsModChannelType based on DocsisUpstreamType"""
    defaultValue = 1


_DocsIfCmtsModChannelType_Type.__name__ = "DocsisUpstreamType"
_DocsIfCmtsModChannelType_Object = MibTableColumn
docsIfCmtsModChannelType = _DocsIfCmtsModChannelType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 21),
    _DocsIfCmtsModChannelType_Type()
)
docsIfCmtsModChannelType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsIfCmtsModChannelType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModChannelType.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification SP-RFIv2.0-I10-051209, Table 8-19.")
if mibBuilder.loadTexts:
    docsIfCmtsModChannelType.setDescription("Describes the modulation channel type for this modulation entry. All the active entries in a modulation profile (that is all active entries that share a common docsIfCmtsModIndex) MUST have the same value of docsIfCmtsModChannelType.")


class _DocsIfCmtsModStorageType_Type(StorageType):
    """Custom type docsIfCmtsModStorageType based on StorageType"""
    defaultValue = 3


_DocsIfCmtsModStorageType_Type.__name__ = "StorageType"
_DocsIfCmtsModStorageType_Object = MibTableColumn
docsIfCmtsModStorageType = _DocsIfCmtsModStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 5, 1, 22),
    _DocsIfCmtsModStorageType_Type()
)
docsIfCmtsModStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsModStorageType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsModStorageType.setDescription("The storage type for this conceptual row. Entries with this object set to permanent(4) do not require write operations for read-write objects.")


class _DocsIfCmtsQosProfilePermissions_Type(Bits):
    """Custom type docsIfCmtsQosProfilePermissions based on Bits"""
    namedValues = NamedValues(
        *(("createByManagement", 0),
          ("updateByManagement", 1),
          ("createByModems", 2))
    )

_DocsIfCmtsQosProfilePermissions_Type.__name__ = "Bits"
_DocsIfCmtsQosProfilePermissions_Object = MibScalar
docsIfCmtsQosProfilePermissions = _DocsIfCmtsQosProfilePermissions_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 6),
    _DocsIfCmtsQosProfilePermissions_Type()
)
docsIfCmtsQosProfilePermissions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmtsQosProfilePermissions.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsQosProfilePermissions.setDescription("This object specifies permitted methods of creating entries in docsIfQosProfileTable. createByManagement(0) is set if entries can be created using SNMP. updateByManagement(1) is set if updating entries using SNMP is permitted. createByModems(2) is set if entries can be created based on information in REG-REQ MAC messages received from cable modems. Information in this object is only applicable if docsIfQosProfileTable is implemented as read-create. Otherwise, this object is implemented as read-only and returns createByModems(2). Either createByManagement(0) or updateByManagement(1) MUST be set when writing to this object. Note that BITS objects are encoded most significant bit first. For example, if bit 2 is set, the value of this object is the octet string '20'H.")
_DocsIfCmtsMacToCmTable_Object = MibTable
docsIfCmtsMacToCmTable = _DocsIfCmtsMacToCmTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 7)
)
if mibBuilder.loadTexts:
    docsIfCmtsMacToCmTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsMacToCmTable.setDescription("This is a table to provide a quick access index into the docsIfCmtsCmStatusTable. There is exactly one row in this table for each row in the docsIfCmtsCmStatusTable. In general, the management station SHOULD use this table only to get a pointer into the docsIfCmtsCmStatusTable (which corresponds to the CM's RF interface MAC address) and SHOULD not iterate (e.g., GetNext through) this table.")
_DocsIfCmtsMacToCmEntry_Object = MibTableRow
docsIfCmtsMacToCmEntry = _DocsIfCmtsMacToCmEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 7, 1)
)
docsIfCmtsMacToCmEntry.setIndexNames(
    (0, "DOCS-IF-MIB", "docsIfCmtsCmMac"),
)
if mibBuilder.loadTexts:
    docsIfCmtsMacToCmEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsMacToCmEntry.setDescription("A row in the docsIfCmtsMacToCmTable. An entry in this table exists for each cable modem that is connected to the CMTS implementing this table.")
_DocsIfCmtsCmMac_Type = MacAddress
_DocsIfCmtsCmMac_Object = MibTableColumn
docsIfCmtsCmMac = _DocsIfCmtsCmMac_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 7, 1, 1),
    _DocsIfCmtsCmMac_Type()
)
docsIfCmtsCmMac.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfCmtsCmMac.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmMac.setDescription("The RF side MAC address for the referenced CM (e.g., the interface on the CM that has docsCableMacLayer(127) as its ifType).")


class _DocsIfCmtsCmPtr_Type(Integer32):
    """Custom type docsIfCmtsCmPtr based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_DocsIfCmtsCmPtr_Type.__name__ = "Integer32"
_DocsIfCmtsCmPtr_Object = MibTableColumn
docsIfCmtsCmPtr = _DocsIfCmtsCmPtr_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 7, 1, 2),
    _DocsIfCmtsCmPtr_Type()
)
docsIfCmtsCmPtr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsCmPtr.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsCmPtr.setDescription("An row index into docsIfCmtsCmStatusTable. When queried with the correct instance value (e.g., a CM's MAC address), returns the index in docsIfCmtsCmStatusTable that represents that CM.")


class _DocsIfCmtsChannelUtilizationInterval_Type(Integer32):
    """Custom type docsIfCmtsChannelUtilizationInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86400),
    )


_DocsIfCmtsChannelUtilizationInterval_Type.__name__ = "Integer32"
_DocsIfCmtsChannelUtilizationInterval_Object = MibScalar
docsIfCmtsChannelUtilizationInterval = _DocsIfCmtsChannelUtilizationInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 8),
    _DocsIfCmtsChannelUtilizationInterval_Type()
)
docsIfCmtsChannelUtilizationInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtilizationInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtilizationInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtilizationInterval.setDescription("The time interval in seconds over which the channel utilization index is calculated. All upstream/downstream channels use the same docsIfCmtsChannelUtilizationInterval. Setting a value of zero disables utilization reporting. A channel utilization index is calculated over a fixed window applying to the most recent docsIfCmtsChannelUtilizationInterval. It would therefore be prudent to use a relatively short docsIfCmtsChannelUtilizationInterval. It is a vendor decision whether to reset the timer when docsIfCmtsChannelUtilizationInterval is changed during a utilization sampling period.")
_DocsIfCmtsChannelUtilizationTable_Object = MibTable
docsIfCmtsChannelUtilizationTable = _DocsIfCmtsChannelUtilizationTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 9)
)
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtilizationTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtilizationTable.setDescription("Reports utilization statistics for attached upstream and downstream physical channels.")
_DocsIfCmtsChannelUtilizationEntry_Object = MibTableRow
docsIfCmtsChannelUtilizationEntry = _DocsIfCmtsChannelUtilizationEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 9, 1)
)
docsIfCmtsChannelUtilizationEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-IF-MIB", "docsIfCmtsChannelUtIfType"),
    (0, "DOCS-IF-MIB", "docsIfCmtsChannelUtId"),
)
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtilizationEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtilizationEntry.setDescription("Utilization statistics for a single upstream or downstream physical channel. An entry exists in this table for each ifEntry with an ifType equal to docsCableDownstream (128) or docsCableUpstream (129).")
_DocsIfCmtsChannelUtIfType_Type = IANAifType
_DocsIfCmtsChannelUtIfType_Object = MibTableColumn
docsIfCmtsChannelUtIfType = _DocsIfCmtsChannelUtIfType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 9, 1, 1),
    _DocsIfCmtsChannelUtIfType_Type()
)
docsIfCmtsChannelUtIfType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtIfType.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtIfType.setDescription("The secondary index into this table. Indicates the IANA interface type associated with this physical channel. Only docsCableDownstream (128) and docsCableUpstream (129) are valid.")


class _DocsIfCmtsChannelUtId_Type(Integer32):
    """Custom type docsIfCmtsChannelUtId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIfCmtsChannelUtId_Type.__name__ = "Integer32"
_DocsIfCmtsChannelUtId_Object = MibTableColumn
docsIfCmtsChannelUtId = _DocsIfCmtsChannelUtId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 9, 1, 2),
    _DocsIfCmtsChannelUtId_Type()
)
docsIfCmtsChannelUtId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtId.setDescription("The tertiary index into this table. Indicates the CMTS identifier for this physical channel.")


class _DocsIfCmtsChannelUtUtilization_Type(Integer32):
    """Custom type docsIfCmtsChannelUtUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_DocsIfCmtsChannelUtUtilization_Type.__name__ = "Integer32"
_DocsIfCmtsChannelUtUtilization_Object = MibTableColumn
docsIfCmtsChannelUtUtilization = _DocsIfCmtsChannelUtUtilization_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 9, 1, 3),
    _DocsIfCmtsChannelUtUtilization_Type()
)
docsIfCmtsChannelUtUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtUtilization.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtUtilization.setUnits("percent")
if mibBuilder.loadTexts:
    docsIfCmtsChannelUtUtilization.setDescription("The calculated and truncated utilization index for this physical upstream or downstream channel, accurate as of the most recent docsIfCmtsChannelUtilizationInterval. Upstream Channel Utilization Index: The upstream channel utilization index is expressed as a percentage of mini-slots utilized on the physical channel, regardless of burst type. For an Initial Maintenance region, the mini-slots for the complete region are considered utilized if the CMTS received an upstream burst within the region from any CM on the physical channel. For contention REQ and REQ/DATA regions, the mini-slots for a transmission opportunity within the region are considered utilized if the CMTS received an upstream burst within the opportunity from any CM on the physical channel. For all other regions, utilized mini-slots are those in which the CMTS granted bandwidth to any unicast SID on the physical channel. For an upstream interface that has multiple logical upstream channels enabled, the utilization index is a weighted sum of utilization indices for the logical channels. The weight for each utilization index is the percentage of upstream mini-slots allocated for the corresponding logical channel. Example: If 75% of bandwidth is allocated to the first logical channel and 25% to the second, and the utilization indices for each are 60 and 40, respectively, the utilization index for the upstream physical channel is (60 * 0.75) + (40 * 0.25) = 55. This figure applies to the most recent utilization interval. Downstream Channel Utilization Index: The downstream channel utilization index is a percentage expressing the ratio between bytes used to transmit data versus the total number of bytes transmitted in the raw bandwidth of the MPEG channel. As with the upstream utilization index, the calculated value represents the most recent utilization interval. Formula: Downstream utilization index = (100 * (data bytes / raw bytes)) Definitions: Data bytes: Number of bytes transmitted as data in the docsIfCmtsChannelUtilizationInterval. Identical to docsIfCmtsDownChannelCtrUsed Bytes measured over the utilization interval. Raw bandwidth: Total number of bytes available for transmitting data, not including bytes used for headers and other overhead. Raw bytes: (raw bandwidth * docsIfCmtsChannelUtilizationInterval). Identical to docsIfCmtsDownChannelCtrTotal Bytes measured over the utilization interval.")
_DocsIfCmtsDownChannelCounterTable_Object = MibTable
docsIfCmtsDownChannelCounterTable = _DocsIfCmtsDownChannelCounterTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 10)
)
if mibBuilder.loadTexts:
    docsIfCmtsDownChannelCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsDownChannelCounterTable.setDescription("This table is implemented at the CMTS to collect downstream channel statistics for utilization calculations.")
_DocsIfCmtsDownChannelCounterEntry_Object = MibTableRow
docsIfCmtsDownChannelCounterEntry = _DocsIfCmtsDownChannelCounterEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 10, 1)
)
docsIfCmtsDownChannelCounterEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfCmtsDownChannelCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsDownChannelCounterEntry.setDescription("An entry provides a list of traffic counters for a single downstream channel. An entry in this table exists for each ifEntry with an ifType of docsCableDownstream(128).")


class _DocsIfCmtsDownChnlCtrId_Type(Integer32):
    """Custom type docsIfCmtsDownChnlCtrId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIfCmtsDownChnlCtrId_Type.__name__ = "Integer32"
_DocsIfCmtsDownChnlCtrId_Object = MibTableColumn
docsIfCmtsDownChnlCtrId = _DocsIfCmtsDownChnlCtrId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 10, 1, 1),
    _DocsIfCmtsDownChnlCtrId_Type()
)
docsIfCmtsDownChnlCtrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrId.setDescription("The Cable Modem Termination System identification of the downstream channel within this particular MAC interface. If the interface is down, the object returns the most current value. If the downstream channel ID is unknown, this object returns a value of 0.")
_DocsIfCmtsDownChnlCtrTotalBytes_Type = Counter32
_DocsIfCmtsDownChnlCtrTotalBytes_Object = MibTableColumn
docsIfCmtsDownChnlCtrTotalBytes = _DocsIfCmtsDownChnlCtrTotalBytes_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 10, 1, 2),
    _DocsIfCmtsDownChnlCtrTotalBytes_Type()
)
docsIfCmtsDownChnlCtrTotalBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrTotalBytes.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrTotalBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrTotalBytes.setDescription("At the CMTS, the total number of bytes in the Payload portion of MPEG Packets (i.e., not including MPEG header or pointer_field) transported by this downstream channel. This is the 32-bit version of docsIfCmtsDownChnlCtrExtTotalBytes, included to provide back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsDownChnlCtrUsedBytes_Type = Counter32
_DocsIfCmtsDownChnlCtrUsedBytes_Object = MibTableColumn
docsIfCmtsDownChnlCtrUsedBytes = _DocsIfCmtsDownChnlCtrUsedBytes_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 10, 1, 3),
    _DocsIfCmtsDownChnlCtrUsedBytes_Type()
)
docsIfCmtsDownChnlCtrUsedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrUsedBytes.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrUsedBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrUsedBytes.setDescription("At the CMTS, the total number of DOCSIS data bytes transported by this downstream channel. The number of data bytes is defined as the total number of bytes transported in DOCSIS payloads minus the number of stuff bytes transported in DOCSIS payloads. This is the 32-bit version of docsIfCmtsDownChnlCtrExtUsedBytes, included to provide back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsDownChnlCtrExtTotalBytes_Type = Counter64
_DocsIfCmtsDownChnlCtrExtTotalBytes_Object = MibTableColumn
docsIfCmtsDownChnlCtrExtTotalBytes = _DocsIfCmtsDownChnlCtrExtTotalBytes_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 10, 1, 4),
    _DocsIfCmtsDownChnlCtrExtTotalBytes_Type()
)
docsIfCmtsDownChnlCtrExtTotalBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrExtTotalBytes.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrExtTotalBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrExtTotalBytes.setDescription("At the CMTS, the total number of bytes in the Payload portion of MPEG Packets (i.e., not including MPEG header or pointer_field) transported by this downstream channel. This is the 64-bit version of docsIfCmtsDownChnlCtrTotalBytes and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsDownChnlCtrExtUsedBytes_Type = Counter64
_DocsIfCmtsDownChnlCtrExtUsedBytes_Object = MibTableColumn
docsIfCmtsDownChnlCtrExtUsedBytes = _DocsIfCmtsDownChnlCtrExtUsedBytes_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 10, 1, 5),
    _DocsIfCmtsDownChnlCtrExtUsedBytes_Type()
)
docsIfCmtsDownChnlCtrExtUsedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrExtUsedBytes.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrExtUsedBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    docsIfCmtsDownChnlCtrExtUsedBytes.setDescription("At the CMTS, the total number of DOCSIS data bytes transported by this downstream channel. The number of data bytes is defined as the total number of bytes transported in DOCSIS payloads minus the number of stuff bytes transported in DOCSIS payloads. This is the 64-bit version of docsIfCmtsDownChnlCtrUsedBytes and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChannelCounterTable_Object = MibTable
docsIfCmtsUpChannelCounterTable = _DocsIfCmtsUpChannelCounterTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11)
)
if mibBuilder.loadTexts:
    docsIfCmtsUpChannelCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChannelCounterTable.setDescription("This table is implemented at the CMTS to provide upstream channel statistics appropriate for channel utilization calculations.")
_DocsIfCmtsUpChannelCounterEntry_Object = MibTableRow
docsIfCmtsUpChannelCounterEntry = _DocsIfCmtsUpChannelCounterEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1)
)
docsIfCmtsUpChannelCounterEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfCmtsUpChannelCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChannelCounterEntry.setDescription("List of traffic statistics for a single upstream channel. For DOCSIS 2.0 CMTSs, an entry in this table exists for each ifEntry with an ifType of docsCableUpstreamChannel (205). For DOCSIS 1.x CMTSs, an entry in this table exists for each ifEntry with an ifType of docsCableUpstream (129).")


class _DocsIfCmtsUpChnlCtrId_Type(Integer32):
    """Custom type docsIfCmtsUpChnlCtrId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsIfCmtsUpChnlCtrId_Type.__name__ = "Integer32"
_DocsIfCmtsUpChnlCtrId_Object = MibTableColumn
docsIfCmtsUpChnlCtrId = _DocsIfCmtsUpChnlCtrId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 1),
    _DocsIfCmtsUpChnlCtrId_Type()
)
docsIfCmtsUpChnlCtrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrId.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrId.setDescription("The CMTS identification of the upstream channel.")
_DocsIfCmtsUpChnlCtrTotalMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrTotalMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrTotalMslots = _DocsIfCmtsUpChnlCtrTotalMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 2),
    _DocsIfCmtsUpChnlCtrTotalMslots_Type()
)
docsIfCmtsUpChnlCtrTotalMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalMslots.setDescription("Current count, from CMTS initialization, of all mini-slots defined for this upstream logical channel. This count includes all IUCs and SIDs, even those allocated to the NULL SID for a 2.0 logical channel that is inactive. This is the 32-bit version of docsIfCmtsUpChnlCtrExtTotalMslots and is included for back compatibility with SNMPv1 managers. Support for this object is mandatory. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrUcastGrantedMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrUcastGrantedMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrUcastGrantedMslots = _DocsIfCmtsUpChnlCtrUcastGrantedMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 3),
    _DocsIfCmtsUpChnlCtrUcastGrantedMslots_Type()
)
docsIfCmtsUpChnlCtrUcastGrantedMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUcastGrantedMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUcastGrantedMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUcastGrantedMslots.setDescription("Current count, from CMTS initialization, of unicast granted mini-slots on the upstream logical channel, regardless of burst type. Unicast granted mini-slots are those in which the CMTS assigned bandwidth to any unicast SID on the logical channel. However, this object does not include minis-lots for reserved IUCs, or grants to SIDs designated as meaning 'no CM'. This is the 32-bit version of docsIfCmtsUpChnlCtrExtUcastGrantedMslots, and is included for back compatibility with SNMPv1 managers. Support for this object is mandatory. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrTotalCntnMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrTotalCntnMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrTotalCntnMslots = _DocsIfCmtsUpChnlCtrTotalCntnMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 4),
    _DocsIfCmtsUpChnlCtrTotalCntnMslots_Type()
)
docsIfCmtsUpChnlCtrTotalCntnMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnMslots.setDescription("Current count, from CMTS initialization, of contention mini-slots defined for this upstream logical channel. This count includes all mini-slots assigned to a broadcast or multicast SID on the logical channel. This is the 32-bit version of docsIfCmtsUpChnlCtrExtTotalCntnMslots, and is included for back compatibility with SNMPv1 managers. Support for this object is mandatory. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrUsedCntnMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrUsedCntnMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrUsedCntnMslots = _DocsIfCmtsUpChnlCtrUsedCntnMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 5),
    _DocsIfCmtsUpChnlCtrUsedCntnMslots_Type()
)
docsIfCmtsUpChnlCtrUsedCntnMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnMslots.setDescription("Current count, from CMTS initialization, of contention mini-slots utilized on the upstream logical channel. For contention regions, utilized mini-slots are those in which the CMTS correctly received an upstream burst from any CM on the upstream logical channel. This is the 32-bit version of docsIfCmtsUpChnlCtrExtUsedCntnMslots and is included for back compatibility with SNMPv1 managers. Support for this object is mandatory. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtTotalMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtTotalMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtTotalMslots = _DocsIfCmtsUpChnlCtrExtTotalMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 6),
    _DocsIfCmtsUpChnlCtrExtTotalMslots_Type()
)
docsIfCmtsUpChnlCtrExtTotalMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalMslots.setDescription("Current count, from CMTS initialization, of all mini-slots defined for this upstream logical channel. This count includes all IUCs and SIDs, even those allocated to the NULL SID for a 2.0 logical channel that is inactive. This is the 64-bit version of docsIfCmtsUpChnlCtrTotalMslots and will not be accessible to SNMPv1 managers. Support for this object is mandatory. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtUcastGrantedMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtUcastGrantedMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtUcastGrantedMslots = _DocsIfCmtsUpChnlCtrExtUcastGrantedMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 7),
    _DocsIfCmtsUpChnlCtrExtUcastGrantedMslots_Type()
)
docsIfCmtsUpChnlCtrExtUcastGrantedMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUcastGrantedMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUcastGrantedMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUcastGrantedMslots.setDescription("Current count, from CMTS initialization, of unicast granted mini-slots on the upstream logical channel, regardless of burst type. Unicast granted mini-slots are those in which the CMTS assigned bandwidth to any unicast SID on the logical channel. However, this object does not include mini-slots for reserved IUCs, or grants to SIDs designated as meaning 'no CM'. This is the 64-bit version of docsIfCmtsUpChnlCtrUcastGrantedMslots and will not be accessible to SNMPv1 managers. Support for this object is mandatory. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtTotalCntnMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtTotalCntnMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtTotalCntnMslots = _DocsIfCmtsUpChnlCtrExtTotalCntnMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 8),
    _DocsIfCmtsUpChnlCtrExtTotalCntnMslots_Type()
)
docsIfCmtsUpChnlCtrExtTotalCntnMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnMslots.setDescription("Current count, from CMTS initialization, of contention mini-slots defined for this upstream logical channel. This count includes all mini-slots assigned to a broadcast or multicast SID on the logical channel. This is the 64-bit version of docsIfCmtsUpChnlCtrTotalCntnMslots and will not be accessible to SNMPv1 managers. Support for this object is mandatory. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtUsedCntnMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtUsedCntnMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtUsedCntnMslots = _DocsIfCmtsUpChnlCtrExtUsedCntnMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 9),
    _DocsIfCmtsUpChnlCtrExtUsedCntnMslots_Type()
)
docsIfCmtsUpChnlCtrExtUsedCntnMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnMslots.setDescription("Current count, from CMTS initialization, of contention mini-slots utilized on the upstream logical channel. For contention regions, utilized mini-slots are those in which the CMTS correctly received an upstream burst from any CM on the upstream logical channel. This is the 64-bit version of docsIfCmtsUpChnlCtrUsedCntnMslots and will not be accessible to SNMPv1 managers. Support for this object is mandatory. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrCollCntnMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrCollCntnMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrCollCntnMslots = _DocsIfCmtsUpChnlCtrCollCntnMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 10),
    _DocsIfCmtsUpChnlCtrCollCntnMslots_Type()
)
docsIfCmtsUpChnlCtrCollCntnMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnMslots.setDescription("Current count, from CMTS initialization, of contention mini-slots subjected to collisions on the upstream logical channel. For contention regions, these are the mini-slots applicable to bursts that the CMTS detected but could not correctly receive. This is the 32-bit version of docsIfCmtsUpChnlCtrExtCollCntnMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrTotalCntnReqMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrTotalCntnReqMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrTotalCntnReqMslots = _DocsIfCmtsUpChnlCtrTotalCntnReqMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 11),
    _DocsIfCmtsUpChnlCtrTotalCntnReqMslots_Type()
)
docsIfCmtsUpChnlCtrTotalCntnReqMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnReqMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnReqMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnReqMslots.setDescription("Current count, from CMTS initialization, of contention request mini-slots defined for this upstream logical channel. This count includes all mini-slots for IUC1 assigned to a broadcast or multicast SID on the logical channel. This is the 32-bit version of docsIfCmtsUpChnlCtrExtTotalCntnReqMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrUsedCntnReqMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrUsedCntnReqMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrUsedCntnReqMslots = _DocsIfCmtsUpChnlCtrUsedCntnReqMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 12),
    _DocsIfCmtsUpChnlCtrUsedCntnReqMslots_Type()
)
docsIfCmtsUpChnlCtrUsedCntnReqMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnReqMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnReqMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnReqMslots.setDescription("Current count, from CMTS initialization, of contention request mini-slots utilized on this upstream logical channel. This count includes all contention mini-slots for IUC1 applicable to bursts that the CMTS correctly received. This is the 32-bit version of docsIfCmtsUpChnlCtrExtUsedCntnReqMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrCollCntnReqMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrCollCntnReqMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrCollCntnReqMslots = _DocsIfCmtsUpChnlCtrCollCntnReqMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 13),
    _DocsIfCmtsUpChnlCtrCollCntnReqMslots_Type()
)
docsIfCmtsUpChnlCtrCollCntnReqMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnReqMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnReqMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnReqMslots.setDescription("Current count, from CMTS initialization, of contention request mini-slots subjected to collisions on this upstream logical channel. This includes all contention mini-slots for IUC1 applicable to bursts that the CMTS detected but could not correctly receive. This is the 32-bit version of docsIfCmtsUpChnlCtrExtCollCntnReqMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrTotalCntnReqDataMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrTotalCntnReqDataMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrTotalCntnReqDataMslots = _DocsIfCmtsUpChnlCtrTotalCntnReqDataMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 14),
    _DocsIfCmtsUpChnlCtrTotalCntnReqDataMslots_Type()
)
docsIfCmtsUpChnlCtrTotalCntnReqDataMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnReqDataMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnReqDataMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnReqDataMslots.setDescription("Current count, from CMTS initialization, of contention request data mini-slots defined for this upstream logical channel. This count includes all mini-slots for IUC2 assigned to a broadcast or multicast SID on the logical channel. This is the 32-bit version of docsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrUsedCntnReqDataMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrUsedCntnReqDataMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrUsedCntnReqDataMslots = _DocsIfCmtsUpChnlCtrUsedCntnReqDataMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 15),
    _DocsIfCmtsUpChnlCtrUsedCntnReqDataMslots_Type()
)
docsIfCmtsUpChnlCtrUsedCntnReqDataMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnReqDataMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnReqDataMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnReqDataMslots.setDescription("Current count, from CMTS initialization, of contention request data mini-slots utilized on this upstream logical channel. This includes all contention mini-slots for IUC2 applicable to bursts that the CMTS correctly received. This is the 32-bit version of docsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrCollCntnReqDataMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrCollCntnReqDataMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrCollCntnReqDataMslots = _DocsIfCmtsUpChnlCtrCollCntnReqDataMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 16),
    _DocsIfCmtsUpChnlCtrCollCntnReqDataMslots_Type()
)
docsIfCmtsUpChnlCtrCollCntnReqDataMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnReqDataMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnReqDataMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnReqDataMslots.setDescription("Current count, from CMTS initialization, of contention request data mini-slots subjected to collisions on this upstream logical channel. This includes all contention mini-slots for IUC2 applicable to bursts that the CMTS detected, but could not correctly receive. This is the 32-bit version of docsIfCmtsUpChnlCtrExtCollCntnReqDataMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrTotalCntnInitMaintMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrTotalCntnInitMaintMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrTotalCntnInitMaintMslots = _DocsIfCmtsUpChnlCtrTotalCntnInitMaintMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 17),
    _DocsIfCmtsUpChnlCtrTotalCntnInitMaintMslots_Type()
)
docsIfCmtsUpChnlCtrTotalCntnInitMaintMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnInitMaintMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnInitMaintMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrTotalCntnInitMaintMslots.setDescription("Current count, from CMTS initialization, of contention initial maintenance mini-slots defined for this upstream logical channel. This includes all mini-slots for IUC3 assigned to a broadcast or multicast SID on the logical channel. This is the 32-bit version of docsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrUsedCntnInitMaintMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrUsedCntnInitMaintMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrUsedCntnInitMaintMslots = _DocsIfCmtsUpChnlCtrUsedCntnInitMaintMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 18),
    _DocsIfCmtsUpChnlCtrUsedCntnInitMaintMslots_Type()
)
docsIfCmtsUpChnlCtrUsedCntnInitMaintMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnInitMaintMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrUsedCntnInitMaintMslots.setDescription("Current count, from CMTS initialization, of contention initial maintenance mini-slots utilized on this upstream logical channel. This includes all contention mini-slots for IUC3 applicable to bursts that the CMTS correctly received. This is the 32-bit version of docsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrCollCntnInitMaintMslots_Type = Counter32
_DocsIfCmtsUpChnlCtrCollCntnInitMaintMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrCollCntnInitMaintMslots = _DocsIfCmtsUpChnlCtrCollCntnInitMaintMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 19),
    _DocsIfCmtsUpChnlCtrCollCntnInitMaintMslots_Type()
)
docsIfCmtsUpChnlCtrCollCntnInitMaintMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnInitMaintMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnInitMaintMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrCollCntnInitMaintMslots.setDescription("Current count, from CMTS initialization, of contention initial maintenance mini-slots subjected to collisions on this upstream logical channel. This includes all contention mini-slots for IUC3 applicable to bursts that the CMTS detected, but could not correctly receive. This is the 32-bit version of docsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots and is included for back compatibility with SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtCollCntnMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtCollCntnMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtCollCntnMslots = _DocsIfCmtsUpChnlCtrExtCollCntnMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 20),
    _DocsIfCmtsUpChnlCtrExtCollCntnMslots_Type()
)
docsIfCmtsUpChnlCtrExtCollCntnMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnMslots.setDescription("Current count, from CMTS initialization, of collision contention mini-slots on the upstream logical channel. For contention regions, these are the mini-slots applicable to bursts that the CMTS detected, but could not correctly receive. This is the 64-bit version of docsIfCmtsUpChnlCtrCollCntnMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtTotalCntnReqMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtTotalCntnReqMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtTotalCntnReqMslots = _DocsIfCmtsUpChnlCtrExtTotalCntnReqMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 21),
    _DocsIfCmtsUpChnlCtrExtTotalCntnReqMslots_Type()
)
docsIfCmtsUpChnlCtrExtTotalCntnReqMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnReqMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnReqMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnReqMslots.setDescription("Current count, from CMTS initialization, of contention request mini-slots defined for this upstream logical channel. This count includes all mini-slots for IUC1 assigned to a broadcast or multicast SID on the logical channel. This is the 64-bit version of docsIfCmtsUpChnlCtrTotalCntnReqMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtUsedCntnReqMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtUsedCntnReqMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtUsedCntnReqMslots = _DocsIfCmtsUpChnlCtrExtUsedCntnReqMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 22),
    _DocsIfCmtsUpChnlCtrExtUsedCntnReqMslots_Type()
)
docsIfCmtsUpChnlCtrExtUsedCntnReqMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnReqMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnReqMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnReqMslots.setDescription("Current count, from CMTS initialization, of contention request mini-slots utilized on this upstream logical channel. This count includes all contention mini-slots for IUC1 applicable to bursts that the CMTS correctly received. This is the 64-bit version of docsIfCmtsUpChnlCtrUsedCntnReqMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtCollCntnReqMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtCollCntnReqMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtCollCntnReqMslots = _DocsIfCmtsUpChnlCtrExtCollCntnReqMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 23),
    _DocsIfCmtsUpChnlCtrExtCollCntnReqMslots_Type()
)
docsIfCmtsUpChnlCtrExtCollCntnReqMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnReqMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnReqMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnReqMslots.setDescription("Current count, from CMTS initialization, of contention request mini-slots subjected to collisions on this upstream logical channel. This includes all contention mini-slots for IUC1 applicable to bursts that the CMTS detected, but could not correctly receive. This is the 64-bit version of docsIfCmtsUpChnlCtrCollCntnReqMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots = _DocsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 24),
    _DocsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots_Type()
)
docsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots.setDescription("Current count, from CMTS initialization, of contention request data mini-slots defined for this upstream logical channel. This count includes all mini-slots for IUC2 assigned to a broadcast or multicast SID on the logical channel. This is the 64-bit version of docsIfCmtsUpChnlCtrTotalCntnReqDataMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots = _DocsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 25),
    _DocsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots_Type()
)
docsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots.setDescription("Current count, from CMTS initialization, of contention request data mini-slots utilized on this upstream logical channel. This includes all contention mini-slots for IUC2 applicable to bursts that the CMTS correctly received. This is the 64-bit version of docsIfCmtsUpChnlCtrUsedCntnReqDataMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtCollCntnReqDataMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtCollCntnReqDataMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtCollCntnReqDataMslots = _DocsIfCmtsUpChnlCtrExtCollCntnReqDataMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 26),
    _DocsIfCmtsUpChnlCtrExtCollCntnReqDataMslots_Type()
)
docsIfCmtsUpChnlCtrExtCollCntnReqDataMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnReqDataMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnReqDataMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnReqDataMslots.setDescription("Current count, from CMTS initialization, of contention request data mini-slots subjected to collisions on this upstream logical channel. This includes all contention mini-slots for IUC2 applicable to bursts that the CMTS detected, but could not correctly receive. This is the 64-bit version of docsIfCmtsUpChnlCtrCollCntnReqDataMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots = _DocsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 27),
    _DocsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots_Type()
)
docsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots.setDescription("Current count, from CMTS initialization, of initial maintenance mini-slots defined for this upstream logical channel. This count includes all mini-slots for IUC3 assigned to a broadcast or multicast SID on the logical channel. This is the 64-bit version of docsIfCmtsUpChnlCtrTotalCntnInitMaintMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots = _DocsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 28),
    _DocsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots_Type()
)
docsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots.setDescription("Current count, from CMTS initialization, of initial maintenance mini-slots utilized on this upstream logical channel. This includes all contention mini-slots for IUC3 applicable to bursts that the CMTS correctly received. This is the 64-bit version of docsIfCmtsUpChnlCtrUsedCntnInitMaintMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots_Type = Counter64
_DocsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots_Object = MibTableColumn
docsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots = _DocsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 1, 3, 11, 1, 29),
    _DocsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots_Type()
)
docsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots.setUnits("mini-slots")
if mibBuilder.loadTexts:
    docsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots.setDescription("Current count, from CMTS initialization, of contention initial maintenance mini-slots subjected to collisions on this upstream logical channel. This includes all contention mini-slots for IUC3 applicable to bursts that the CMTS detected, but could not correctly receive. This is the 64-bit version of docsIfCmtsUpChnlCtrCollCntnInitMaintMslots and will not be accessible to SNMPv1 managers. Discontinuities in the value of this counter can occur at reinitialization of the managed system, and at other times as indicated by the value of ifCounterDiscontinuityTime for the associated ifIndex.")
_DocsIfNotification_ObjectIdentity = ObjectIdentity
docsIfNotification = _DocsIfNotification_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 2)
)
_DocsIfConformance_ObjectIdentity = ObjectIdentity
docsIfConformance = _DocsIfConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 3)
)
_DocsIfCompliances_ObjectIdentity = ObjectIdentity
docsIfCompliances = _DocsIfCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 1)
)
_DocsIfGroups_ObjectIdentity = ObjectIdentity
docsIfGroups = _DocsIfGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 2)
)

# Managed Objects groups

docsIfBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 2, 1)
)
docsIfBasicGroup.setObjects(
      *(("DOCS-IF-MIB", "docsIfDownChannelId"),
        ("DOCS-IF-MIB", "docsIfDownChannelFrequency"),
        ("DOCS-IF-MIB", "docsIfDownChannelWidth"),
        ("DOCS-IF-MIB", "docsIfDownChannelModulation"),
        ("DOCS-IF-MIB", "docsIfDownChannelInterleave"),
        ("DOCS-IF-MIB", "docsIfDownChannelPower"),
        ("DOCS-IF-MIB", "docsIfUpChannelId"),
        ("DOCS-IF-MIB", "docsIfUpChannelFrequency"),
        ("DOCS-IF-MIB", "docsIfUpChannelWidth"),
        ("DOCS-IF-MIB", "docsIfUpChannelModulationProfile"),
        ("DOCS-IF-MIB", "docsIfUpChannelSlotSize"),
        ("DOCS-IF-MIB", "docsIfUpChannelTxTimingOffset"),
        ("DOCS-IF-MIB", "docsIfUpChannelRangingBackoffStart"),
        ("DOCS-IF-MIB", "docsIfUpChannelRangingBackoffEnd"),
        ("DOCS-IF-MIB", "docsIfUpChannelTxBackoffStart"),
        ("DOCS-IF-MIB", "docsIfUpChannelTxBackoffEnd"),
        ("DOCS-IF-MIB", "docsIfQosProfPriority"),
        ("DOCS-IF-MIB", "docsIfQosProfMaxUpBandwidth"),
        ("DOCS-IF-MIB", "docsIfQosProfGuarUpBandwidth"),
        ("DOCS-IF-MIB", "docsIfQosProfMaxDownBandwidth"),
        ("DOCS-IF-MIB", "docsIfQosProfMaxTxBurst"),
        ("DOCS-IF-MIB", "docsIfQosProfBaselinePrivacy"),
        ("DOCS-IF-MIB", "docsIfQosProfStatus"),
        ("DOCS-IF-MIB", "docsIfSigQIncludesContention"),
        ("DOCS-IF-MIB", "docsIfSigQUnerroreds"),
        ("DOCS-IF-MIB", "docsIfSigQCorrecteds"),
        ("DOCS-IF-MIB", "docsIfSigQUncorrectables"),
        ("DOCS-IF-MIB", "docsIfSigQSignalNoise"),
        ("DOCS-IF-MIB", "docsIfSigQMicroreflections"),
        ("DOCS-IF-MIB", "docsIfSigQEqualizationData"))
)
if mibBuilder.loadTexts:
    docsIfBasicGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsIfBasicGroup.setDescription("Group of objects implemented in both cable modems and cable modem termination systems.")

docsIfCmGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 2, 2)
)
docsIfCmGroup.setObjects(
      *(("DOCS-IF-MIB", "docsIfCmCmtsAddress"),
        ("DOCS-IF-MIB", "docsIfCmCapabilities"),
        ("DOCS-IF-MIB", "docsIfCmRangingTimeout"),
        ("DOCS-IF-MIB", "docsIfCmStatusValue"),
        ("DOCS-IF-MIB", "docsIfCmStatusCode"),
        ("DOCS-IF-MIB", "docsIfCmStatusTxPower"),
        ("DOCS-IF-MIB", "docsIfCmStatusResets"),
        ("DOCS-IF-MIB", "docsIfCmStatusLostSyncs"),
        ("DOCS-IF-MIB", "docsIfCmStatusInvalidMaps"),
        ("DOCS-IF-MIB", "docsIfCmStatusInvalidUcds"),
        ("DOCS-IF-MIB", "docsIfCmStatusInvalidRangingResponses"),
        ("DOCS-IF-MIB", "docsIfCmStatusInvalidRegistrationResponses"),
        ("DOCS-IF-MIB", "docsIfCmStatusT1Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmStatusT2Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmStatusT3Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmStatusT4Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmStatusRangingAborteds"),
        ("DOCS-IF-MIB", "docsIfCmServiceQosProfile"),
        ("DOCS-IF-MIB", "docsIfCmServiceTxSlotsImmed"),
        ("DOCS-IF-MIB", "docsIfCmServiceTxSlotsDed"),
        ("DOCS-IF-MIB", "docsIfCmServiceTxRetries"),
        ("DOCS-IF-MIB", "docsIfCmServiceTxExceededs"),
        ("DOCS-IF-MIB", "docsIfCmServiceRqRetries"),
        ("DOCS-IF-MIB", "docsIfCmServiceRqExceededs"))
)
if mibBuilder.loadTexts:
    docsIfCmGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsIfCmGroup.setDescription("Group of objects implemented in cable modems.")

docsIfCmtsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 2, 3)
)
docsIfCmtsGroup.setObjects(
      *(("DOCS-IF-MIB", "docsIfCmtsCapabilities"),
        ("DOCS-IF-MIB", "docsIfCmtsSyncInterval"),
        ("DOCS-IF-MIB", "docsIfCmtsUcdInterval"),
        ("DOCS-IF-MIB", "docsIfCmtsMaxServiceIds"),
        ("DOCS-IF-MIB", "docsIfCmtsInvitedRangingAttempts"),
        ("DOCS-IF-MIB", "docsIfCmtsInsertInterval"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusInvalidRangeReqs"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusRangingAborteds"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusInvalidRegReqs"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusFailedRegReqs"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusInvalidDataReqs"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusT5Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusMacAddress"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusIpAddress"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusDownChannelIfIndex"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusUpChannelIfIndex"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusRxPower"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusTimingOffset"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusEqualizationData"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusValue"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusUnerroreds"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusCorrecteds"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusUncorrectables"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusSignalNoise"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusMicroreflections"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceCmStatusIndex"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceAdminStatus"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceQosProfile"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceCreateTime"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceInOctets"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceInPackets"),
        ("DOCS-IF-MIB", "docsIfCmtsModType"),
        ("DOCS-IF-MIB", "docsIfCmtsModControl"),
        ("DOCS-IF-MIB", "docsIfCmtsModPreambleLen"),
        ("DOCS-IF-MIB", "docsIfCmtsModDifferentialEncoding"),
        ("DOCS-IF-MIB", "docsIfCmtsModFECErrorCorrection"),
        ("DOCS-IF-MIB", "docsIfCmtsModFECCodewordLength"),
        ("DOCS-IF-MIB", "docsIfCmtsModScramblerSeed"),
        ("DOCS-IF-MIB", "docsIfCmtsModMaxBurstSize"),
        ("DOCS-IF-MIB", "docsIfCmtsModGuardTimeSize"),
        ("DOCS-IF-MIB", "docsIfCmtsModLastCodewordShortened"),
        ("DOCS-IF-MIB", "docsIfCmtsModScrambler"),
        ("DOCS-IF-MIB", "docsIfCmtsQosProfilePermissions"),
        ("DOCS-IF-MIB", "docsIfCmtsCmPtr"))
)
if mibBuilder.loadTexts:
    docsIfCmtsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsIfCmtsGroup.setDescription("Group of objects implemented in Cable Modem Termination Systems.")

docsIfObsoleteGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 2, 4)
)
docsIfObsoleteGroup.setObjects(
      *(("DOCS-IF-MIB", "docsIfCmRangingRespTimeout"),
        ("DOCS-IF-MIB", "docsIfCmtsInsertionInterval"))
)
if mibBuilder.loadTexts:
    docsIfObsoleteGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsIfObsoleteGroup.setDescription("Group of objects obsoleted.")

docsIfBasicGroupV2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 2, 5)
)
docsIfBasicGroupV2.setObjects(
      *(("DOCS-IF-MIB", "docsIfDownChannelId"),
        ("DOCS-IF-MIB", "docsIfDownChannelFrequency"),
        ("DOCS-IF-MIB", "docsIfDownChannelWidth"),
        ("DOCS-IF-MIB", "docsIfDownChannelModulation"),
        ("DOCS-IF-MIB", "docsIfDownChannelInterleave"),
        ("DOCS-IF-MIB", "docsIfDownChannelPower"),
        ("DOCS-IF-MIB", "docsIfDownChannelAnnex"),
        ("DOCS-IF-MIB", "docsIfUpChannelId"),
        ("DOCS-IF-MIB", "docsIfUpChannelFrequency"),
        ("DOCS-IF-MIB", "docsIfUpChannelWidth"),
        ("DOCS-IF-MIB", "docsIfUpChannelModulationProfile"),
        ("DOCS-IF-MIB", "docsIfUpChannelSlotSize"),
        ("DOCS-IF-MIB", "docsIfUpChannelTxTimingOffset"),
        ("DOCS-IF-MIB", "docsIfUpChannelRangingBackoffStart"),
        ("DOCS-IF-MIB", "docsIfUpChannelRangingBackoffEnd"),
        ("DOCS-IF-MIB", "docsIfUpChannelTxBackoffStart"),
        ("DOCS-IF-MIB", "docsIfUpChannelTxBackoffEnd"),
        ("DOCS-IF-MIB", "docsIfUpChannelScdmaActiveCodes"),
        ("DOCS-IF-MIB", "docsIfUpChannelScdmaCodesPerSlot"),
        ("DOCS-IF-MIB", "docsIfUpChannelScdmaFrameSize"),
        ("DOCS-IF-MIB", "docsIfUpChannelScdmaHoppingSeed"),
        ("DOCS-IF-MIB", "docsIfUpChannelType"),
        ("DOCS-IF-MIB", "docsIfUpChannelCloneFrom"),
        ("DOCS-IF-MIB", "docsIfUpChannelUpdate"),
        ("DOCS-IF-MIB", "docsIfUpChannelStatus"),
        ("DOCS-IF-MIB", "docsIfUpChannelPreEqEnable"),
        ("DOCS-IF-MIB", "docsIfQosProfPriority"),
        ("DOCS-IF-MIB", "docsIfQosProfMaxUpBandwidth"),
        ("DOCS-IF-MIB", "docsIfQosProfGuarUpBandwidth"),
        ("DOCS-IF-MIB", "docsIfQosProfMaxDownBandwidth"),
        ("DOCS-IF-MIB", "docsIfQosProfBaselinePrivacy"),
        ("DOCS-IF-MIB", "docsIfQosProfStatus"),
        ("DOCS-IF-MIB", "docsIfQosProfMaxTransmitBurst"),
        ("DOCS-IF-MIB", "docsIfSigQIncludesContention"),
        ("DOCS-IF-MIB", "docsIfSigQUnerroreds"),
        ("DOCS-IF-MIB", "docsIfSigQCorrecteds"),
        ("DOCS-IF-MIB", "docsIfSigQUncorrectables"),
        ("DOCS-IF-MIB", "docsIfSigQSignalNoise"),
        ("DOCS-IF-MIB", "docsIfSigQMicroreflections"),
        ("DOCS-IF-MIB", "docsIfSigQExtUnerroreds"),
        ("DOCS-IF-MIB", "docsIfSigQExtCorrecteds"),
        ("DOCS-IF-MIB", "docsIfSigQExtUncorrectables"),
        ("DOCS-IF-MIB", "docsIfDocsisBaseCapability"))
)
if mibBuilder.loadTexts:
    docsIfBasicGroupV2.setStatus("current")
if mibBuilder.loadTexts:
    docsIfBasicGroupV2.setDescription("Group of objects implemented in both cable modems and cable modem termination systems.")

docsIfCmGroupV2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 2, 6)
)
docsIfCmGroupV2.setObjects(
      *(("DOCS-IF-MIB", "docsIfCmCmtsAddress"),
        ("DOCS-IF-MIB", "docsIfCmCapabilities"),
        ("DOCS-IF-MIB", "docsIfCmRangingTimeout"),
        ("DOCS-IF-MIB", "docsIfCmStatusValue"),
        ("DOCS-IF-MIB", "docsIfCmStatusCode"),
        ("DOCS-IF-MIB", "docsIfCmStatusTxPower"),
        ("DOCS-IF-MIB", "docsIfCmStatusResets"),
        ("DOCS-IF-MIB", "docsIfCmStatusLostSyncs"),
        ("DOCS-IF-MIB", "docsIfCmStatusInvalidMaps"),
        ("DOCS-IF-MIB", "docsIfCmStatusInvalidUcds"),
        ("DOCS-IF-MIB", "docsIfCmStatusInvalidRangingResponses"),
        ("DOCS-IF-MIB", "docsIfCmStatusInvalidRegistrationResponses"),
        ("DOCS-IF-MIB", "docsIfCmStatusT1Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmStatusT2Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmStatusT3Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmStatusT4Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmStatusRangingAborteds"),
        ("DOCS-IF-MIB", "docsIfCmStatusDocsisOperMode"),
        ("DOCS-IF-MIB", "docsIfCmStatusModulationType"),
        ("DOCS-IF-MIB", "docsIfCmStatusEqualizationData"),
        ("DOCS-IF-MIB", "docsIfCmStatusUCCs"),
        ("DOCS-IF-MIB", "docsIfCmStatusUCCFails"),
        ("DOCS-IF-MIB", "docsIfCmServiceQosProfile"),
        ("DOCS-IF-MIB", "docsIfCmServiceTxSlotsImmed"),
        ("DOCS-IF-MIB", "docsIfCmServiceTxSlotsDed"),
        ("DOCS-IF-MIB", "docsIfCmServiceTxRetries"),
        ("DOCS-IF-MIB", "docsIfCmServiceTxExceededs"),
        ("DOCS-IF-MIB", "docsIfCmServiceRqRetries"),
        ("DOCS-IF-MIB", "docsIfCmServiceRqExceededs"),
        ("DOCS-IF-MIB", "docsIfCmServiceExtTxSlotsImmed"),
        ("DOCS-IF-MIB", "docsIfCmServiceExtTxSlotsDed"),
        ("DOCS-IF-MIB", "docsIfSigQEqualizationData"))
)
if mibBuilder.loadTexts:
    docsIfCmGroupV2.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmGroupV2.setDescription("Group of objects implemented in cable modems.")

docsIfCmtsGroupV2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 2, 7)
)
docsIfCmtsGroupV2.setObjects(
      *(("DOCS-IF-MIB", "docsIfCmtsCapabilities"),
        ("DOCS-IF-MIB", "docsIfCmtsSyncInterval"),
        ("DOCS-IF-MIB", "docsIfCmtsUcdInterval"),
        ("DOCS-IF-MIB", "docsIfCmtsMaxServiceIds"),
        ("DOCS-IF-MIB", "docsIfCmtsInvitedRangingAttempts"),
        ("DOCS-IF-MIB", "docsIfCmtsInsertInterval"),
        ("DOCS-IF-MIB", "docsIfCmtsMacStorageType"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusInvalidRangeReqs"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusRangingAborteds"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusInvalidRegReqs"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusFailedRegReqs"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusInvalidDataReqs"),
        ("DOCS-IF-MIB", "docsIfCmtsStatusT5Timeouts"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusMacAddress"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusDownChannelIfIndex"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusUpChannelIfIndex"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusRxPower"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusTimingOffset"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusEqualizationData"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusValue"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusUnerroreds"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusCorrecteds"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusUncorrectables"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusSignalNoise"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusMicroreflections"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusExtUnerroreds"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusExtCorrecteds"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusExtUncorrectables"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusDocsisRegMode"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusModulationType"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusInetAddressType"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusInetAddress"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusValueLastUpdate"),
        ("DOCS-IF-MIB", "docsIfCmtsCmStatusHighResolutionTimingOffset"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceAdminStatus"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceQosProfile"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceCreateTime"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceInOctets"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceInPackets"),
        ("DOCS-IF-MIB", "docsIfCmtsServiceNewCmStatusIndex"),
        ("DOCS-IF-MIB", "docsIfCmtsModType"),
        ("DOCS-IF-MIB", "docsIfCmtsModControl"),
        ("DOCS-IF-MIB", "docsIfCmtsModPreambleLen"),
        ("DOCS-IF-MIB", "docsIfCmtsModDifferentialEncoding"),
        ("DOCS-IF-MIB", "docsIfCmtsModFECErrorCorrection"),
        ("DOCS-IF-MIB", "docsIfCmtsModFECCodewordLength"),
        ("DOCS-IF-MIB", "docsIfCmtsModScramblerSeed"),
        ("DOCS-IF-MIB", "docsIfCmtsModMaxBurstSize"),
        ("DOCS-IF-MIB", "docsIfCmtsModGuardTimeSize"),
        ("DOCS-IF-MIB", "docsIfCmtsModLastCodewordShortened"),
        ("DOCS-IF-MIB", "docsIfCmtsModScrambler"),
        ("DOCS-IF-MIB", "docsIfCmtsModByteInterleaverDepth"),
        ("DOCS-IF-MIB", "docsIfCmtsModByteInterleaverBlockSize"),
        ("DOCS-IF-MIB", "docsIfCmtsModPreambleType"),
        ("DOCS-IF-MIB", "docsIfCmtsModTcmErrorCorrectionOn"),
        ("DOCS-IF-MIB", "docsIfCmtsModScdmaInterleaverStepSize"),
        ("DOCS-IF-MIB", "docsIfCmtsModScdmaSpreaderEnable"),
        ("DOCS-IF-MIB", "docsIfCmtsModScdmaSubframeCodes"),
        ("DOCS-IF-MIB", "docsIfCmtsModChannelType"),
        ("DOCS-IF-MIB", "docsIfCmtsModStorageType"),
        ("DOCS-IF-MIB", "docsIfCmtsQosProfilePermissions"),
        ("DOCS-IF-MIB", "docsIfCmtsCmPtr"),
        ("DOCS-IF-MIB", "docsIfCmtsChannelUtilizationInterval"),
        ("DOCS-IF-MIB", "docsIfCmtsChannelUtUtilization"),
        ("DOCS-IF-MIB", "docsIfCmtsDownChnlCtrId"),
        ("DOCS-IF-MIB", "docsIfCmtsDownChnlCtrTotalBytes"),
        ("DOCS-IF-MIB", "docsIfCmtsDownChnlCtrUsedBytes"),
        ("DOCS-IF-MIB", "docsIfCmtsDownChnlCtrExtTotalBytes"),
        ("DOCS-IF-MIB", "docsIfCmtsDownChnlCtrExtUsedBytes"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrId"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrTotalMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrUcastGrantedMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrTotalCntnMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrUsedCntnMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtTotalMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtUcastGrantedMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtTotalCntnMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtUsedCntnMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrCollCntnMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrTotalCntnReqMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrUsedCntnReqMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrCollCntnReqMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrTotalCntnReqDataMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrUsedCntnReqDataMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrCollCntnReqDataMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrTotalCntnInitMaintMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrUsedCntnInitMaintMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrCollCntnInitMaintMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtCollCntnMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtTotalCntnReqMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtUsedCntnReqMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtCollCntnReqMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtCollCntnReqDataMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots"),
        ("DOCS-IF-MIB", "docsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots"),
        ("DOCS-IF-MIB", "docsIfDownChannelStorageType"),
        ("DOCS-IF-MIB", "docsIfQosProfStorageType"))
)
if mibBuilder.loadTexts:
    docsIfCmtsGroupV2.setStatus("current")
if mibBuilder.loadTexts:
    docsIfCmtsGroupV2.setDescription("Group of objects implemented in Cable Modem Termination Systems.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsIfBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 1, 1)
)
docsIfBasicCompliance.setObjects(
      *(("DOCS-IF-MIB", "docsIfBasicGroup"),
        ("DOCS-IF-MIB", "docsIfCmGroup"),
        ("DOCS-IF-MIB", "docsIfCmtsGroup"))
)
if mibBuilder.loadTexts:
    docsIfBasicCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    docsIfBasicCompliance.setDescription("The compliance statement for devices that implement DOCSIS 1.x compliant Radio Frequency Interfaces.")

docsIfBasicComplianceV2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 127, 3, 1, 2)
)
docsIfBasicComplianceV2.setObjects(
      *(("DOCS-IF-MIB", "docsIfBasicGroupV2"),
        ("DOCS-IF-MIB", "docsIfCmGroupV2"),
        ("DOCS-IF-MIB", "docsIfCmtsGroupV2"))
)
if mibBuilder.loadTexts:
    docsIfBasicComplianceV2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsIfBasicComplianceV2.setDescription("The compliance statement for devices that implement DOCSIS 2.0 Radio Frequency Interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-IF-MIB",
    **{"TenthdBmV": TenthdBmV,
       "TenthdB": TenthdB,
       "DocsisVersion": DocsisVersion,
       "DocsisQosVersion": DocsisQosVersion,
       "DocsisUpstreamType": DocsisUpstreamType,
       "DocsEqualizerData": DocsEqualizerData,
       "docsIfMib": docsIfMib,
       "docsIfMibObjects": docsIfMibObjects,
       "docsIfBaseObjects": docsIfBaseObjects,
       "docsIfDownstreamChannelTable": docsIfDownstreamChannelTable,
       "docsIfDownstreamChannelEntry": docsIfDownstreamChannelEntry,
       "docsIfDownChannelId": docsIfDownChannelId,
       "docsIfDownChannelFrequency": docsIfDownChannelFrequency,
       "docsIfDownChannelWidth": docsIfDownChannelWidth,
       "docsIfDownChannelModulation": docsIfDownChannelModulation,
       "docsIfDownChannelInterleave": docsIfDownChannelInterleave,
       "docsIfDownChannelPower": docsIfDownChannelPower,
       "docsIfDownChannelAnnex": docsIfDownChannelAnnex,
       "docsIfDownChannelStorageType": docsIfDownChannelStorageType,
       "docsIfUpstreamChannelTable": docsIfUpstreamChannelTable,
       "docsIfUpstreamChannelEntry": docsIfUpstreamChannelEntry,
       "docsIfUpChannelId": docsIfUpChannelId,
       "docsIfUpChannelFrequency": docsIfUpChannelFrequency,
       "docsIfUpChannelWidth": docsIfUpChannelWidth,
       "docsIfUpChannelModulationProfile": docsIfUpChannelModulationProfile,
       "docsIfUpChannelSlotSize": docsIfUpChannelSlotSize,
       "docsIfUpChannelTxTimingOffset": docsIfUpChannelTxTimingOffset,
       "docsIfUpChannelRangingBackoffStart": docsIfUpChannelRangingBackoffStart,
       "docsIfUpChannelRangingBackoffEnd": docsIfUpChannelRangingBackoffEnd,
       "docsIfUpChannelTxBackoffStart": docsIfUpChannelTxBackoffStart,
       "docsIfUpChannelTxBackoffEnd": docsIfUpChannelTxBackoffEnd,
       "docsIfUpChannelScdmaActiveCodes": docsIfUpChannelScdmaActiveCodes,
       "docsIfUpChannelScdmaCodesPerSlot": docsIfUpChannelScdmaCodesPerSlot,
       "docsIfUpChannelScdmaFrameSize": docsIfUpChannelScdmaFrameSize,
       "docsIfUpChannelScdmaHoppingSeed": docsIfUpChannelScdmaHoppingSeed,
       "docsIfUpChannelType": docsIfUpChannelType,
       "docsIfUpChannelCloneFrom": docsIfUpChannelCloneFrom,
       "docsIfUpChannelUpdate": docsIfUpChannelUpdate,
       "docsIfUpChannelStatus": docsIfUpChannelStatus,
       "docsIfUpChannelPreEqEnable": docsIfUpChannelPreEqEnable,
       "docsIfQosProfileTable": docsIfQosProfileTable,
       "docsIfQosProfileEntry": docsIfQosProfileEntry,
       "docsIfQosProfIndex": docsIfQosProfIndex,
       "docsIfQosProfPriority": docsIfQosProfPriority,
       "docsIfQosProfMaxUpBandwidth": docsIfQosProfMaxUpBandwidth,
       "docsIfQosProfGuarUpBandwidth": docsIfQosProfGuarUpBandwidth,
       "docsIfQosProfMaxDownBandwidth": docsIfQosProfMaxDownBandwidth,
       "docsIfQosProfMaxTxBurst": docsIfQosProfMaxTxBurst,
       "docsIfQosProfBaselinePrivacy": docsIfQosProfBaselinePrivacy,
       "docsIfQosProfStatus": docsIfQosProfStatus,
       "docsIfQosProfMaxTransmitBurst": docsIfQosProfMaxTransmitBurst,
       "docsIfQosProfStorageType": docsIfQosProfStorageType,
       "docsIfSignalQualityTable": docsIfSignalQualityTable,
       "docsIfSignalQualityEntry": docsIfSignalQualityEntry,
       "docsIfSigQIncludesContention": docsIfSigQIncludesContention,
       "docsIfSigQUnerroreds": docsIfSigQUnerroreds,
       "docsIfSigQCorrecteds": docsIfSigQCorrecteds,
       "docsIfSigQUncorrectables": docsIfSigQUncorrectables,
       "docsIfSigQSignalNoise": docsIfSigQSignalNoise,
       "docsIfSigQMicroreflections": docsIfSigQMicroreflections,
       "docsIfSigQEqualizationData": docsIfSigQEqualizationData,
       "docsIfSigQExtUnerroreds": docsIfSigQExtUnerroreds,
       "docsIfSigQExtCorrecteds": docsIfSigQExtCorrecteds,
       "docsIfSigQExtUncorrectables": docsIfSigQExtUncorrectables,
       "docsIfDocsisBaseCapability": docsIfDocsisBaseCapability,
       "docsIfCmObjects": docsIfCmObjects,
       "docsIfCmMacTable": docsIfCmMacTable,
       "docsIfCmMacEntry": docsIfCmMacEntry,
       "docsIfCmCmtsAddress": docsIfCmCmtsAddress,
       "docsIfCmCapabilities": docsIfCmCapabilities,
       "docsIfCmRangingRespTimeout": docsIfCmRangingRespTimeout,
       "docsIfCmRangingTimeout": docsIfCmRangingTimeout,
       "docsIfCmStatusTable": docsIfCmStatusTable,
       "docsIfCmStatusEntry": docsIfCmStatusEntry,
       "docsIfCmStatusValue": docsIfCmStatusValue,
       "docsIfCmStatusCode": docsIfCmStatusCode,
       "docsIfCmStatusTxPower": docsIfCmStatusTxPower,
       "docsIfCmStatusResets": docsIfCmStatusResets,
       "docsIfCmStatusLostSyncs": docsIfCmStatusLostSyncs,
       "docsIfCmStatusInvalidMaps": docsIfCmStatusInvalidMaps,
       "docsIfCmStatusInvalidUcds": docsIfCmStatusInvalidUcds,
       "docsIfCmStatusInvalidRangingResponses": docsIfCmStatusInvalidRangingResponses,
       "docsIfCmStatusInvalidRegistrationResponses": docsIfCmStatusInvalidRegistrationResponses,
       "docsIfCmStatusT1Timeouts": docsIfCmStatusT1Timeouts,
       "docsIfCmStatusT2Timeouts": docsIfCmStatusT2Timeouts,
       "docsIfCmStatusT3Timeouts": docsIfCmStatusT3Timeouts,
       "docsIfCmStatusT4Timeouts": docsIfCmStatusT4Timeouts,
       "docsIfCmStatusRangingAborteds": docsIfCmStatusRangingAborteds,
       "docsIfCmStatusDocsisOperMode": docsIfCmStatusDocsisOperMode,
       "docsIfCmStatusModulationType": docsIfCmStatusModulationType,
       "docsIfCmStatusEqualizationData": docsIfCmStatusEqualizationData,
       "docsIfCmStatusUCCs": docsIfCmStatusUCCs,
       "docsIfCmStatusUCCFails": docsIfCmStatusUCCFails,
       "docsIfCmServiceTable": docsIfCmServiceTable,
       "docsIfCmServiceEntry": docsIfCmServiceEntry,
       "docsIfCmServiceId": docsIfCmServiceId,
       "docsIfCmServiceQosProfile": docsIfCmServiceQosProfile,
       "docsIfCmServiceTxSlotsImmed": docsIfCmServiceTxSlotsImmed,
       "docsIfCmServiceTxSlotsDed": docsIfCmServiceTxSlotsDed,
       "docsIfCmServiceTxRetries": docsIfCmServiceTxRetries,
       "docsIfCmServiceTxExceededs": docsIfCmServiceTxExceededs,
       "docsIfCmServiceRqRetries": docsIfCmServiceRqRetries,
       "docsIfCmServiceRqExceededs": docsIfCmServiceRqExceededs,
       "docsIfCmServiceExtTxSlotsImmed": docsIfCmServiceExtTxSlotsImmed,
       "docsIfCmServiceExtTxSlotsDed": docsIfCmServiceExtTxSlotsDed,
       "docsIfCmtsObjects": docsIfCmtsObjects,
       "docsIfCmtsMacTable": docsIfCmtsMacTable,
       "docsIfCmtsMacEntry": docsIfCmtsMacEntry,
       "docsIfCmtsCapabilities": docsIfCmtsCapabilities,
       "docsIfCmtsSyncInterval": docsIfCmtsSyncInterval,
       "docsIfCmtsUcdInterval": docsIfCmtsUcdInterval,
       "docsIfCmtsMaxServiceIds": docsIfCmtsMaxServiceIds,
       "docsIfCmtsInsertionInterval": docsIfCmtsInsertionInterval,
       "docsIfCmtsInvitedRangingAttempts": docsIfCmtsInvitedRangingAttempts,
       "docsIfCmtsInsertInterval": docsIfCmtsInsertInterval,
       "docsIfCmtsMacStorageType": docsIfCmtsMacStorageType,
       "docsIfCmtsStatusTable": docsIfCmtsStatusTable,
       "docsIfCmtsStatusEntry": docsIfCmtsStatusEntry,
       "docsIfCmtsStatusInvalidRangeReqs": docsIfCmtsStatusInvalidRangeReqs,
       "docsIfCmtsStatusRangingAborteds": docsIfCmtsStatusRangingAborteds,
       "docsIfCmtsStatusInvalidRegReqs": docsIfCmtsStatusInvalidRegReqs,
       "docsIfCmtsStatusFailedRegReqs": docsIfCmtsStatusFailedRegReqs,
       "docsIfCmtsStatusInvalidDataReqs": docsIfCmtsStatusInvalidDataReqs,
       "docsIfCmtsStatusT5Timeouts": docsIfCmtsStatusT5Timeouts,
       "docsIfCmtsCmStatusTable": docsIfCmtsCmStatusTable,
       "docsIfCmtsCmStatusEntry": docsIfCmtsCmStatusEntry,
       "docsIfCmtsCmStatusIndex": docsIfCmtsCmStatusIndex,
       "docsIfCmtsCmStatusMacAddress": docsIfCmtsCmStatusMacAddress,
       "docsIfCmtsCmStatusIpAddress": docsIfCmtsCmStatusIpAddress,
       "docsIfCmtsCmStatusDownChannelIfIndex": docsIfCmtsCmStatusDownChannelIfIndex,
       "docsIfCmtsCmStatusUpChannelIfIndex": docsIfCmtsCmStatusUpChannelIfIndex,
       "docsIfCmtsCmStatusRxPower": docsIfCmtsCmStatusRxPower,
       "docsIfCmtsCmStatusTimingOffset": docsIfCmtsCmStatusTimingOffset,
       "docsIfCmtsCmStatusEqualizationData": docsIfCmtsCmStatusEqualizationData,
       "docsIfCmtsCmStatusValue": docsIfCmtsCmStatusValue,
       "docsIfCmtsCmStatusUnerroreds": docsIfCmtsCmStatusUnerroreds,
       "docsIfCmtsCmStatusCorrecteds": docsIfCmtsCmStatusCorrecteds,
       "docsIfCmtsCmStatusUncorrectables": docsIfCmtsCmStatusUncorrectables,
       "docsIfCmtsCmStatusSignalNoise": docsIfCmtsCmStatusSignalNoise,
       "docsIfCmtsCmStatusMicroreflections": docsIfCmtsCmStatusMicroreflections,
       "docsIfCmtsCmStatusExtUnerroreds": docsIfCmtsCmStatusExtUnerroreds,
       "docsIfCmtsCmStatusExtCorrecteds": docsIfCmtsCmStatusExtCorrecteds,
       "docsIfCmtsCmStatusExtUncorrectables": docsIfCmtsCmStatusExtUncorrectables,
       "docsIfCmtsCmStatusDocsisRegMode": docsIfCmtsCmStatusDocsisRegMode,
       "docsIfCmtsCmStatusModulationType": docsIfCmtsCmStatusModulationType,
       "docsIfCmtsCmStatusInetAddressType": docsIfCmtsCmStatusInetAddressType,
       "docsIfCmtsCmStatusInetAddress": docsIfCmtsCmStatusInetAddress,
       "docsIfCmtsCmStatusValueLastUpdate": docsIfCmtsCmStatusValueLastUpdate,
       "docsIfCmtsCmStatusHighResolutionTimingOffset": docsIfCmtsCmStatusHighResolutionTimingOffset,
       "docsIfCmtsServiceTable": docsIfCmtsServiceTable,
       "docsIfCmtsServiceEntry": docsIfCmtsServiceEntry,
       "docsIfCmtsServiceId": docsIfCmtsServiceId,
       "docsIfCmtsServiceCmStatusIndex": docsIfCmtsServiceCmStatusIndex,
       "docsIfCmtsServiceAdminStatus": docsIfCmtsServiceAdminStatus,
       "docsIfCmtsServiceQosProfile": docsIfCmtsServiceQosProfile,
       "docsIfCmtsServiceCreateTime": docsIfCmtsServiceCreateTime,
       "docsIfCmtsServiceInOctets": docsIfCmtsServiceInOctets,
       "docsIfCmtsServiceInPackets": docsIfCmtsServiceInPackets,
       "docsIfCmtsServiceNewCmStatusIndex": docsIfCmtsServiceNewCmStatusIndex,
       "docsIfCmtsModulationTable": docsIfCmtsModulationTable,
       "docsIfCmtsModulationEntry": docsIfCmtsModulationEntry,
       "docsIfCmtsModIndex": docsIfCmtsModIndex,
       "docsIfCmtsModIntervalUsageCode": docsIfCmtsModIntervalUsageCode,
       "docsIfCmtsModControl": docsIfCmtsModControl,
       "docsIfCmtsModType": docsIfCmtsModType,
       "docsIfCmtsModPreambleLen": docsIfCmtsModPreambleLen,
       "docsIfCmtsModDifferentialEncoding": docsIfCmtsModDifferentialEncoding,
       "docsIfCmtsModFECErrorCorrection": docsIfCmtsModFECErrorCorrection,
       "docsIfCmtsModFECCodewordLength": docsIfCmtsModFECCodewordLength,
       "docsIfCmtsModScramblerSeed": docsIfCmtsModScramblerSeed,
       "docsIfCmtsModMaxBurstSize": docsIfCmtsModMaxBurstSize,
       "docsIfCmtsModGuardTimeSize": docsIfCmtsModGuardTimeSize,
       "docsIfCmtsModLastCodewordShortened": docsIfCmtsModLastCodewordShortened,
       "docsIfCmtsModScrambler": docsIfCmtsModScrambler,
       "docsIfCmtsModByteInterleaverDepth": docsIfCmtsModByteInterleaverDepth,
       "docsIfCmtsModByteInterleaverBlockSize": docsIfCmtsModByteInterleaverBlockSize,
       "docsIfCmtsModPreambleType": docsIfCmtsModPreambleType,
       "docsIfCmtsModTcmErrorCorrectionOn": docsIfCmtsModTcmErrorCorrectionOn,
       "docsIfCmtsModScdmaInterleaverStepSize": docsIfCmtsModScdmaInterleaverStepSize,
       "docsIfCmtsModScdmaSpreaderEnable": docsIfCmtsModScdmaSpreaderEnable,
       "docsIfCmtsModScdmaSubframeCodes": docsIfCmtsModScdmaSubframeCodes,
       "docsIfCmtsModChannelType": docsIfCmtsModChannelType,
       "docsIfCmtsModStorageType": docsIfCmtsModStorageType,
       "docsIfCmtsQosProfilePermissions": docsIfCmtsQosProfilePermissions,
       "docsIfCmtsMacToCmTable": docsIfCmtsMacToCmTable,
       "docsIfCmtsMacToCmEntry": docsIfCmtsMacToCmEntry,
       "docsIfCmtsCmMac": docsIfCmtsCmMac,
       "docsIfCmtsCmPtr": docsIfCmtsCmPtr,
       "docsIfCmtsChannelUtilizationInterval": docsIfCmtsChannelUtilizationInterval,
       "docsIfCmtsChannelUtilizationTable": docsIfCmtsChannelUtilizationTable,
       "docsIfCmtsChannelUtilizationEntry": docsIfCmtsChannelUtilizationEntry,
       "docsIfCmtsChannelUtIfType": docsIfCmtsChannelUtIfType,
       "docsIfCmtsChannelUtId": docsIfCmtsChannelUtId,
       "docsIfCmtsChannelUtUtilization": docsIfCmtsChannelUtUtilization,
       "docsIfCmtsDownChannelCounterTable": docsIfCmtsDownChannelCounterTable,
       "docsIfCmtsDownChannelCounterEntry": docsIfCmtsDownChannelCounterEntry,
       "docsIfCmtsDownChnlCtrId": docsIfCmtsDownChnlCtrId,
       "docsIfCmtsDownChnlCtrTotalBytes": docsIfCmtsDownChnlCtrTotalBytes,
       "docsIfCmtsDownChnlCtrUsedBytes": docsIfCmtsDownChnlCtrUsedBytes,
       "docsIfCmtsDownChnlCtrExtTotalBytes": docsIfCmtsDownChnlCtrExtTotalBytes,
       "docsIfCmtsDownChnlCtrExtUsedBytes": docsIfCmtsDownChnlCtrExtUsedBytes,
       "docsIfCmtsUpChannelCounterTable": docsIfCmtsUpChannelCounterTable,
       "docsIfCmtsUpChannelCounterEntry": docsIfCmtsUpChannelCounterEntry,
       "docsIfCmtsUpChnlCtrId": docsIfCmtsUpChnlCtrId,
       "docsIfCmtsUpChnlCtrTotalMslots": docsIfCmtsUpChnlCtrTotalMslots,
       "docsIfCmtsUpChnlCtrUcastGrantedMslots": docsIfCmtsUpChnlCtrUcastGrantedMslots,
       "docsIfCmtsUpChnlCtrTotalCntnMslots": docsIfCmtsUpChnlCtrTotalCntnMslots,
       "docsIfCmtsUpChnlCtrUsedCntnMslots": docsIfCmtsUpChnlCtrUsedCntnMslots,
       "docsIfCmtsUpChnlCtrExtTotalMslots": docsIfCmtsUpChnlCtrExtTotalMslots,
       "docsIfCmtsUpChnlCtrExtUcastGrantedMslots": docsIfCmtsUpChnlCtrExtUcastGrantedMslots,
       "docsIfCmtsUpChnlCtrExtTotalCntnMslots": docsIfCmtsUpChnlCtrExtTotalCntnMslots,
       "docsIfCmtsUpChnlCtrExtUsedCntnMslots": docsIfCmtsUpChnlCtrExtUsedCntnMslots,
       "docsIfCmtsUpChnlCtrCollCntnMslots": docsIfCmtsUpChnlCtrCollCntnMslots,
       "docsIfCmtsUpChnlCtrTotalCntnReqMslots": docsIfCmtsUpChnlCtrTotalCntnReqMslots,
       "docsIfCmtsUpChnlCtrUsedCntnReqMslots": docsIfCmtsUpChnlCtrUsedCntnReqMslots,
       "docsIfCmtsUpChnlCtrCollCntnReqMslots": docsIfCmtsUpChnlCtrCollCntnReqMslots,
       "docsIfCmtsUpChnlCtrTotalCntnReqDataMslots": docsIfCmtsUpChnlCtrTotalCntnReqDataMslots,
       "docsIfCmtsUpChnlCtrUsedCntnReqDataMslots": docsIfCmtsUpChnlCtrUsedCntnReqDataMslots,
       "docsIfCmtsUpChnlCtrCollCntnReqDataMslots": docsIfCmtsUpChnlCtrCollCntnReqDataMslots,
       "docsIfCmtsUpChnlCtrTotalCntnInitMaintMslots": docsIfCmtsUpChnlCtrTotalCntnInitMaintMslots,
       "docsIfCmtsUpChnlCtrUsedCntnInitMaintMslots": docsIfCmtsUpChnlCtrUsedCntnInitMaintMslots,
       "docsIfCmtsUpChnlCtrCollCntnInitMaintMslots": docsIfCmtsUpChnlCtrCollCntnInitMaintMslots,
       "docsIfCmtsUpChnlCtrExtCollCntnMslots": docsIfCmtsUpChnlCtrExtCollCntnMslots,
       "docsIfCmtsUpChnlCtrExtTotalCntnReqMslots": docsIfCmtsUpChnlCtrExtTotalCntnReqMslots,
       "docsIfCmtsUpChnlCtrExtUsedCntnReqMslots": docsIfCmtsUpChnlCtrExtUsedCntnReqMslots,
       "docsIfCmtsUpChnlCtrExtCollCntnReqMslots": docsIfCmtsUpChnlCtrExtCollCntnReqMslots,
       "docsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots": docsIfCmtsUpChnlCtrExtTotalCntnReqDataMslots,
       "docsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots": docsIfCmtsUpChnlCtrExtUsedCntnReqDataMslots,
       "docsIfCmtsUpChnlCtrExtCollCntnReqDataMslots": docsIfCmtsUpChnlCtrExtCollCntnReqDataMslots,
       "docsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots": docsIfCmtsUpChnlCtrExtTotalCntnInitMaintMslots,
       "docsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots": docsIfCmtsUpChnlCtrExtUsedCntnInitMaintMslots,
       "docsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots": docsIfCmtsUpChnlCtrExtCollCntnInitMaintMslots,
       "docsIfNotification": docsIfNotification,
       "docsIfConformance": docsIfConformance,
       "docsIfCompliances": docsIfCompliances,
       "docsIfBasicCompliance": docsIfBasicCompliance,
       "docsIfBasicComplianceV2": docsIfBasicComplianceV2,
       "docsIfGroups": docsIfGroups,
       "docsIfBasicGroup": docsIfBasicGroup,
       "docsIfCmGroup": docsIfCmGroup,
       "docsIfCmtsGroup": docsIfCmtsGroup,
       "docsIfObsoleteGroup": docsIfObsoleteGroup,
       "docsIfBasicGroupV2": docsIfBasicGroupV2,
       "docsIfCmGroupV2": docsIfCmGroupV2,
       "docsIfCmtsGroupV2": docsIfCmtsGroupV2}
)
