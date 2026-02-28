# SNMP MIB module (CISCO-ADSL-DMT-LINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ADSL-DMT-LINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:22 2026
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

(adslLineAlarmConfProfileName,
 adslLineConfProfileName) = mibBuilder.importSymbols(
    "ADSL-LINE-MIB",
    "adslLineAlarmConfProfileName",
    "adslLineConfProfileName")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(Unsigned32,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "Unsigned32")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoAdslDmtLineMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 130)
)
if mibBuilder.loadTexts:
    ciscoAdslDmtLineMIB.setRevisions(
        ("2001-05-17 16:00",
         "2000-08-22 00:00",
         "2000-05-19 00:00",
         "1999-03-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAdslDmtLineMIB.setLastUpdated("200105171600Z")
if mibBuilder.loadTexts:
    ciscoAdslDmtLineMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAdslDmtLineMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dslam@cisco.com")
if mibBuilder.loadTexts:
    ciscoAdslDmtLineMIB.setDescription("This MIB module serves as an enterprise-specific extension of the ADSL-LINE-MIB. The structure of this MIB module shadows the structure of the ADSL-LINE-MIB, table for table. The tables defined by this MIB module contain managed objects that meet the following criteria: 1) A managed object represents an attribute or characteristic specific to DMT (Digital Multi-Tone) modems. 2) The ADSL-DMT-LINE-MIB does not already contain a managed object representing the same information as a managed object. Observe that entries contained by the tables in this MIB module do not augment the corresponding entries in the ADSL-LINE-MIB, as every modem represented by the ADSL-LINE-MIB is not necessarily a DMT modem. Also observe that entries contained by the tables in this MIB module do not augment the corresponding entries in the ADSL-DMT-LINE-MIB, as this assumes that the ADSL-DMT-LINE-MIB defines tables that correspond to every table defined by the ADSL-LINE-MIB. At this time, this assumption does not hold true. *** DEFINITIONS *** AGGREGATE DATA RATE Data rate transmitted by an ADSL system in any one direction. This includes both net data rates and overhead used by the system, including: - EOC - AOC (ADSL Overhead Control channel) - CRC (Cyclic Redundancy Check) check bytes - fixed indicator bits for OAM (Operatings, Administration, and Maintenance) - synchronization control bytes - capacity for bearer channel synchronization control BEARER CHANNEL A user data stream of a specific data rate that is transported transparently by an ADSL system over one of the simplex channels (i.e., AS0, AS1, AS2, or AS3) or one of the duplex channels (i.e., LS0, LS1, or LS2). BIN DMT line coding divides the frequency spectrum above the voice band of a line (i.e., 0-4 kHz) into 255 sub-carriers, each supporting 4.3125 kHz of bandwidth. A 'bin' refers to a single sub-carrier. DATA SYMBOL RATE The average symbol rate (after allowing for the overhead of the sync symbol) at which symbols carrying data are transmitted; that is, 4000 symbols/second. DOWNSTREAM The flow of data in the direction from the ATU-C to ATU-R. LINE RATE The total data rate supported by a line; that is, (sum of b(i) for all i) * 4 kbps. MARGIN (also referred to as 'SNR margin') The difference between the SNR of the received signal and the SNR required to provide a BER of 10E-7. NET DATA RATE The data rate that is available for user data in any one direction; for the downstream direction this is the sum of the simplex and duplex bearer channel rates. SPLITTER Filters that separate the high frequency signals (ADSL) from the voice band signals; (frequently called POTS splitters even though the voice band signals may comprise more than just POTS). SYMBOL The number of bits the transmitter is capable of multiplexing and modulating over all the bins in a single signalling interval. SYMBOL RATE The rate at which all symbols, including the sync symbol, are transmitted; that is, (69/68) * 4000 symbols/sec; contrasted with the data symbol rate. TOTAL DATA RATE The aggregate data rate (q.v.) plus Reed-Solomon FEC overhead. UPSTREAM The flow of data in the direction from the ATU-R to ATU-C. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** ADSL - Asymmetric Digital Subscriber Line. ATM - Asynchronous Transfer Mode. ATU-C - ADSL Transceiver Unit, Central Office end. ATU-R - ADSL Transceiver Unit, Remote terminal end. b(i) - the number of bits (i.e., constellation size) modulated on bin i. BER - Bit Error Ratio. DMT - Discrete MultiTone. DSL - Digital Subscriber Line. EOC - Embedded Operations Channel. FEC - Forward Error Correction. SNR - Signal-to-Noise Ratio. STM - Synchronous Transfer Mode.")


# Types definitions


# TEXTUAL-CONVENTIONS



class DmtOverheadFraming(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("structure0", 0),
          ("structure1", 1),
          ("structure2", 2),
          ("structure3", 3))
    )

    if mibBuilder.loadTexts:
        description = "There exist two types of ADSL framing: full overhead and reduced overhead. Furthermore, there exist two versions of full overhead and two versions of reduced overhead. The table below defines the four resulting framing structures: 'structure0' Full overhead framing with asynchronous bit-to-modem timing (enabled synchronization control mechanism). 'structure1' Full overhead framing with synchronous bit-to-modem timing (disabled synchronization control mechanism). 'structure2' Reduced overhead framing with separate fast and sync bytes in fast and interleaved latency buffers respectively (64 kbps framing overhead). 'structure3' Reduced overhead framing with merged fast and sync byte, using either the fast or interleaved latency buffer (32 kbps framing overhead). During the training sequence, the ATU-C shall indicate the highest framing structure number that it supports. It is implied that if the ATU-C indicates it supports framing structure k, it also supports all framing structures 0 to k-1. If during the training sequence the ATU-R indicates a lower framing structure than that specified by the ATU-C, the ATU-C shall fall back to the framing structure number indicated by the ATU-R. Management requirements drive the determination of overhead, full or reduced. Full overhead provides more bandwidth to the EOC channel, thereby enabling higher polling rates. However, reduced overhead provides enough bandwidth to satisfy typical applications. If an ADSL line is supporting an ATM link, then a structure must be chosen that disables synchronization control. If an ADSL line is supporting an STM link, and the ADSL line interface has a clock tightly coupled to the stratum clock, then synchronization control is not necessary. If an ADSL line is supporting an STM link, and the ADSL line interface is driven by a clock that has no relationship with the stratum clock, then a struture that enables synchronization control is necessary."
    if mibBuilder.loadTexts:
        reference = "ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces."


class DmtFecSize(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(2, 2),
        ValueRangeConstraint(4, 4),
        ValueRangeConstraint(6, 6),
        ValueRangeConstraint(8, 8),
        ValueRangeConstraint(10, 10),
        ValueRangeConstraint(12, 12),
        ValueRangeConstraint(14, 14),
        ValueRangeConstraint(16, 16),
    )

    if mibBuilder.loadTexts:
        description = "One of the three parameters that affects FEC operation; the number of FEC redundancy bytes per Reed-Solomon codeword. The codeword size also affects FEC operation. The interleave depth also affects FEC operation on an interleaved channel (see the ADSL-LINE-MIB, specifically adslAtucChanConfMaxInterleaveDelay and adslAturChanConfMaxInterleaveDelay)."
    if mibBuilder.loadTexts:
        reference = "ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces. draft-ietf-adslmib-adsllinemib-04, Definitions of Managed Objects for ADSL Lines."


class DmtCodewordSize(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(1, 1),
        ValueRangeConstraint(2, 2),
        ValueRangeConstraint(4, 4),
        ValueRangeConstraint(8, 8),
        ValueRangeConstraint(16, 16),
    )

    if mibBuilder.loadTexts:
        description = "One of the three parameters that affects FEC operation; the number of ADSL symbols per FEC codeword. The FEC size also affects FEC operation. The interleave depth also affects FEC operation on an interleaved channel (see the ADSL-LINE-MIB, specifically adslAtucChanConfMaxInterleaveDelay and adslAturChanConfMaxInterleaveDelay). The following constraints apply: - This value is always '1' when performing the FEC operation on a fast buffer. - When performing the FEC operation on an interleaved buffer, the specification does not require a codeword size greater than '1' when the interleave depth is set to '1'. - if DmtCodeWordSize is positive, it represents the actual number of symbols per codeword. If DmtCodeWordSize is negative, it represents the exponent value in a power of 2. For example, if DmtCodeWordSize is equal to -1, then the number of symbols per codeword would be equal to 2^^-1 = 1/2."
    if mibBuilder.loadTexts:
        reference = "ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces. RFC 2662 - Definitions of Managed Objects for the ADSL Lines. G. Bathrick,. Ly. August 1999. "


# MIB Managed Objects in the order of their OIDs

_CiscoAdslDmtLineMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAdslDmtLineMIBObjects = _CiscoAdslDmtLineMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1)
)
_CAdslDmtLineTable_Object = MibTable
cAdslDmtLineTable = _CAdslDmtLineTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 1)
)
if mibBuilder.loadTexts:
    cAdslDmtLineTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineTable.setDescription("This table extends the adslLineTable and contains enterprise- specific common attributes describing both ends of ADSL lines supported by the system.")
_CAdslDmtLineEntry_Object = MibTableRow
cAdslDmtLineEntry = _CAdslDmtLineEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 1, 1)
)
cAdslDmtLineEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cAdslDmtLineEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineEntry.setDescription("A set of enterprise-specific common attributes describing both ends of an ADSL line supported by the system. There exists an entry for each ifEntry with an ifType of adsl(94).")
_CAdslDmtLineOverheadFraming_Type = DmtOverheadFraming
_CAdslDmtLineOverheadFraming_Object = MibTableColumn
cAdslDmtLineOverheadFraming = _CAdslDmtLineOverheadFraming_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 1, 1, 1),
    _CAdslDmtLineOverheadFraming_Type()
)
cAdslDmtLineOverheadFraming.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslDmtLineOverheadFraming.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineOverheadFraming.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslDmtLineOverheadFraming.setDescription("This object represents the negotiated overhead framing structure being used by the ATU-C and ATU-R.")
_CAdslAtucDmtPhysTable_Object = MibTable
cAdslAtucDmtPhysTable = _CAdslAtucDmtPhysTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 2)
)
if mibBuilder.loadTexts:
    cAdslAtucDmtPhysTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtPhysTable.setDescription("This table extends the adslAtucPhysTable and contains enterprise-specific physical layer parameters for ATU-C class devices supported by the system.")
_CAdslAtucDmtPhysEntry_Object = MibTableRow
cAdslAtucDmtPhysEntry = _CAdslAtucDmtPhysEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 2, 1)
)
cAdslAtucDmtPhysEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cAdslAtucDmtPhysEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtPhysEntry.setDescription("A set of enterprise-specific physical-layer parameters for an ATU-C class device supported by the system. There exists an entry for each ifEntry with an ifType of adsl(94).")


class _CAdslAtucDmtState_Type(Integer32):
    """Custom type cAdslAtucDmtState based on Integer32"""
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
        *(("standard", 1),
          ("unknown", 2),
          ("downloading", 3),
          ("downloadFailed", 4),
          ("testing", 5))
    )


_CAdslAtucDmtState_Type.__name__ = "Integer32"
_CAdslAtucDmtState_Object = MibTableColumn
cAdslAtucDmtState = _CAdslAtucDmtState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 2, 1, 1),
    _CAdslAtucDmtState_Type()
)
cAdslAtucDmtState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucDmtState.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtState.setReference("ADSL Forum Technical Specification TR-014, DMT Line Code Specific MIB.")
if mibBuilder.loadTexts:
    cAdslAtucDmtState.setDescription("The value of this object specifies the enterprise-specific specific status of the ATU-C. If the value of adslAtucDMTState is not 'other', then the value of this object is 'standard'. If the value of adslAtucDMTState is 'other', and the ATU-C is in an unrecognized state, then the value of this object is 'unknown'. If the value of adslAtucDMTState is 'other', and the ATU-C is not in an unrecognized state, then the value of this object specifies the enterprise-specific state of the ATU-C.")
_CAdslAtucDmtChanTable_Object = MibTable
cAdslAtucDmtChanTable = _CAdslAtucDmtChanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 4)
)
if mibBuilder.loadTexts:
    cAdslAtucDmtChanTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanTable.setDescription("This table extends the adslAtucChanTable and contains enterprise-specific physical layer parameters for the ATU-C channels supported by the system.")
_CAdslAtucDmtChanEntry_Object = MibTableRow
cAdslAtucDmtChanEntry = _CAdslAtucDmtChanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 4, 1)
)
cAdslAtucDmtChanEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cAdslAtucDmtChanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanEntry.setDescription("A set of enterprise-specific physical-layer parameters for an ATU-C channel supported by the system. There exists an entry for each ifEntry with an ifType of adslInterleave(124) or adslFast(125).")
_CAdslAtucDmtChanFecSize_Type = DmtFecSize
_CAdslAtucDmtChanFecSize_Object = MibTableColumn
cAdslAtucDmtChanFecSize = _CAdslAtucDmtChanFecSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 4, 1, 1),
    _CAdslAtucDmtChanFecSize_Type()
)
cAdslAtucDmtChanFecSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanFecSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanFecSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanFecSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanFecSize.setDescription("This object specifies the number of FEC redundancy bytes the ATU-C appends to downstream on the corresponding channel. The ATU-C can fallback from the initial value specified for the corresponding channel (i.e., cAdslAtucDmtConfFastFecSize or cAdslAtucInterleaveFecSize) based on the aggregate data rate rate achieved during training.")
_CAdslAtucDmtChanCodewordSize_Type = DmtCodewordSize
_CAdslAtucDmtChanCodewordSize_Object = MibTableColumn
cAdslAtucDmtChanCodewordSize = _CAdslAtucDmtChanCodewordSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 4, 1, 2),
    _CAdslAtucDmtChanCodewordSize_Type()
)
cAdslAtucDmtChanCodewordSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanCodewordSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanCodewordSize.setUnits("symbols")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanCodewordSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanCodewordSize.setDescription("This object specifies the actual number of symbols per codeword being used by the ATU-C for downstream messages. The ATU-C and ATU-R negotiate this value during the training sequence. A value of 0 indicates the automatic mode.")
_CAdslAturDmtChanTable_Object = MibTable
cAdslAturDmtChanTable = _CAdslAturDmtChanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 5)
)
if mibBuilder.loadTexts:
    cAdslAturDmtChanTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtChanTable.setDescription("This table extends the adslAturChanTable and contains enterprise-specific physical layer parameters for the ATU-R channels supported by the system.")
_CAdslAturDmtChanEntry_Object = MibTableRow
cAdslAturDmtChanEntry = _CAdslAturDmtChanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 5, 1)
)
cAdslAturDmtChanEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cAdslAturDmtChanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtChanEntry.setDescription("A set of enterprise-specific physical-layer parameters for an ATU-R channel supported by the system. There exists an entry for each ifEntry with an ifType of adslInterleave(124) or adslFast(125).")
_CAdslAturDmtChanFecSize_Type = DmtFecSize
_CAdslAturDmtChanFecSize_Object = MibTableColumn
cAdslAturDmtChanFecSize = _CAdslAturDmtChanFecSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 5, 1, 1),
    _CAdslAturDmtChanFecSize_Type()
)
cAdslAturDmtChanFecSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAturDmtChanFecSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtChanFecSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cAdslAturDmtChanFecSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAturDmtChanFecSize.setDescription("This object specifies the number of FEC redundancy bytes the ATU-R appends to upstream on the corresponding channel. The ATU-C can fallback from the initial value specified for the corresponding channel (i.e., cAdslAturDmtConfFastFecSize or cAdslAturInterleaveFecSize) based on the aggregate data rate achieved during training.")
_CAdslAturDmtChanCodewordSize_Type = DmtCodewordSize
_CAdslAturDmtChanCodewordSize_Object = MibTableColumn
cAdslAturDmtChanCodewordSize = _CAdslAturDmtChanCodewordSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 5, 1, 2),
    _CAdslAturDmtChanCodewordSize_Type()
)
cAdslAturDmtChanCodewordSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAturDmtChanCodewordSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtChanCodewordSize.setUnits("symbols")
if mibBuilder.loadTexts:
    cAdslAturDmtChanCodewordSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAturDmtChanCodewordSize.setDescription("This object specifies the actual number of symbols per codeword being used by the ATU-R for upstream messages. The ATU-C and ATU-R negotiate this value during the training sequence.")
_CAdslDmtLineConfProfileTable_Object = MibTable
cAdslDmtLineConfProfileTable = _CAdslDmtLineConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14)
)
if mibBuilder.loadTexts:
    cAdslDmtLineConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineConfProfileTable.setDescription("This table extends the adslLineConfProfileTable and contains enterprise-specific ADSL DMT line configuration information.")
_CAdslDmtLineConfProfileEntry_Object = MibTableRow
cAdslDmtLineConfProfileEntry = _CAdslDmtLineConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1)
)
cAdslDmtLineConfProfileEntry.setIndexNames(
    (1, "ADSL-LINE-MIB", "adslLineConfProfileName"),
)
if mibBuilder.loadTexts:
    cAdslDmtLineConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineConfProfileEntry.setDescription("A configuration profile containing enterprise-specific ADSL DMT line configuration information.")


class _CAdslLineDmtConfOperatingMode_Type(Integer32):
    """Custom type cAdslLineDmtConfOperatingMode based on Integer32"""
    defaultValue = 1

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
        *(("automatic", 1),
          ("splitterless", 2),
          ("g992Dot1", 3),
          ("g992Dot2", 4),
          ("t1Dot413", 5))
    )


_CAdslLineDmtConfOperatingMode_Type.__name__ = "Integer32"
_CAdslLineDmtConfOperatingMode_Object = MibTableColumn
cAdslLineDmtConfOperatingMode = _CAdslLineDmtConfOperatingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 1),
    _CAdslLineDmtConfOperatingMode_Type()
)
cAdslLineDmtConfOperatingMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslLineDmtConfOperatingMode.setStatus("current")
if mibBuilder.loadTexts:
    cAdslLineDmtConfOperatingMode.setReference("ITU G.992.1, Asymmetric Digital Subscriber Line (ADSL) Transceiver. ITU G.992.2, Splitterless Asymmetric Digital Subscriber Line (ADSL) Transceiver. ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslLineDmtConfOperatingMode.setDescription("This object specifies the line operating mode being employed by the ADSL line. An ADSL line uses of one of two operating modes: - Automatic An ATU-C that employs this operating mode automatically detects the capabilities of the ATU-R and utilizes either a startup sequence specified by G.992.1, G.992.2, or T1.413-1998. This line operating mode is the default for an ADSL line. - Splitterless This operating mode should no longer be used. It is equivalent to the G.992.2 selection. Selecting this mode will automatically map to the G992.2 mode. It is appropriate in this case that both the ATU-C and ATU-R support 'heavy' capability but the ATU-C side wishes to force 'lite' operation. Selecting this mode will automatically convert to the G992.2 mode. - G992.1 This operating mode forces the used of the G994.1 startup sequence and compliance to G992.1 operation. - G992.2 This operating mode forces the use of the G994.1 startup sequence and compliance to G992.2 operation. It is appropriate in this case that both the ATU-C and ATU-R support 'heavy' capability but the ATU-C side wishes to force 'lite' operation. - T1.413 This operating mode forces the ATU-R to use the T1.413-1998 startup sequence.")


class _CAdslLineDmtConfTrainingMode_Type(Integer32):
    """Custom type cAdslLineDmtConfTrainingMode based on Integer32"""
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


_CAdslLineDmtConfTrainingMode_Type.__name__ = "Integer32"
_CAdslLineDmtConfTrainingMode_Object = MibTableColumn
cAdslLineDmtConfTrainingMode = _CAdslLineDmtConfTrainingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 2),
    _CAdslLineDmtConfTrainingMode_Type()
)
cAdslLineDmtConfTrainingMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslLineDmtConfTrainingMode.setStatus("current")
if mibBuilder.loadTexts:
    cAdslLineDmtConfTrainingMode.setReference("ITU G.992.1, Asymmetric Digital Subscriber Line (ADSL) Transceiver. ITU G.992.2, Splitterless Asymmetric Digital Subscriber Line (ADSL) Transceiver. ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslLineDmtConfTrainingMode.setDescription("This object specifies the mode employed by the ATU-C and ATU-R when training against each other. One of two training modes can be employed: - Standard An ATU-C initiates a training sequence using the method defined by G.992.1, G.992.2, or T1.413-1998. This training mode is the default for ADSL modems. - Fast An ATU-C initiates a vendor-specific training sequence that can possibly provide a shorter training sequence.")


class _CAdslAtucDmtConfFastFecSize_Type(DmtFecSize):
    """Custom type cAdslAtucDmtConfFastFecSize based on DmtFecSize"""
    defaultValue = 16


_CAdslAtucDmtConfFastFecSize_Type.__name__ = "DmtFecSize"
_CAdslAtucDmtConfFastFecSize_Object = MibTableColumn
cAdslAtucDmtConfFastFecSize = _CAdslAtucDmtConfFastFecSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 3),
    _CAdslAtucDmtConfFastFecSize_Type()
)
cAdslAtucDmtConfFastFecSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfFastFecSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfFastFecSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfFastFecSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfFastFecSize.setDescription("This object specifies the initial number of FEC redundancy bytes the ATU-C appends to downstream frames transmitted over the fast channel during the training sequence. The ATU-C can fallback from this value depending on the aggregate data rate achieved during training. It is desirable to choose a large FEC size, thereby increasing the chance of being able to correct errors in the data delivered by a frame. However, additional FEC redundancy bytes increases frame overhead, and thus frame latency.")


class _CAdslAtucDmtConfInterleaveFecSize_Type(DmtFecSize):
    """Custom type cAdslAtucDmtConfInterleaveFecSize based on DmtFecSize"""
    defaultValue = 16


_CAdslAtucDmtConfInterleaveFecSize_Type.__name__ = "DmtFecSize"
_CAdslAtucDmtConfInterleaveFecSize_Object = MibTableColumn
cAdslAtucDmtConfInterleaveFecSize = _CAdslAtucDmtConfInterleaveFecSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 4),
    _CAdslAtucDmtConfInterleaveFecSize_Type()
)
cAdslAtucDmtConfInterleaveFecSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfInterleaveFecSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfInterleaveFecSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfInterleaveFecSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfInterleaveFecSize.setDescription("This object specifies the initial number of FEC redundancy bytes the ATU-C appends to downstream frames transmitted over the interleaved channel during the training sequence. The ATU-C can fallback from this value depending on the aggregate data rate achieved during training. It is desirable to choose a large FEC size, thereby increasing the chance of being able to correct errors in the data delivered by a frame. However, additional FEC redundancy bytes increases frame overhead, and thus frame latency. The value of this object must be a integral multiple of the value of cAdslAtucDmtConfCodewordSize.")


class _CAdslAtucDmtConfCodewordSize_Type(DmtCodewordSize):
    """Custom type cAdslAtucDmtConfCodewordSize based on DmtCodewordSize"""
    defaultValue = 16


_CAdslAtucDmtConfCodewordSize_Type.__name__ = "DmtCodewordSize"
_CAdslAtucDmtConfCodewordSize_Object = MibTableColumn
cAdslAtucDmtConfCodewordSize = _CAdslAtucDmtConfCodewordSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 5),
    _CAdslAtucDmtConfCodewordSize_Type()
)
cAdslAtucDmtConfCodewordSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfCodewordSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfCodewordSize.setUnits("symbols")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfCodewordSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfCodewordSize.setDescription("This object specifies the number of symbols per codeword being used by the ATU-C for downstream messages on an interleaved channel during the training sequence. The ATU-C can fallback from this value based on the aggregate data rate achieved during training. It is desirable to choose a large codeword size to minimize overhead. However, increasing the codeword size increases the possibility of not being able to correct errors in the data delivered by a frame.")


class _CAdslAtucDmtConfOverheadFraming_Type(DmtOverheadFraming):
    """Custom type cAdslAtucDmtConfOverheadFraming based on DmtOverheadFraming"""
    defaultValue = 3


_CAdslAtucDmtConfOverheadFraming_Type.__name__ = "DmtOverheadFraming"
_CAdslAtucDmtConfOverheadFraming_Object = MibTableColumn
cAdslAtucDmtConfOverheadFraming = _CAdslAtucDmtConfOverheadFraming_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 6),
    _CAdslAtucDmtConfOverheadFraming_Type()
)
cAdslAtucDmtConfOverheadFraming.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfOverheadFraming.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfOverheadFraming.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfOverheadFraming.setDescription("This object specifies the overhead framing structure which the ATU-C will request when establishing a link with the ATU-R. The value of 'structure0' is not valid.")


class _CAdslAtucDmtConfBitSwapEnabled_Type(TruthValue):
    """Custom type cAdslAtucDmtConfBitSwapEnabled based on TruthValue"""
    defaultValue = 1


_CAdslAtucDmtConfBitSwapEnabled_Type.__name__ = "TruthValue"
_CAdslAtucDmtConfBitSwapEnabled_Object = MibTableColumn
cAdslAtucDmtConfBitSwapEnabled = _CAdslAtucDmtConfBitSwapEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 7),
    _CAdslAtucDmtConfBitSwapEnabled_Type()
)
cAdslAtucDmtConfBitSwapEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapEnabled.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces. RFC 2662 - Definitions of Managed Objects for the ADSL Lines. G. Bathrick,. Ly. August 1999. ")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapEnabled.setDescription("This object specifies whether the ATU-C performs bitswapping. Bitswapping attempts to maintain an acceptable margin for each bin; equalizing the margin across all bins through bit reallocation, thereby maximizing error performance. The ATU-C performs bitswapping by monitoring the margin measured for each bin by the transmitter: 1) If a bin's margin falls below 'target' and the difference, between the margin and 'target' exceeds 'thresh(f)', then the ATU-C marks the bin as a 'from' bin. 2) If a bin's margin exceeds 'target' and the difference between the margin and 'target' exceeds 'thresh(t)', then the ATU-C marks the bin as a 'to' bin. Where: 'target' = adslAtucConfTargetSnrMgn 'thresh(f)' = cAdslAtucDmtConfBitSwapFrom 'thresh(t)' = cAdslAtucDmtConfBitSwapTo The ATU-C attempts to equalize the margin across the bins by swapping bits out of bins marked 'from' into bins marked 'to'. When the ATU-C swaps a bit out of bin, it decreases its b(i). Thus, the bins constellation is smaller, which increases its margin. When the ATU-C swaps a bit into a bin, it increases its b(i). Thus, the bins constellation is larger, which decreases its margin. In addition, the ATU-R may optionally implement its own monitoring capability. The ATU-R uses this information to request the ATU-C to perform bitswapping. When this object is 'true', the ATU-C must be prepared to accept and properly handle bitswap requests from the ATU-R. While bitswapping has its obvious advantages, bitswapping can have undesirable side effects. It can introduce errors on lines prone to impulse noise. In this case, it may be desirable to disable bitswapping.")


class _CAdslAtucDmtConfBitSwapFrom_Type(Integer32):
    """Custom type cAdslAtucDmtConfBitSwapFrom based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 9),
    )


_CAdslAtucDmtConfBitSwapFrom_Type.__name__ = "Integer32"
_CAdslAtucDmtConfBitSwapFrom_Object = MibTableColumn
cAdslAtucDmtConfBitSwapFrom = _CAdslAtucDmtConfBitSwapFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 8),
    _CAdslAtucDmtConfBitSwapFrom_Type()
)
cAdslAtucDmtConfBitSwapFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapFrom.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapFrom.setUnits("dB")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapFrom.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces. RFC 2662 - Definitions of Managed Objects for the ADSL Lines. G. Bathrick,. Ly. August 1999. ")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapFrom.setDescription("Bitswapping attempts to maintain an acceptable margin for each bin; equalizing the margin across all bins through bit reallocation, thereby maximizing error performance. The ATU-C performs bitswapping by monitoring the margin measured for each bin by the transmitter. If a bin's margin falls below adslAtucConfTargetSnrMgn and the difference between the margin and adslAtucConfTargetSnrMgn exceeds the value of this object, then the ATU-C marks a bin as a 'from' bin. The ATU-C attempts to equalize the margin across the bins by swapping bits out of bins marked 'from' into bins marked 'to'. When the ATU-C swaps a bit out of bin, it decreases its b(i). Thus, the bins constellation is smaller. which increases its margin. When the ATU-C swaps a bit into a bin, it increases its b(i). Thus, the bins constellation is larger, which decreases its margin. If this value is too small, then the ATU-C may frequently toggle the bit allocation on bins, and if impulse noise is present, this can cause errors. If this value is too large, then the ATU-C may not identify an adequate number of bins that it can swap bits 'from', thereby decreasing the chances for the ATU-C to equalize the margin across all the bins. Unequalized margin across all the bins translates into poor error performance.")


class _CAdslAtucDmtConfBitSwapTo_Type(Integer32):
    """Custom type cAdslAtucDmtConfBitSwapTo based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 9),
    )


_CAdslAtucDmtConfBitSwapTo_Type.__name__ = "Integer32"
_CAdslAtucDmtConfBitSwapTo_Object = MibTableColumn
cAdslAtucDmtConfBitSwapTo = _CAdslAtucDmtConfBitSwapTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 9),
    _CAdslAtucDmtConfBitSwapTo_Type()
)
cAdslAtucDmtConfBitSwapTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapTo.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapTo.setUnits("dB")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapTo.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces. RFC 2662 - Definitions of Managed Objects for the ADSL Lines. G. Bathrick,. Ly. August 1999. ")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfBitSwapTo.setDescription("Bitswapping attempts to maintain an acceptable margin for each bin; equalizing the margin across all bins through bit reallocation, thereby maximizing error performance. The ATU-C performs bitswapping by monitoring the margin measured for each bin by the transmitter. If a bin's margin exceeds adslAtucConfTargetSnrMgn and the difference between the margin and adslAtucConfTargetSnrMgn exceeds the value of this object, then the ATU-C marks a bin as a 'to' bin. The ATU-C attempts to equalize the margin across the bins by swapping bits out of bins marked 'from' into bins marked 'to'. When the ATU-C swaps a bit out of bin, it decreases its b(i). Thus, the bins constellation is smaller. which increases its margin. When the ATU-C swaps a bit into a bin, it increases its b(i). Thus, the bins constellation is larger, which decreases its margin. If this value is too small, then the ATU-C may frequently toggle the bit allocation on bins, and if impulse noise is present, this can cause errors. If this value is too large, then the ATU-C may not identify an adequate number of bins that it can swap bits 'to', thereby decreasing the chances for the ATU-C to equalize the margin across all the bins. Unequalized margin across all the bins translates into poor error performance.")


class _CAdslAturDmtConfFastFecSize_Type(DmtFecSize):
    """Custom type cAdslAturDmtConfFastFecSize based on DmtFecSize"""
    defaultValue = 16


_CAdslAturDmtConfFastFecSize_Type.__name__ = "DmtFecSize"
_CAdslAturDmtConfFastFecSize_Object = MibTableColumn
cAdslAturDmtConfFastFecSize = _CAdslAturDmtConfFastFecSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 10),
    _CAdslAturDmtConfFastFecSize_Type()
)
cAdslAturDmtConfFastFecSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAturDmtConfFastFecSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtConfFastFecSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cAdslAturDmtConfFastFecSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAturDmtConfFastFecSize.setDescription("This object specifies the initial number of FEC redundancy bytes the ATU-R appends to upstream frames transmitted over the fast channel during the training sequence. The ATU-C can force the ATU-R to fallback from this value depending on the aggregate data rate achieved during training. It is desirable to choose a large FEC size, thereby increasing the chance of being able to correct errors in the data delivered by a frame. However, additional FEC redundancy bytes increases frame overhead, and thus frame latency.")


class _CAdslAturDmtConfInterleaveFecSize_Type(DmtFecSize):
    """Custom type cAdslAturDmtConfInterleaveFecSize based on DmtFecSize"""
    defaultValue = 16


_CAdslAturDmtConfInterleaveFecSize_Type.__name__ = "DmtFecSize"
_CAdslAturDmtConfInterleaveFecSize_Object = MibTableColumn
cAdslAturDmtConfInterleaveFecSize = _CAdslAturDmtConfInterleaveFecSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 11),
    _CAdslAturDmtConfInterleaveFecSize_Type()
)
cAdslAturDmtConfInterleaveFecSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAturDmtConfInterleaveFecSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtConfInterleaveFecSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cAdslAturDmtConfInterleaveFecSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAturDmtConfInterleaveFecSize.setDescription("This object specifies the initial number of FEC redundancy bytes the ATU-R appends to upstream frames transmitted over the interleaved channel during the training sequence. The ATU-C can force the ATU-R to fallback from this value depending on the aggregate data rate achieved during training. It is desirable to choose a large FEC size, thereby increasing the chance of being able to correct errors in the data delivered by a frame. However, additional FEC redundancy bytes increases frame overhead, and thus frame latency. The value of this object must be a integral multiple of the value of cAdslAturDmtConfCodewordSize.")


class _CAdslAturDmtConfCodewordSize_Type(DmtCodewordSize):
    """Custom type cAdslAturDmtConfCodewordSize based on DmtCodewordSize"""
    defaultValue = 16


_CAdslAturDmtConfCodewordSize_Type.__name__ = "DmtCodewordSize"
_CAdslAturDmtConfCodewordSize_Object = MibTableColumn
cAdslAturDmtConfCodewordSize = _CAdslAturDmtConfCodewordSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 12),
    _CAdslAturDmtConfCodewordSize_Type()
)
cAdslAturDmtConfCodewordSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAturDmtConfCodewordSize.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtConfCodewordSize.setUnits("symbols")
if mibBuilder.loadTexts:
    cAdslAturDmtConfCodewordSize.setReference("ANSI T1.413-1998 Issue 2, Network and Customer Installation Interfaces - Asymmetric Digital Subscriber Line (ADSL) Metallic Interfaces.")
if mibBuilder.loadTexts:
    cAdslAturDmtConfCodewordSize.setDescription("This object specifies the number of symbols per codeword being used by the ATU-R for upstream messages on an interleaved channel during the training sequence. The ATU-C can force the ATU-R to fallback from this value based on the aggregate data rate achieved during training. It is desirable to choose a large codeword size to minimize overhead. However, increasing the codeword size increases the possibility of not being able to correct errors in the data delivered by a frame.")


class _CAdslAtucDmtConfMinrateBlock_Type(TruthValue):
    """Custom type cAdslAtucDmtConfMinrateBlock based on TruthValue"""
    defaultValue = 2


_CAdslAtucDmtConfMinrateBlock_Type.__name__ = "TruthValue"
_CAdslAtucDmtConfMinrateBlock_Object = MibTableColumn
cAdslAtucDmtConfMinrateBlock = _CAdslAtucDmtConfMinrateBlock_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 13),
    _CAdslAtucDmtConfMinrateBlock_Type()
)
cAdslAtucDmtConfMinrateBlock.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfMinrateBlock.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtConfMinrateBlock.setDescription("This object is used to implement min-rate blocking on DMT interfaces that support this option. ")


class _CAdslAtucDmtDualBitmapEnabled_Type(TruthValue):
    """Custom type cAdslAtucDmtDualBitmapEnabled based on TruthValue"""
    defaultValue = 2


_CAdslAtucDmtDualBitmapEnabled_Type.__name__ = "TruthValue"
_CAdslAtucDmtDualBitmapEnabled_Object = MibTableColumn
cAdslAtucDmtDualBitmapEnabled = _CAdslAtucDmtDualBitmapEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 14, 1, 14),
    _CAdslAtucDmtDualBitmapEnabled_Type()
)
cAdslAtucDmtDualBitmapEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtDualBitmapEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtDualBitmapEnabled.setDescription("This object is used to implement dual bitmap tables for Annex C compliant DMT interfaces. The bin data for the DSL interface will appear in cAdslAturDmtBinTable and cAdslAtucDmtBinTable. ")
_CAdslDmtLineAlarmConfProfileTable_Object = MibTable
cAdslDmtLineAlarmConfProfileTable = _CAdslDmtLineAlarmConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 15)
)
if mibBuilder.loadTexts:
    cAdslDmtLineAlarmConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineAlarmConfProfileTable.setDescription("This table extends the adslLineAlarmConfProfileTable and contains enterprise-specific ADSL line configuration information pertaining to alarms.")
_CAdslDmtLineAlarmConfProfileEntry_Object = MibTableRow
cAdslDmtLineAlarmConfProfileEntry = _CAdslDmtLineAlarmConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 15, 1)
)
cAdslDmtLineAlarmConfProfileEntry.setIndexNames(
    (1, "ADSL-LINE-MIB", "adslLineAlarmConfProfileName"),
)
if mibBuilder.loadTexts:
    cAdslDmtLineAlarmConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineAlarmConfProfileEntry.setDescription("A configuration profile containing enterprise-specific ADSL line configuration information pertaining to alarms")


class _CAdslAtucDmtThreshRateFallback_Type(Integer32):
    """Custom type cAdslAtucDmtThreshRateFallback based on Integer32"""
    defaultValue = 0


_CAdslAtucDmtThreshRateFallback_Type.__name__ = "Integer32"
_CAdslAtucDmtThreshRateFallback_Object = MibTableColumn
cAdslAtucDmtThreshRateFallback = _CAdslAtucDmtThreshRateFallback_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 15, 1, 1),
    _CAdslAtucDmtThreshRateFallback_Type()
)
cAdslAtucDmtThreshRateFallback.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAtucDmtThreshRateFallback.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtThreshRateFallback.setReference("RFC 2662 - Definitions of Managed Objects for the ADSL Lines. G. Bathrick,. Ly. August 1999. ")
if mibBuilder.loadTexts:
    cAdslAtucDmtThreshRateFallback.setDescription("This object specifies a bit rate threshold. When the following condition is met, the agent generates an adslAtucRateChangeTrap: ( I + F ) < cAdslAtucDmtThreshRateFallback where I = adslAtucChanCurrTxRate for ATU-C's interleave channel F = adslAtucChanCurrTxRate for ATU-C's fast channel Setting this value to '0' prevents the agent from generating an adslAtucRateChangeTrap due to rate fallback.")


class _CAdslAturDmtThreshRateFallback_Type(Integer32):
    """Custom type cAdslAturDmtThreshRateFallback based on Integer32"""
    defaultValue = 0


_CAdslAturDmtThreshRateFallback_Type.__name__ = "Integer32"
_CAdslAturDmtThreshRateFallback_Object = MibTableColumn
cAdslAturDmtThreshRateFallback = _CAdslAturDmtThreshRateFallback_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 15, 1, 2),
    _CAdslAturDmtThreshRateFallback_Type()
)
cAdslAturDmtThreshRateFallback.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cAdslAturDmtThreshRateFallback.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtThreshRateFallback.setReference("RFC 2662 - Definitions of Managed Objects for the ADSL Lines. G. Bathrick,. Ly. August 1999. ")
if mibBuilder.loadTexts:
    cAdslAturDmtThreshRateFallback.setDescription("This object specifies a bit rate threshold. When the following condition is met, the agent generate an adslAturRateChangeTrap: ( I + F ) < cAdslAturDmtThreshRatefallback where I = adslAturChanCurrTxRate for ATU-R's interleave channel F = adslAturChanCurrTxRate for ATU-R's fast channel Setting this value to '0' prevents the agent from generating an adslAtucRateChangeTrap due to rate fallback.")
_CAdslDmtBinIfNumber_Type = InterfaceIndexOrZero
_CAdslDmtBinIfNumber_Object = MibScalar
cAdslDmtBinIfNumber = _CAdslDmtBinIfNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 16),
    _CAdslDmtBinIfNumber_Type()
)
cAdslDmtBinIfNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAdslDmtBinIfNumber.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtBinIfNumber.setDescription("The cAdslDmtBinIfNumber is used to set the ifIndex for for which DMT bin information will be collected in cAdslAtucDmtBinTable and cAdslAturDmtBinTable. The request will be processed when cAdslDmtIfRqstStatus is set to pollNow (1). Setting this object will fail if the value of cAdslDmtIfRqstStatus is currently rqstInProgress (3). In addition, the interface must have an ifEntry with an ifType of adsl(94) and an adslLineCoding of dmt(2).")


class _CAdslDmtBinIfRqstStatus_Type(Integer32):
    """Custom type cAdslDmtBinIfRqstStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(-1,
              1,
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
        *(("reset", -1),
          ("pollNow", 1),
          ("noIfConfigured", 2),
          ("ifConfigured", 3),
          ("rqstInProgess", 4),
          ("lcDownForIf", 5),
          ("ifUntrained", 6),
          ("failure", 7),
          ("success", 8))
    )


_CAdslDmtBinIfRqstStatus_Type.__name__ = "Integer32"
_CAdslDmtBinIfRqstStatus_Object = MibScalar
cAdslDmtBinIfRqstStatus = _CAdslDmtBinIfRqstStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 17),
    _CAdslDmtBinIfRqstStatus_Type()
)
cAdslDmtBinIfRqstStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cAdslDmtBinIfRqstStatus.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtBinIfRqstStatus.setDescription("This object initiates the polling and stores the status of the last DMT Bin request. This object can have the following values : reset (-1) : write this value to reset the the finite state machine (FSM) that controls the reading of bin information on a DMT interface. pollNow (1) : write this value to begin bin polling on an interface specified in cAdslDmtBinIfNumber. noIfConfigured(2) : status read when no valid interface is set in cAdslDmtBinIfNumber ifConfigured(3) : status read when a valid interface is set in cAdslDmtBinIfNumber rqstInProgress(4) : status returned until the data collection is complete on an interface. lcDownForIf (5) : status returned if the line card is down for the interface. ifUntrained (6) : status returned if the interface on the DSLAM is untrained. failure (7) : status returned when the request cannot be completed due to error. success (8) : status returned when bin data collection has been properly completed. Data collected on a status of success (8) will be available in cAdslAtucDmtBinTable and cAdslAturDmtBinTable. A read of this object can return any value between 2 and 8, while a write can only be set to the value of 1 or -1.")
_CAdslDmtBinIfLstRqstUpldTime_Type = DateAndTime
_CAdslDmtBinIfLstRqstUpldTime_Object = MibScalar
cAdslDmtBinIfLstRqstUpldTime = _CAdslDmtBinIfLstRqstUpldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 18),
    _CAdslDmtBinIfLstRqstUpldTime_Type()
)
cAdslDmtBinIfLstRqstUpldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslDmtBinIfLstRqstUpldTime.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtBinIfLstRqstUpldTime.setDescription("cAdslDmtBinIfLstRqstUpldTime stores the time and date when the last successful upload request was done. This field is used to determine the age of DMT Bin data in the cAdslAtucDmtBinTable and cAdslAturDmtBinTable.")
_CAdslAtucDmtBinTable_Object = MibTable
cAdslAtucDmtBinTable = _CAdslAtucDmtBinTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 19)
)
if mibBuilder.loadTexts:
    cAdslAtucDmtBinTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinTable.setDescription("This table contains information on the 256 DMT bins in the downstream direction. Bins correspond to 4 kHz slots on a trained DSL line modem. The information stored in each bin includes bit counts per hertz of bandwidth and the transmitter gain in 0.01 dB increments.")
_CAdslAtucDmtBinEntry_Object = MibTableRow
cAdslAtucDmtBinEntry = _CAdslAtucDmtBinEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 19, 1)
)
cAdslAtucDmtBinEntry.setIndexNames(
    (0, "CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtBitmapIndex"),
    (0, "CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtBinIndex"),
)
if mibBuilder.loadTexts:
    cAdslAtucDmtBinEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinEntry.setDescription("A set of enterprise-specific parameters for a DMT DSL interface. After bin data has been collected successfully there will be at least 1 row entry for the interface indicated by cAdslAtucDmtBinIfIndex.")


class _CAdslAtucDmtBitmapIndex_Type(Unsigned32):
    """Custom type cAdslAtucDmtBitmapIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5),
    )


_CAdslAtucDmtBitmapIndex_Type.__name__ = "Unsigned32"
_CAdslAtucDmtBitmapIndex_Object = MibTableColumn
cAdslAtucDmtBitmapIndex = _CAdslAtucDmtBitmapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 19, 1, 1),
    _CAdslAtucDmtBitmapIndex_Type()
)
cAdslAtucDmtBitmapIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cAdslAtucDmtBitmapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtBitmapIndex.setDescription("This index is used to step through all of the bin tables on a DSL interface.")


class _CAdslAtucDmtBinIndex_Type(Unsigned32):
    """Custom type cAdslAtucDmtBinIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_CAdslAtucDmtBinIndex_Type.__name__ = "Unsigned32"
_CAdslAtucDmtBinIndex_Object = MibTableColumn
cAdslAtucDmtBinIndex = _CAdslAtucDmtBinIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 19, 1, 2),
    _CAdslAtucDmtBinIndex_Type()
)
cAdslAtucDmtBinIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinIndex.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinIndex.setDescription("A unique value, greater than zero, for each dmt bin on the interface specified in cAdslDmtBinIfNumber It is recommended that values be assigned contiguously starting from 1.")


class _CAdslAtucDmtBinBitAlloc_Type(Unsigned32):
    """Custom type cAdslAtucDmtBinBitAlloc based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CAdslAtucDmtBinBitAlloc_Type.__name__ = "Unsigned32"
_CAdslAtucDmtBinBitAlloc_Object = MibTableColumn
cAdslAtucDmtBinBitAlloc = _CAdslAtucDmtBinBitAlloc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 19, 1, 3),
    _CAdslAtucDmtBinBitAlloc_Type()
)
cAdslAtucDmtBinBitAlloc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinBitAlloc.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinBitAlloc.setUnits("bits/Hz")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinBitAlloc.setDescription("This stores the number of bits allotted per Hertz in this bin. For example, a value of 15 would indicate that this slot is tranmitting at a physical rate of 64kbits/sec.")


class _CAdslAtucDmtBinTxGain_Type(Unsigned32):
    """Custom type cAdslAtucDmtBinTxGain based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 400),
    )


_CAdslAtucDmtBinTxGain_Type.__name__ = "Unsigned32"
_CAdslAtucDmtBinTxGain_Object = MibTableColumn
cAdslAtucDmtBinTxGain = _CAdslAtucDmtBinTxGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 19, 1, 4),
    _CAdslAtucDmtBinTxGain_Type()
)
cAdslAtucDmtBinTxGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinTxGain.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinTxGain.setUnits("tenth dB")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinTxGain.setDescription("This field has the transmitter gain for this bin and is stored in 0.01 dB increments.")


class _CAdslAtucDmtBinNumber_Type(Unsigned32):
    """Custom type cAdslAtucDmtBinNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CAdslAtucDmtBinNumber_Type.__name__ = "Unsigned32"
_CAdslAtucDmtBinNumber_Object = MibTableColumn
cAdslAtucDmtBinNumber = _CAdslAtucDmtBinNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 19, 1, 5),
    _CAdslAtucDmtBinNumber_Type()
)
cAdslAtucDmtBinNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinNumber.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinNumber.setDescription("This field indicates the 4.3125 kHz band of downstream DSL line spectrum occupied by a bin. For example, a value of 3 would indicate the band from 12.9375 to 17.25 kHz of the spectrum.")
_CAdslAturDmtBinTable_Object = MibTable
cAdslAturDmtBinTable = _CAdslAturDmtBinTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 20)
)
if mibBuilder.loadTexts:
    cAdslAturDmtBinTable.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtBinTable.setDescription("This table contains information for the 32 DMT bins in the upstream direction. A bin corresponds to a 4 kHz slots on a trained DSL line modem. The information stored in each bin includes bit counts per hertz and the transmitter gain in 0.01 dB increments.")
_CAdslAturDmtBinEntry_Object = MibTableRow
cAdslAturDmtBinEntry = _CAdslAturDmtBinEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 20, 1)
)
cAdslAturDmtBinEntry.setIndexNames(
    (0, "CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtBitmapIndex"),
    (0, "CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtBinIndex"),
)
if mibBuilder.loadTexts:
    cAdslAturDmtBinEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtBinEntry.setDescription("A set of enterprise-specific parameters for a DMT DSL interface. After bin data has been collected successfully there will be at least 1 row entry for the interface indicated by cAdslAtucDmtBinIfIndex.")


class _CAdslAturDmtBitmapIndex_Type(Unsigned32):
    """Custom type cAdslAturDmtBitmapIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5),
    )


_CAdslAturDmtBitmapIndex_Type.__name__ = "Unsigned32"
_CAdslAturDmtBitmapIndex_Object = MibTableColumn
cAdslAturDmtBitmapIndex = _CAdslAturDmtBitmapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 20, 1, 1),
    _CAdslAturDmtBitmapIndex_Type()
)
cAdslAturDmtBitmapIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cAdslAturDmtBitmapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtBitmapIndex.setDescription("This index is used to step through all of the bin tables on a DSL interface.")


class _CAdslAturDmtBinIndex_Type(Unsigned32):
    """Custom type cAdslAturDmtBinIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_CAdslAturDmtBinIndex_Type.__name__ = "Unsigned32"
_CAdslAturDmtBinIndex_Object = MibTableColumn
cAdslAturDmtBinIndex = _CAdslAturDmtBinIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 20, 1, 2),
    _CAdslAturDmtBinIndex_Type()
)
cAdslAturDmtBinIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cAdslAturDmtBinIndex.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtBinIndex.setDescription("A unique value, greater than zero, for each dmt bin on the interface specified in cAdslDmtBinIfNumber It is recommended that values be assigned contiguously starting from 1.")


class _CAdslAturDmtBinBitAlloc_Type(Unsigned32):
    """Custom type cAdslAturDmtBinBitAlloc based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CAdslAturDmtBinBitAlloc_Type.__name__ = "Unsigned32"
_CAdslAturDmtBinBitAlloc_Object = MibTableColumn
cAdslAturDmtBinBitAlloc = _CAdslAturDmtBinBitAlloc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 20, 1, 3),
    _CAdslAturDmtBinBitAlloc_Type()
)
cAdslAturDmtBinBitAlloc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAturDmtBinBitAlloc.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtBinBitAlloc.setUnits("bits/Hz")
if mibBuilder.loadTexts:
    cAdslAturDmtBinBitAlloc.setDescription("This stores the number of bits allotted per Hertz in this bin. For example, a value of 15 indicates that this slot is transmitting at a physical rate of 64 Kbits.")


class _CAdslAturDmtBinTxGain_Type(Unsigned32):
    """Custom type cAdslAturDmtBinTxGain based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 400),
    )


_CAdslAturDmtBinTxGain_Type.__name__ = "Unsigned32"
_CAdslAturDmtBinTxGain_Object = MibTableColumn
cAdslAturDmtBinTxGain = _CAdslAturDmtBinTxGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 20, 1, 4),
    _CAdslAturDmtBinTxGain_Type()
)
cAdslAturDmtBinTxGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAturDmtBinTxGain.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtBinTxGain.setUnits("hundredth dB")
if mibBuilder.loadTexts:
    cAdslAturDmtBinTxGain.setDescription("This field has the transmitter gain for this bin and is stored in 0.01 dB increments.")


class _CAdslAturDmtBinNumber_Type(Unsigned32):
    """Custom type cAdslAturDmtBinNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CAdslAturDmtBinNumber_Type.__name__ = "Unsigned32"
_CAdslAturDmtBinNumber_Object = MibTableColumn
cAdslAturDmtBinNumber = _CAdslAturDmtBinNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 1, 20, 1, 5),
    _CAdslAturDmtBinNumber_Type()
)
cAdslAturDmtBinNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAdslAturDmtBinNumber.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtBinNumber.setDescription("This field indicates the 4.3125 kHz band of upstream DSL line spectrum occupied by a bin. For example, a value of 3 would indicate the band from 12.9375 to 17.25 kHz of the spectrum.")
_CiscoAdslDmtLineMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
ciscoAdslDmtLineMIBNotificationsPrefix = _CiscoAdslDmtLineMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 2)
)
_CiscoAdslDmtLineMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoAdslDmtLineMIBNotifications = _CiscoAdslDmtLineMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 2, 0)
)
_CiscoAdslDmtLineMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAdslDmtLineMIBConformance = _CiscoAdslDmtLineMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3)
)
_CiscoAdslDmtLineMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAdslDmtLineMIBCompliances = _CiscoAdslDmtLineMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 1)
)
_CiscoAdslDmtLineMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAdslDmtLineMIBGroups = _CiscoAdslDmtLineMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2)
)

# Managed Objects groups

cAdslDmtLineGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 1)
)
cAdslDmtLineGroup.setObjects(
    ("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtLineOverheadFraming")
)
if mibBuilder.loadTexts:
    cAdslDmtLineGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineGroup.setDescription("A collection of managed objects defining the enterprise-specific attributes of an ADSL line supporting modems using the DMT line code.")

cAdslAtucDmtPhysGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 2)
)
cAdslAtucDmtPhysGroup.setObjects(
    ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtState")
)
if mibBuilder.loadTexts:
    cAdslAtucDmtPhysGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtPhysGroup.setDescription("A collection of managed objects defining the enterprise-specific physical-layer parameters of an ATU-C using the DMT line code.")

cAdslAtucDmtChanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 3)
)
cAdslAtucDmtChanGroup.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtChanFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtChanCodewordSize"))
)
if mibBuilder.loadTexts:
    cAdslAtucDmtChanGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtChanGroup.setDescription("A collection of managed objects defining the enterprise-specific channel parameters of an ATU-C using the DMT line code.")

cAdslAturDmtChanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 4)
)
cAdslAturDmtChanGroup.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtChanFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtChanCodewordSize"))
)
if mibBuilder.loadTexts:
    cAdslAturDmtChanGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtChanGroup.setDescription("A collection of managed objects defining the enterprise-specific channel parameters of an ATU-R using the DMT line code.")

cAdslDmtLineConfProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 5)
)
cAdslDmtLineConfProfileGroup.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslLineDmtConfOperatingMode"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslLineDmtConfTrainingMode"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfFastFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfInterleaveFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfCodewordSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfOverheadFraming"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfBitSwapEnabled"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfBitSwapFrom"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfBitSwapTo"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtConfInterleaveFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtConfFastFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtConfCodewordSize"))
)
if mibBuilder.loadTexts:
    cAdslDmtLineConfProfileGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cAdslDmtLineConfProfileGroup.setDescription("A collection of managed objects defining the enterprise-specific line configuration information associated with one or more ADSL ATU class devices implementing the DMT line code. Replaced by cAdslDmtLineConfProfileGroupRev1.")

cAdslDmtLineAlarmConfProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 6)
)
cAdslDmtLineAlarmConfProfileGroup.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtThreshRateFallback"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtThreshRateFallback"))
)
if mibBuilder.loadTexts:
    cAdslDmtLineAlarmConfProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineAlarmConfProfileGroup.setDescription("A collection of managed objects defining the enterprise-specific line alarm configuration information associated with one or more ATU class devices implementing the DMT line code.")

cAdslDmtBinIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 7)
)
cAdslDmtBinIfGroup.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtBinIfNumber"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtBinIfRqstStatus"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtBinIfLstRqstUpldTime"))
)
if mibBuilder.loadTexts:
    cAdslDmtBinIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtBinIfGroup.setDescription("A collection of managed objects defining the enterprise-specific line interface information used to collect bin data from DMT interfaces.")

cAdslAtucDmtBinDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 8)
)
cAdslAtucDmtBinDataGroup.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtBinBitAlloc"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtBinTxGain"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtBinNumber"))
)
if mibBuilder.loadTexts:
    cAdslAtucDmtBinDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAtucDmtBinDataGroup.setDescription("A collection of managed objects defining the enterprise-specific line BIN information associated with one or more ATUC class devices implementing the DMT line code.")

cAdslAturDmtBinDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 9)
)
cAdslAturDmtBinDataGroup.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtBinBitAlloc"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtBinTxGain"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtBinNumber"))
)
if mibBuilder.loadTexts:
    cAdslAturDmtBinDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cAdslAturDmtBinDataGroup.setDescription("A collection of managed objects defining the enterprise-specific line BIN information associated with a ATUR class device implementing the DMT line code.")

cAdslDmtLineConfProfileGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 2, 10)
)
cAdslDmtLineConfProfileGroupRev1.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslLineDmtConfOperatingMode"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslLineDmtConfTrainingMode"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfFastFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfInterleaveFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfCodewordSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfOverheadFraming"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfBitSwapEnabled"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfBitSwapFrom"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfBitSwapTo"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtConfInterleaveFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtConfFastFecSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtConfCodewordSize"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtConfMinrateBlock"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtDualBitmapEnabled"))
)
if mibBuilder.loadTexts:
    cAdslDmtLineConfProfileGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cAdslDmtLineConfProfileGroupRev1.setDescription("A collection of managed objects defining the enterprise-specific line configuration information associated with one or more ADSL ATU class devices implementing the DMT line code.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAdslDmtLineMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 1, 1)
)
ciscoAdslDmtLineMIBCompliance.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtLineGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtPhysGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtChanGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtChanGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtLineConfProfileGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtLineAlarmConfProfileGroup"))
)
if mibBuilder.loadTexts:
    ciscoAdslDmtLineMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAdslDmtLineMIBCompliance.setDescription("The compliance statement for entities that implement the CISCO-ADSL-DMT-LINE-MIB. Implementation of this MIB is mandatory for any platform that supports one or more ADSL DMT line interfaces.Replaced by ciscoAdslDmtLineMIBComplianceRev1")

ciscoAdslDmtLineMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 130, 3, 1, 2)
)
ciscoAdslDmtLineMIBComplianceRev1.setObjects(
      *(("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtLineGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtPhysGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtChanGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtChanGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtLineConfProfileGroupRev1"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtLineAlarmConfProfileGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslDmtBinIfGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAtucDmtBinDataGroup"),
        ("CISCO-ADSL-DMT-LINE-MIB", "cAdslAturDmtBinDataGroup"))
)
if mibBuilder.loadTexts:
    ciscoAdslDmtLineMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAdslDmtLineMIBComplianceRev1.setDescription("The compliance statement for entities that implement the CISCO-ADSL-DMT-LINE-MIB. Implementation of this MIB is mandatory for any platform that supports one or more ADSL DMT line interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ADSL-DMT-LINE-MIB",
    **{"DmtOverheadFraming": DmtOverheadFraming,
       "DmtFecSize": DmtFecSize,
       "DmtCodewordSize": DmtCodewordSize,
       "ciscoAdslDmtLineMIB": ciscoAdslDmtLineMIB,
       "ciscoAdslDmtLineMIBObjects": ciscoAdslDmtLineMIBObjects,
       "cAdslDmtLineTable": cAdslDmtLineTable,
       "cAdslDmtLineEntry": cAdslDmtLineEntry,
       "cAdslDmtLineOverheadFraming": cAdslDmtLineOverheadFraming,
       "cAdslAtucDmtPhysTable": cAdslAtucDmtPhysTable,
       "cAdslAtucDmtPhysEntry": cAdslAtucDmtPhysEntry,
       "cAdslAtucDmtState": cAdslAtucDmtState,
       "cAdslAtucDmtChanTable": cAdslAtucDmtChanTable,
       "cAdslAtucDmtChanEntry": cAdslAtucDmtChanEntry,
       "cAdslAtucDmtChanFecSize": cAdslAtucDmtChanFecSize,
       "cAdslAtucDmtChanCodewordSize": cAdslAtucDmtChanCodewordSize,
       "cAdslAturDmtChanTable": cAdslAturDmtChanTable,
       "cAdslAturDmtChanEntry": cAdslAturDmtChanEntry,
       "cAdslAturDmtChanFecSize": cAdslAturDmtChanFecSize,
       "cAdslAturDmtChanCodewordSize": cAdslAturDmtChanCodewordSize,
       "cAdslDmtLineConfProfileTable": cAdslDmtLineConfProfileTable,
       "cAdslDmtLineConfProfileEntry": cAdslDmtLineConfProfileEntry,
       "cAdslLineDmtConfOperatingMode": cAdslLineDmtConfOperatingMode,
       "cAdslLineDmtConfTrainingMode": cAdslLineDmtConfTrainingMode,
       "cAdslAtucDmtConfFastFecSize": cAdslAtucDmtConfFastFecSize,
       "cAdslAtucDmtConfInterleaveFecSize": cAdslAtucDmtConfInterleaveFecSize,
       "cAdslAtucDmtConfCodewordSize": cAdslAtucDmtConfCodewordSize,
       "cAdslAtucDmtConfOverheadFraming": cAdslAtucDmtConfOverheadFraming,
       "cAdslAtucDmtConfBitSwapEnabled": cAdslAtucDmtConfBitSwapEnabled,
       "cAdslAtucDmtConfBitSwapFrom": cAdslAtucDmtConfBitSwapFrom,
       "cAdslAtucDmtConfBitSwapTo": cAdslAtucDmtConfBitSwapTo,
       "cAdslAturDmtConfFastFecSize": cAdslAturDmtConfFastFecSize,
       "cAdslAturDmtConfInterleaveFecSize": cAdslAturDmtConfInterleaveFecSize,
       "cAdslAturDmtConfCodewordSize": cAdslAturDmtConfCodewordSize,
       "cAdslAtucDmtConfMinrateBlock": cAdslAtucDmtConfMinrateBlock,
       "cAdslAtucDmtDualBitmapEnabled": cAdslAtucDmtDualBitmapEnabled,
       "cAdslDmtLineAlarmConfProfileTable": cAdslDmtLineAlarmConfProfileTable,
       "cAdslDmtLineAlarmConfProfileEntry": cAdslDmtLineAlarmConfProfileEntry,
       "cAdslAtucDmtThreshRateFallback": cAdslAtucDmtThreshRateFallback,
       "cAdslAturDmtThreshRateFallback": cAdslAturDmtThreshRateFallback,
       "cAdslDmtBinIfNumber": cAdslDmtBinIfNumber,
       "cAdslDmtBinIfRqstStatus": cAdslDmtBinIfRqstStatus,
       "cAdslDmtBinIfLstRqstUpldTime": cAdslDmtBinIfLstRqstUpldTime,
       "cAdslAtucDmtBinTable": cAdslAtucDmtBinTable,
       "cAdslAtucDmtBinEntry": cAdslAtucDmtBinEntry,
       "cAdslAtucDmtBitmapIndex": cAdslAtucDmtBitmapIndex,
       "cAdslAtucDmtBinIndex": cAdslAtucDmtBinIndex,
       "cAdslAtucDmtBinBitAlloc": cAdslAtucDmtBinBitAlloc,
       "cAdslAtucDmtBinTxGain": cAdslAtucDmtBinTxGain,
       "cAdslAtucDmtBinNumber": cAdslAtucDmtBinNumber,
       "cAdslAturDmtBinTable": cAdslAturDmtBinTable,
       "cAdslAturDmtBinEntry": cAdslAturDmtBinEntry,
       "cAdslAturDmtBitmapIndex": cAdslAturDmtBitmapIndex,
       "cAdslAturDmtBinIndex": cAdslAturDmtBinIndex,
       "cAdslAturDmtBinBitAlloc": cAdslAturDmtBinBitAlloc,
       "cAdslAturDmtBinTxGain": cAdslAturDmtBinTxGain,
       "cAdslAturDmtBinNumber": cAdslAturDmtBinNumber,
       "ciscoAdslDmtLineMIBNotificationsPrefix": ciscoAdslDmtLineMIBNotificationsPrefix,
       "ciscoAdslDmtLineMIBNotifications": ciscoAdslDmtLineMIBNotifications,
       "ciscoAdslDmtLineMIBConformance": ciscoAdslDmtLineMIBConformance,
       "ciscoAdslDmtLineMIBCompliances": ciscoAdslDmtLineMIBCompliances,
       "ciscoAdslDmtLineMIBCompliance": ciscoAdslDmtLineMIBCompliance,
       "ciscoAdslDmtLineMIBComplianceRev1": ciscoAdslDmtLineMIBComplianceRev1,
       "ciscoAdslDmtLineMIBGroups": ciscoAdslDmtLineMIBGroups,
       "cAdslDmtLineGroup": cAdslDmtLineGroup,
       "cAdslAtucDmtPhysGroup": cAdslAtucDmtPhysGroup,
       "cAdslAtucDmtChanGroup": cAdslAtucDmtChanGroup,
       "cAdslAturDmtChanGroup": cAdslAturDmtChanGroup,
       "cAdslDmtLineConfProfileGroup": cAdslDmtLineConfProfileGroup,
       "cAdslDmtLineAlarmConfProfileGroup": cAdslDmtLineAlarmConfProfileGroup,
       "cAdslDmtBinIfGroup": cAdslDmtBinIfGroup,
       "cAdslAtucDmtBinDataGroup": cAdslAtucDmtBinDataGroup,
       "cAdslAturDmtBinDataGroup": cAdslAturDmtBinDataGroup,
       "cAdslDmtLineConfProfileGroupRev1": cAdslDmtLineConfProfileGroupRev1}
)
