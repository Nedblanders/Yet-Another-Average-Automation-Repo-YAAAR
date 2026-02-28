# SNMP MIB module (MPLS-LSR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MPLS-LSR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:35:20 2026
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

(AddressFamilyNumbers,) = mibBuilder.importSymbols(
    "IANA-ADDRESS-FAMILY-NUMBERS-MIB",
    "AddressFamilyNumbers")

(InterfaceIndex,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero")

(InetAddressIPv4,
 InetAddressIPv6,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv4",
    "InetAddressIPv6",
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
 experimental,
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
    "experimental",
    "iso")

(DisplayString,
 PhysAddress,
 RowPointer,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

mplsLsrMIB = ModuleIdentity(
    (1, 3, 6, 1, 3, 96)
)
if mibBuilder.loadTexts:
    mplsLsrMIB.setRevisions(
        ("1999-06-16 12:00",
         "2000-02-16 12:00",
         "2000-03-06 12:00",
         "2000-04-21 12:00",
         "2000-04-26 12:00")
    )
if mibBuilder.loadTexts:
    mplsLsrMIB.setLastUpdated("200004261200Z")
if mibBuilder.loadTexts:
    mplsLsrMIB.setOrganization("Multiprotocol Label Switching (MPLS) Working Group")
if mibBuilder.loadTexts:
    mplsLsrMIB.setContactInfo(" Cheenu Srinivasan Postal: Tachion Networks, Inc. Monmouth Park Corporate Center I Building C, 185 Monmouth Parkway West Long Branch, NJ 07764 Tel: +1-732-542-7750 x1234 Email: cheenu@tachion.com Arun Viswanathan Postal: Force10 Networks, Inc. 1440 McCarthy Blvd Milpitas, CA 95035 Tel: +1-408-571-3516 Email: arun@force10networks.com Thomas D. Nadeau Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01824 Tel: +1-978-244-3051 Email: tnadeau@cisco.com")
if mibBuilder.loadTexts:
    mplsLsrMIB.setDescription("This MIB contains managed object definitions for the Multiprotocol Label Switching (MPLS) Router as defined in: Rosen, E., Viswanathan, A., and R. Callon, Multiprotocol Label Switching Architecture, Internet Draft <draft-ietf-mpls-arch-06.txt>, February 2000.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MplsLSPID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )

    if mibBuilder.loadTexts:
        description = "An identifier that is assigned to each LSP and is used to uniquely identify it. This is assigned at the head end of the LSP and can be used by all LSRs to identify this LSP. This value is piggybacked by the signaling protocol when this LSP is signaled within the network. This identifier can then be used at each LSR to identify which labels are being swapped to other labels for this LSP. For IPv4 addresses this results in a 6-octet long cookie."


class MplsLabel(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This value represents an MPLS label. Note that the contents of a label field are interpreted in an interface-type specific fashion. For example, the 20-bit wide label carried in the MPLS shim header is contained in bits 0-19 and bits 20-31 must be zero. The frame relay label can be either 10 or 23 bits wide depending on the size of the DLCI field and bits 10-31, or 23-31 must be zero, respectively. For an ATM interface, bits 0-15 must be interpreted as the VCI, bits 16-23 as the VPI and bits 24-31 must be zero. Note that the permissible label values are also a function of the interface type. For example, the value 3 has special semantics in the control plane for an MPLS shim header label and is not a valid label value in the data path."
    if mibBuilder.loadTexts:
        reference = "1. MPLS Label Stack Encoding, Rosen et al, draft- ietf-mpls-label-encaps-07.txt, March 2000. 2. Use of Label Switching on Frame Relay Networks, Conta et al, draft-ietf-mpls-fr-03.txt, Nov. 1998. 3. MPLS using LDP and ATM VC switching, Davie et al, draft-ietf-mpls-atm-02.txt, April 1999."


class MplsBitRate(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "An estimate of bandwidth in units of 1,000 bits per second. If this object reports a value of 'n' then the rate of the object is somewhere in the range of 'n-500' to 'n+499'. For objects which do not vary in bitrate, or for those where no accurate estimation can be made, this object should contain the nominal bitrate."


class MplsBurstSize(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The number of octets of MPLS data that the stream may send back-to-back without concern for policing."


class MplsBufferSize(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "Size of buffer in octets of MPLS data."


class MplsObjectOwner(TextualConvention, Integer32):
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
        *(("other", 1),
          ("snmp", 2),
          ("ldp", 3),
          ("rsvp", 4),
          ("policyAgent", 5),
          ("unknown", 6))
    )

    if mibBuilder.loadTexts:
        description = "The entity which owns the object in question."


# MIB Managed Objects in the order of their OIDs

_MplsLsrObjects_ObjectIdentity = ObjectIdentity
mplsLsrObjects = _MplsLsrObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 96, 1)
)
_MplsInterfaceConfTable_Object = MibTable
mplsInterfaceConfTable = _MplsInterfaceConfTable_Object(
    (1, 3, 6, 1, 3, 96, 1, 1)
)
if mibBuilder.loadTexts:
    mplsInterfaceConfTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceConfTable.setDescription("This table specifies per-interface MPLS capability and associated information.")
_MplsInterfaceConfEntry_Object = MibTableRow
mplsInterfaceConfEntry = _MplsInterfaceConfEntry_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1)
)
mplsInterfaceConfEntry.setIndexNames(
    (0, "MPLS-LSR-MIB", "mplsInterfaceConfIndex"),
)
if mibBuilder.loadTexts:
    mplsInterfaceConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceConfEntry.setDescription("An entry in this table is created by an LSR for every interface capable of supporting MPLS. The entry with index 0 represents the per-platform label space and contains parameters that apply to all interfaces that participate in the per-platform label space. Other entries defined in this table represent additional MPLS interfaces that may participate in either the per-platform or per- interface label spaces, or both. Additional information about label space participation of an interface is provided in the description clause of mplsInterfaceLabelParticipationType.")
_MplsInterfaceConfIndex_Type = InterfaceIndexOrZero
_MplsInterfaceConfIndex_Object = MibTableColumn
mplsInterfaceConfIndex = _MplsInterfaceConfIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 1),
    _MplsInterfaceConfIndex_Type()
)
mplsInterfaceConfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsInterfaceConfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceConfIndex.setReference("RFC 2233 - The Interfaces Group MIB using SMIv2, McCloghrie, K., and F. Kastenholtz, Nov. 1997")
if mibBuilder.loadTexts:
    mplsInterfaceConfIndex.setDescription("This is a unique index for an entry in the MplsInterfaceConfTable. A non-zero index for an entry indicates the ifIndex for the corresponding interface entry in of the MPLS-layer in the ifTable. Note that the per-platform label space may apply to several interfaces, and therefore the configuration of the per-platform label space interface parameters will apply to all of the interfaces that are participating in the per-platform label space.")
_MplsInterfaceLabelMinIn_Type = MplsLabel
_MplsInterfaceLabelMinIn_Object = MibTableColumn
mplsInterfaceLabelMinIn = _MplsInterfaceLabelMinIn_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 2),
    _MplsInterfaceLabelMinIn_Type()
)
mplsInterfaceLabelMinIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceLabelMinIn.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceLabelMinIn.setDescription("This is the minimum value of an MPLS label that this LSR is willing to receive on this interface.")
_MplsInterfaceLabelMaxIn_Type = MplsLabel
_MplsInterfaceLabelMaxIn_Object = MibTableColumn
mplsInterfaceLabelMaxIn = _MplsInterfaceLabelMaxIn_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 3),
    _MplsInterfaceLabelMaxIn_Type()
)
mplsInterfaceLabelMaxIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceLabelMaxIn.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceLabelMaxIn.setDescription("This is the maximum value of an MPLS label that this LSR is willing to receive on this interface.")
_MplsInterfaceLabelMinOut_Type = MplsLabel
_MplsInterfaceLabelMinOut_Object = MibTableColumn
mplsInterfaceLabelMinOut = _MplsInterfaceLabelMinOut_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 4),
    _MplsInterfaceLabelMinOut_Type()
)
mplsInterfaceLabelMinOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceLabelMinOut.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceLabelMinOut.setDescription("This is the minimum value of an MPLS label that this LSR is willing to send on this interface.")
_MplsInterfaceLabelMaxOut_Type = MplsLabel
_MplsInterfaceLabelMaxOut_Object = MibTableColumn
mplsInterfaceLabelMaxOut = _MplsInterfaceLabelMaxOut_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 5),
    _MplsInterfaceLabelMaxOut_Type()
)
mplsInterfaceLabelMaxOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceLabelMaxOut.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceLabelMaxOut.setDescription("This is the maximum value of an MPLS label that this LSR is willing to send on this interface.")
_MplsInterfaceTotalBandwidth_Type = MplsBitRate
_MplsInterfaceTotalBandwidth_Object = MibTableColumn
mplsInterfaceTotalBandwidth = _MplsInterfaceTotalBandwidth_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 6),
    _MplsInterfaceTotalBandwidth_Type()
)
mplsInterfaceTotalBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceTotalBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceTotalBandwidth.setDescription("This value indicates the total amount of usable bandwidth on this interface and is specified in kilobits per second (Kbps). This variable is not applicable when applied to the interface with index 0.")
_MplsInterfaceAvailableBandwidth_Type = MplsBitRate
_MplsInterfaceAvailableBandwidth_Object = MibTableColumn
mplsInterfaceAvailableBandwidth = _MplsInterfaceAvailableBandwidth_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 7),
    _MplsInterfaceAvailableBandwidth_Type()
)
mplsInterfaceAvailableBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceAvailableBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceAvailableBandwidth.setDescription("This value indicates the total amount of available bandwidth available on this interface and is specified in kilobits per second (Kbps). This value is calculated as the difference between the amount of bandwidth currently in use and that specified in mplsInterfaceTotalBandwidth. This variable is not applicable when applied to the interface with index 0.")
_MplsInterfaceTotalBuffer_Type = MplsBufferSize
_MplsInterfaceTotalBuffer_Object = MibTableColumn
mplsInterfaceTotalBuffer = _MplsInterfaceTotalBuffer_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 8),
    _MplsInterfaceTotalBuffer_Type()
)
mplsInterfaceTotalBuffer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceTotalBuffer.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceTotalBuffer.setDescription("This value indicates the total amount of buffer space allocated for this interface. This variable is not applicable when applied to the interface with index 0.")
_MplsInterfaceAvailableBuffer_Type = MplsBufferSize
_MplsInterfaceAvailableBuffer_Object = MibTableColumn
mplsInterfaceAvailableBuffer = _MplsInterfaceAvailableBuffer_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 9),
    _MplsInterfaceAvailableBuffer_Type()
)
mplsInterfaceAvailableBuffer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceAvailableBuffer.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceAvailableBuffer.setDescription("This value reflects the total amount of buffer space available on this interface. This variable is not applicable when applied to the interface with index 0.")


class _MplsInterfaceLabelParticipationType_Type(Bits):
    """Custom type mplsInterfaceLabelParticipationType based on Bits"""
    namedValues = NamedValues(
        *(("perPlatform", 0),
          ("perInterface", 1))
    )

_MplsInterfaceLabelParticipationType_Type.__name__ = "Bits"
_MplsInterfaceLabelParticipationType_Object = MibTableColumn
mplsInterfaceLabelParticipationType = _MplsInterfaceLabelParticipationType_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 10),
    _MplsInterfaceLabelParticipationType_Type()
)
mplsInterfaceLabelParticipationType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceLabelParticipationType.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceLabelParticipationType.setReference("Multiprotocol Label Switching, Rosen et al, draft-ietf-mpls- arch-06.txt, August 1999.")
if mibBuilder.loadTexts:
    mplsInterfaceLabelParticipationType.setDescription("Either the perPlatform(0) or perInterface(1) bit MUST be set. If the value of the mplsInterfaceConfIndex for this entry is zero, then only the perPlatform(0) bit MUST be set and the perInterface(1) bit is meaningless. If the perInterface(1) bit is set then the value of mplsInterfaceLabelMinIn, mplsInterfaceLabelMaxIn, mplsInterfaceLabelMinOut, and mplsInterfaceLabelMaxOut for this entry reflect the label ranges for this interface. If only the perPlatform(0) bit is set, then the value of mplsInterfaceLabelMinIn, mplsInterfaceLabelMaxIn, mplsInterfaceLabelMinOut, and mplsInterfaceLabelMaxOut for this entry must be identical to the instance of these objects with index 0.")
_MplsInterfaceConfStorageType_Type = StorageType
_MplsInterfaceConfStorageType_Object = MibTableColumn
mplsInterfaceConfStorageType = _MplsInterfaceConfStorageType_Object(
    (1, 3, 6, 1, 3, 96, 1, 1, 1, 11),
    _MplsInterfaceConfStorageType_Type()
)
mplsInterfaceConfStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsInterfaceConfStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceConfStorageType.setDescription("The storage type for this entry.")
_MplsInterfacePerfTable_Object = MibTable
mplsInterfacePerfTable = _MplsInterfacePerfTable_Object(
    (1, 3, 6, 1, 3, 96, 1, 2)
)
if mibBuilder.loadTexts:
    mplsInterfacePerfTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfacePerfTable.setDescription("This table provides MPLS performance information on a per-interface basis.")
_MplsInterfacePerfEntry_Object = MibTableRow
mplsInterfacePerfEntry = _MplsInterfacePerfEntry_Object(
    (1, 3, 6, 1, 3, 96, 1, 2, 1)
)
if mibBuilder.loadTexts:
    mplsInterfacePerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfacePerfEntry.setDescription("An entry in this table is created by the LSR for every interface capable of supporting MPLS. Its is an extension to the mplsInterfaceConfEntry table.")
_MplsInterfaceInLabelsUsed_Type = Gauge32
_MplsInterfaceInLabelsUsed_Object = MibTableColumn
mplsInterfaceInLabelsUsed = _MplsInterfaceInLabelsUsed_Object(
    (1, 3, 6, 1, 3, 96, 1, 2, 1, 1),
    _MplsInterfaceInLabelsUsed_Type()
)
mplsInterfaceInLabelsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceInLabelsUsed.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceInLabelsUsed.setDescription("This value indicates the specific number of labels that are in use at this point in time on this interface in the incoming direction.")
_MplsInterfaceInPackets_Type = Counter32
_MplsInterfaceInPackets_Object = MibTableColumn
mplsInterfaceInPackets = _MplsInterfaceInPackets_Object(
    (1, 3, 6, 1, 3, 96, 1, 2, 1, 2),
    _MplsInterfaceInPackets_Type()
)
mplsInterfaceInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceInPackets.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceInPackets.setDescription("This variable reflects the number of labeled packets that have been received on this interface.")
_MplsInterfaceInDiscards_Type = Counter32
_MplsInterfaceInDiscards_Object = MibTableColumn
mplsInterfaceInDiscards = _MplsInterfaceInDiscards_Object(
    (1, 3, 6, 1, 3, 96, 1, 2, 1, 3),
    _MplsInterfaceInDiscards_Type()
)
mplsInterfaceInDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceInDiscards.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceInDiscards.setDescription("The number of inbound labeled packets, which were chosen to be discarded even though no errors had been detected to prevent their being transmitted. One possible reason for discarding such a labeled packet could be to free up buffer space.")
_MplsInterfaceFailedLabelLookup_Type = Counter32
_MplsInterfaceFailedLabelLookup_Object = MibTableColumn
mplsInterfaceFailedLabelLookup = _MplsInterfaceFailedLabelLookup_Object(
    (1, 3, 6, 1, 3, 96, 1, 2, 1, 4),
    _MplsInterfaceFailedLabelLookup_Type()
)
mplsInterfaceFailedLabelLookup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceFailedLabelLookup.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceFailedLabelLookup.setDescription("This value indicates the number of labeled packets that have been received on this interface and were discarded because there were no matching entries found for them in mplsInSegmentTable.")
_MplsInterfaceOutLabelsUsed_Type = Gauge32
_MplsInterfaceOutLabelsUsed_Object = MibTableColumn
mplsInterfaceOutLabelsUsed = _MplsInterfaceOutLabelsUsed_Object(
    (1, 3, 6, 1, 3, 96, 1, 2, 1, 5),
    _MplsInterfaceOutLabelsUsed_Type()
)
mplsInterfaceOutLabelsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceOutLabelsUsed.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceOutLabelsUsed.setDescription("Indicates the number of top-most labels in the outgoing label stacks that are in use at this point in time on this interface.")
_MplsInterfaceOutPackets_Type = Counter32
_MplsInterfaceOutPackets_Object = MibTableColumn
mplsInterfaceOutPackets = _MplsInterfaceOutPackets_Object(
    (1, 3, 6, 1, 3, 96, 1, 2, 1, 6),
    _MplsInterfaceOutPackets_Type()
)
mplsInterfaceOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceOutPackets.setDescription("This variable contains the number of labeled packets that have been transmitted on this interface.")
_MplsInterfaceOutDiscards_Type = Counter32
_MplsInterfaceOutDiscards_Object = MibTableColumn
mplsInterfaceOutDiscards = _MplsInterfaceOutDiscards_Object(
    (1, 3, 6, 1, 3, 96, 1, 2, 1, 7),
    _MplsInterfaceOutDiscards_Type()
)
mplsInterfaceOutDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceOutDiscards.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceOutDiscards.setDescription("The number of outbound labeled packets, which were chosen to be discarded even though no errors had been detected to prevent their being transmitted. One possible reason for discarding such a labeled packet could be to free up buffer space.")
_MplsInterfaceOutFragments_Type = Counter32
_MplsInterfaceOutFragments_Object = MibTableColumn
mplsInterfaceOutFragments = _MplsInterfaceOutFragments_Object(
    (1, 3, 6, 1, 3, 96, 1, 2, 1, 8),
    _MplsInterfaceOutFragments_Type()
)
mplsInterfaceOutFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInterfaceOutFragments.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceOutFragments.setDescription("This variable indicates the number of outgoing MPLS packets that required fragmentation before transmission on this interface.")
_MplsInSegmentTable_Object = MibTable
mplsInSegmentTable = _MplsInSegmentTable_Object(
    (1, 3, 6, 1, 3, 96, 1, 3)
)
if mibBuilder.loadTexts:
    mplsInSegmentTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentTable.setDescription("This table contains a collection of incoming segments to an LSR.")
_MplsInSegmentEntry_Object = MibTableRow
mplsInSegmentEntry = _MplsInSegmentEntry_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1)
)
mplsInSegmentEntry.setIndexNames(
    (0, "MPLS-LSR-MIB", "mplsInSegmentIfIndex"),
    (0, "MPLS-LSR-MIB", "mplsInSegmentLabel"),
)
if mibBuilder.loadTexts:
    mplsInSegmentEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentEntry.setDescription("An entry in this table represents one incoming segment. An entry can be created by a network administrator or an SNMP agent, or an MPLS signaling protocol. The creator of the entry is denoted by mplsInSegmentOwner. An entry in this table is indexed by the ifIndex of the incoming interface and the (top) label.")
_MplsInSegmentIfIndex_Type = InterfaceIndexOrZero
_MplsInSegmentIfIndex_Object = MibTableColumn
mplsInSegmentIfIndex = _MplsInSegmentIfIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 1),
    _MplsInSegmentIfIndex_Type()
)
mplsInSegmentIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsInSegmentIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentIfIndex.setDescription("This is a unique index for an entry in the MplsInSegmentTable. This value represents the interface index for the incoming MPLS interface. A value of zero represents an incoming label from the per-platform label space. In this case, the mplsInSegmentLabel is interpreted to be an MPLS-type label.")
_MplsInSegmentLabel_Type = MplsLabel
_MplsInSegmentLabel_Object = MibTableColumn
mplsInSegmentLabel = _MplsInSegmentLabel_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 2),
    _MplsInSegmentLabel_Type()
)
mplsInSegmentLabel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsInSegmentLabel.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentLabel.setDescription("The incoming label for this segment.")


class _MplsInSegmentNPop_Type(Integer32):
    """Custom type mplsInSegmentNPop based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsInSegmentNPop_Type.__name__ = "Integer32"
_MplsInSegmentNPop_Object = MibTableColumn
mplsInSegmentNPop = _MplsInSegmentNPop_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 3),
    _MplsInSegmentNPop_Type()
)
mplsInSegmentNPop.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsInSegmentNPop.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentNPop.setDescription("The number of labels to pop from the incoming packet. Normally only the top label is popped from the packet and used for all switching decisions for that packet. Note that technologies which do not support label popping should set this value to its default value of 1.")


class _MplsInSegmentAddrFamily_Type(AddressFamilyNumbers):
    """Custom type mplsInSegmentAddrFamily based on AddressFamilyNumbers"""
    defaultValue = 0


_MplsInSegmentAddrFamily_Type.__name__ = "AddressFamilyNumbers"
_MplsInSegmentAddrFamily_Object = MibTableColumn
mplsInSegmentAddrFamily = _MplsInSegmentAddrFamily_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 4),
    _MplsInSegmentAddrFamily_Type()
)
mplsInSegmentAddrFamily.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsInSegmentAddrFamily.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentAddrFamily.setDescription("The IANA address family [IANAFamily] of the incoming packet. A value of other(0) indicates that the family type is either unknown or undefined.")


class _MplsInSegmentXCIndex_Type(Integer32):
    """Custom type mplsInSegmentXCIndex based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsInSegmentXCIndex_Type.__name__ = "Integer32"
_MplsInSegmentXCIndex_Object = MibTableColumn
mplsInSegmentXCIndex = _MplsInSegmentXCIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 5),
    _MplsInSegmentXCIndex_Type()
)
mplsInSegmentXCIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentXCIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentXCIndex.setDescription("Index into mplsXCTable which identifies which cross- connect entry this segment is part of. A value of zero indicates that this entry is not referred to by any cross-connect entry. When a cross-connect entry is created which this in-segment is a part of, this object is automatically updated to reflect the value of mplsXCIndex of that cross-connect entry.")


class _MplsInSegmentOwner_Type(MplsObjectOwner):
    """Custom type mplsInSegmentOwner based on MplsObjectOwner"""
    defaultValue = 6


_MplsInSegmentOwner_Type.__name__ = "MplsObjectOwner"
_MplsInSegmentOwner_Object = MibTableColumn
mplsInSegmentOwner = _MplsInSegmentOwner_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 6),
    _MplsInSegmentOwner_Type()
)
mplsInSegmentOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsInSegmentOwner.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentOwner.setDescription("Denotes the entity that created and is responsible for managing this segment.")
_MplsInSegmentTrafficParamPtr_Type = RowPointer
_MplsInSegmentTrafficParamPtr_Object = MibTableColumn
mplsInSegmentTrafficParamPtr = _MplsInSegmentTrafficParamPtr_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 7),
    _MplsInSegmentTrafficParamPtr_Type()
)
mplsInSegmentTrafficParamPtr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsInSegmentTrafficParamPtr.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentTrafficParamPtr.setDescription("This variable represents a pointer to the traffic parameter specification for this in-segment. This value may point at an entry in the mplsTrafficParamTable to indicate which mplsTrafficParamEntry is to be assigned to this segment. This value may optionally point at an externally defined traffic parameter specification table. A value of zero-dot-zero indicates best-effort treatment. By having the same value of this object, two or more segments can indicate resource sharing.")
_MplsInSegmentRowStatus_Type = RowStatus
_MplsInSegmentRowStatus_Object = MibTableColumn
mplsInSegmentRowStatus = _MplsInSegmentRowStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 8),
    _MplsInSegmentRowStatus_Type()
)
mplsInSegmentRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsInSegmentRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table.")
_MplsInSegmentStorageType_Type = StorageType
_MplsInSegmentStorageType_Object = MibTableColumn
mplsInSegmentStorageType = _MplsInSegmentStorageType_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 9),
    _MplsInSegmentStorageType_Type()
)
mplsInSegmentStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsInSegmentStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentStorageType.setDescription("This variable indicates the storage type for this object.")


class _MplsInSegmentAdminStatus_Type(Integer32):
    """Custom type mplsInSegmentAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_MplsInSegmentAdminStatus_Type.__name__ = "Integer32"
_MplsInSegmentAdminStatus_Object = MibTableColumn
mplsInSegmentAdminStatus = _MplsInSegmentAdminStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 10),
    _MplsInSegmentAdminStatus_Type()
)
mplsInSegmentAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsInSegmentAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentAdminStatus.setDescription("This value is used to represent the managers desired operational status of this segment.")


class _MplsInSegmentOperStatus_Type(Integer32):
    """Custom type mplsInSegmentOperStatus based on Integer32"""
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
        *(("up", 1),
          ("down", 2),
          ("testing", 3),
          ("unknown", 4),
          ("dormant", 5),
          ("notPresent", 6),
          ("lowerLayerDown", 7))
    )


_MplsInSegmentOperStatus_Type.__name__ = "Integer32"
_MplsInSegmentOperStatus_Object = MibTableColumn
mplsInSegmentOperStatus = _MplsInSegmentOperStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 3, 1, 11),
    _MplsInSegmentOperStatus_Type()
)
mplsInSegmentOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentOperStatus.setDescription("This value represents the actual operational status of this segment.")
_MplsInSegmentPerfTable_Object = MibTable
mplsInSegmentPerfTable = _MplsInSegmentPerfTable_Object(
    (1, 3, 6, 1, 3, 96, 1, 4)
)
if mibBuilder.loadTexts:
    mplsInSegmentPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentPerfTable.setDescription("This table contains statistical information for incoming MPLS segments to an LSR.")
_MplsInSegmentPerfEntry_Object = MibTableRow
mplsInSegmentPerfEntry = _MplsInSegmentPerfEntry_Object(
    (1, 3, 6, 1, 3, 96, 1, 4, 1)
)
if mibBuilder.loadTexts:
    mplsInSegmentPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentPerfEntry.setDescription("An entry in this table contains statistical information about one incoming segment which was configured in the mplsInSegmentTable. The counters in this entry should behave in a manner similar to that of the interface.")
_MplsInSegmentOctets_Type = Counter32
_MplsInSegmentOctets_Object = MibTableColumn
mplsInSegmentOctets = _MplsInSegmentOctets_Object(
    (1, 3, 6, 1, 3, 96, 1, 4, 1, 1),
    _MplsInSegmentOctets_Type()
)
mplsInSegmentOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentOctets.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentOctets.setDescription("This value represents the total number of octets received by this segment.")
_MplsInSegmentPackets_Type = Counter32
_MplsInSegmentPackets_Object = MibTableColumn
mplsInSegmentPackets = _MplsInSegmentPackets_Object(
    (1, 3, 6, 1, 3, 96, 1, 4, 1, 2),
    _MplsInSegmentPackets_Type()
)
mplsInSegmentPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentPackets.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentPackets.setDescription("Total number of packets received by this segment.")
_MplsInSegmentErrors_Type = Counter32
_MplsInSegmentErrors_Object = MibTableColumn
mplsInSegmentErrors = _MplsInSegmentErrors_Object(
    (1, 3, 6, 1, 3, 96, 1, 4, 1, 3),
    _MplsInSegmentErrors_Type()
)
mplsInSegmentErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentErrors.setDescription("The number of errored packets received on this segment.")
_MplsInSegmentDiscards_Type = Counter32
_MplsInSegmentDiscards_Object = MibTableColumn
mplsInSegmentDiscards = _MplsInSegmentDiscards_Object(
    (1, 3, 6, 1, 3, 96, 1, 4, 1, 4),
    _MplsInSegmentDiscards_Type()
)
mplsInSegmentDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentDiscards.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentDiscards.setDescription("The number of labeled packets received on this in- segment, which were chosen to be discarded even though no errors had been detected to prevent their being transmitted. One possible reason for discarding such a labeled packet could be to free up buffer space.")
_MplsInSegmentHCOctets_Type = Counter64
_MplsInSegmentHCOctets_Object = MibTableColumn
mplsInSegmentHCOctets = _MplsInSegmentHCOctets_Object(
    (1, 3, 6, 1, 3, 96, 1, 4, 1, 5),
    _MplsInSegmentHCOctets_Type()
)
mplsInSegmentHCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentHCOctets.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentHCOctets.setDescription("The total number of octets received. This is the 64 bit version of mplsInSegmentOctets.")
_MplsInSegmentPerfDiscontinuityTime_Type = TimeStamp
_MplsInSegmentPerfDiscontinuityTime_Object = MibTableColumn
mplsInSegmentPerfDiscontinuityTime = _MplsInSegmentPerfDiscontinuityTime_Object(
    (1, 3, 6, 1, 3, 96, 1, 4, 1, 6),
    _MplsInSegmentPerfDiscontinuityTime_Type()
)
mplsInSegmentPerfDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentPerfDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentPerfDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this segment's Counter32 or Counter64 suffered a discontinuity. If no such discontinuities have occurred since the last re- initialization of the local management subsystem, then this object contains a zero value.")


class _MplsOutSegmentIndexNext_Type(Integer32):
    """Custom type mplsOutSegmentIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsOutSegmentIndexNext_Type.__name__ = "Integer32"
_MplsOutSegmentIndexNext_Object = MibScalar
mplsOutSegmentIndexNext = _MplsOutSegmentIndexNext_Object(
    (1, 3, 6, 1, 3, 96, 1, 5),
    _MplsOutSegmentIndexNext_Type()
)
mplsOutSegmentIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentIndexNext.setDescription("This object contains the next appropriate value to be used for mplsOutSegmentIndex when creating entries in the mplsOutSegmentTable. If the number of unassigned entries is exhausted, this object will take on the value of 0. To obtain the mplsOutSegmentIndex value for a new entry, the manager must first issue a management protocol retrieval operation to obtain the current value of this object. The agent should modify the value to reflect the next unassigned index after each retrieval operation. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_MplsOutSegmentTable_Object = MibTable
mplsOutSegmentTable = _MplsOutSegmentTable_Object(
    (1, 3, 6, 1, 3, 96, 1, 6)
)
if mibBuilder.loadTexts:
    mplsOutSegmentTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentTable.setDescription("This table contains a representation of the outgoing segments from an LSR.")
_MplsOutSegmentEntry_Object = MibTableRow
mplsOutSegmentEntry = _MplsOutSegmentEntry_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1)
)
mplsOutSegmentEntry.setIndexNames(
    (0, "MPLS-LSR-MIB", "mplsOutSegmentIndex"),
)
if mibBuilder.loadTexts:
    mplsOutSegmentEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentEntry.setDescription("An entry in this table represents one outgoing segment. An entry can be created by a network administrator or an SNMP agent, or an MPLS signaling protocol. The object mplsOutSegmentOwner indicates the creator of this entry.")


class _MplsOutSegmentIndex_Type(Integer32):
    """Custom type mplsOutSegmentIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsOutSegmentIndex_Type.__name__ = "Integer32"
_MplsOutSegmentIndex_Object = MibTableColumn
mplsOutSegmentIndex = _MplsOutSegmentIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 1),
    _MplsOutSegmentIndex_Type()
)
mplsOutSegmentIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsOutSegmentIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentIndex.setDescription("This value contains a unique index for this row. While a value of 0 is not valid as an index for this row it can be supplied as a valid value to index mplsXCTable to access entries for which no out- segment has been configured.")
_MplsOutSegmentIfIndex_Type = InterfaceIndex
_MplsOutSegmentIfIndex_Object = MibTableColumn
mplsOutSegmentIfIndex = _MplsOutSegmentIfIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 2),
    _MplsOutSegmentIfIndex_Type()
)
mplsOutSegmentIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentIfIndex.setDescription("This value contains the interface index of the outgoing interface.")
_MplsOutSegmentPushTopLabel_Type = TruthValue
_MplsOutSegmentPushTopLabel_Object = MibTableColumn
mplsOutSegmentPushTopLabel = _MplsOutSegmentPushTopLabel_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 3),
    _MplsOutSegmentPushTopLabel_Type()
)
mplsOutSegmentPushTopLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentPushTopLabel.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentPushTopLabel.setDescription("This value indicates whether or not a top label should be pushed onto the outgoing packet's label stack. The value of this variable must be set to true if the outgoing interface does not support pop- and-go (for example an ATM interface) or if it is a tunnel origination. Note that it is considered an error in the case that mplsOutSegmentPushTopLabel is set to false, but the cross-connect entry which refers to this out-segment has a non-zero mplsLabelStackIndex. The LSR MUST ensure that this situation does not happen ")
_MplsOutSegmentTopLabel_Type = MplsLabel
_MplsOutSegmentTopLabel_Object = MibTableColumn
mplsOutSegmentTopLabel = _MplsOutSegmentTopLabel_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 4),
    _MplsOutSegmentTopLabel_Type()
)
mplsOutSegmentTopLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentTopLabel.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentTopLabel.setDescription("If mplsOutSegmentPushTopLabel is true then this represents the label that should be pushed onto the top of the outgoing packet's label stack.")


class _MplsOutSegmentNextHopIpAddrType_Type(InetAddressType):
    """Custom type mplsOutSegmentNextHopIpAddrType based on InetAddressType"""
    defaultValue = 0


_MplsOutSegmentNextHopIpAddrType_Type.__name__ = "InetAddressType"
_MplsOutSegmentNextHopIpAddrType_Object = MibTableColumn
mplsOutSegmentNextHopIpAddrType = _MplsOutSegmentNextHopIpAddrType_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 5),
    _MplsOutSegmentNextHopIpAddrType_Type()
)
mplsOutSegmentNextHopIpAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentNextHopIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentNextHopIpAddrType.setDescription("Indicates whether the next hop address is IPv4 or IPv6. Note that a value of unknown (0) is valid only when the outgoing interface is of type point-to- point.")
_MplsOutSegmentNextHopIpv4Addr_Type = InetAddressIPv4
_MplsOutSegmentNextHopIpv4Addr_Object = MibTableColumn
mplsOutSegmentNextHopIpv4Addr = _MplsOutSegmentNextHopIpv4Addr_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 6),
    _MplsOutSegmentNextHopIpv4Addr_Type()
)
mplsOutSegmentNextHopIpv4Addr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentNextHopIpv4Addr.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentNextHopIpv4Addr.setDescription("IPv4 Address of the next hop. Its value is significant only when mplsOutSegmentNextHopIpAddrType is ipV4 (1), otherwise it should return a value of 0.")
_MplsOutSegmentNextHopIpv6Addr_Type = InetAddressIPv6
_MplsOutSegmentNextHopIpv6Addr_Object = MibTableColumn
mplsOutSegmentNextHopIpv6Addr = _MplsOutSegmentNextHopIpv6Addr_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 7),
    _MplsOutSegmentNextHopIpv6Addr_Type()
)
mplsOutSegmentNextHopIpv6Addr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentNextHopIpv6Addr.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentNextHopIpv6Addr.setDescription("IPv6 address of the next hop. Its value is significant only when mplsOutSegmentNextHopIpAddrType is ipV6 (2), otherwise it should return a value of 0.")


class _MplsOutSegmentXCIndex_Type(Integer32):
    """Custom type mplsOutSegmentXCIndex based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsOutSegmentXCIndex_Type.__name__ = "Integer32"
_MplsOutSegmentXCIndex_Object = MibTableColumn
mplsOutSegmentXCIndex = _MplsOutSegmentXCIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 8),
    _MplsOutSegmentXCIndex_Type()
)
mplsOutSegmentXCIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentXCIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentXCIndex.setDescription("Index into mplsXCTable which identifies which cross- connect entry this segment is part of. A value of zero indicates that this entry is not referred to by any cross-connect entry. When a cross-connect entry is created which this out-segment is a part of, this object is automatically updated to reflect the value of mplsXCIndex of that cross-connect entry.")


class _MplsOutSegmentOwner_Type(MplsObjectOwner):
    """Custom type mplsOutSegmentOwner based on MplsObjectOwner"""
    defaultValue = 6


_MplsOutSegmentOwner_Type.__name__ = "MplsObjectOwner"
_MplsOutSegmentOwner_Object = MibTableColumn
mplsOutSegmentOwner = _MplsOutSegmentOwner_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 9),
    _MplsOutSegmentOwner_Type()
)
mplsOutSegmentOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentOwner.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentOwner.setDescription("Denotes the entity which created and is responsible for managing this segment.")
_MplsOutSegmentTrafficParamPtr_Type = RowPointer
_MplsOutSegmentTrafficParamPtr_Object = MibTableColumn
mplsOutSegmentTrafficParamPtr = _MplsOutSegmentTrafficParamPtr_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 10),
    _MplsOutSegmentTrafficParamPtr_Type()
)
mplsOutSegmentTrafficParamPtr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentTrafficParamPtr.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentTrafficParamPtr.setDescription("This variable represents a pointer to the traffic parameter specification for this out-segment. This value may point at an entry in the mplsTrafficParamTable to indicate which mplsTrafficParamEntry is to be assigned to this segment. This value may optionally point at an externally defined traffic parameter specification table. A value of zero-dot-zero indicates best- effort treatment. By having the same value of this object, two or more segments can indicate resource sharing.")
_MplsOutSegmentRowStatus_Type = RowStatus
_MplsOutSegmentRowStatus_Object = MibTableColumn
mplsOutSegmentRowStatus = _MplsOutSegmentRowStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 11),
    _MplsOutSegmentRowStatus_Type()
)
mplsOutSegmentRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentRowStatus.setDescription("For creating, modifying, and deleting this row.")
_MplsOutSegmentStorageType_Type = StorageType
_MplsOutSegmentStorageType_Object = MibTableColumn
mplsOutSegmentStorageType = _MplsOutSegmentStorageType_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 12),
    _MplsOutSegmentStorageType_Type()
)
mplsOutSegmentStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentStorageType.setDescription("This variable indicates the storage type for this object.")


class _MplsOutSegmentAdminStatus_Type(Integer32):
    """Custom type mplsOutSegmentAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_MplsOutSegmentAdminStatus_Type.__name__ = "Integer32"
_MplsOutSegmentAdminStatus_Object = MibTableColumn
mplsOutSegmentAdminStatus = _MplsOutSegmentAdminStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 13),
    _MplsOutSegmentAdminStatus_Type()
)
mplsOutSegmentAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsOutSegmentAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentAdminStatus.setDescription("The desired operational status of this segment.")


class _MplsOutSegmentOperStatus_Type(Integer32):
    """Custom type mplsOutSegmentOperStatus based on Integer32"""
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
        *(("up", 1),
          ("down", 2),
          ("testing", 3),
          ("unknown", 4),
          ("dormant", 5),
          ("notPresent", 6),
          ("lowerLayerDown", 7))
    )


_MplsOutSegmentOperStatus_Type.__name__ = "Integer32"
_MplsOutSegmentOperStatus_Object = MibTableColumn
mplsOutSegmentOperStatus = _MplsOutSegmentOperStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 6, 1, 14),
    _MplsOutSegmentOperStatus_Type()
)
mplsOutSegmentOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentOperStatus.setDescription("The actual operational status of this segment.")
_MplsOutSegmentPerfTable_Object = MibTable
mplsOutSegmentPerfTable = _MplsOutSegmentPerfTable_Object(
    (1, 3, 6, 1, 3, 96, 1, 7)
)
if mibBuilder.loadTexts:
    mplsOutSegmentPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentPerfTable.setDescription("This table contains statistical information about outgoing segments from an LSR. The counters in this entry should behave in a manner similar to that of the interface.")
_MplsOutSegmentPerfEntry_Object = MibTableRow
mplsOutSegmentPerfEntry = _MplsOutSegmentPerfEntry_Object(
    (1, 3, 6, 1, 3, 96, 1, 7, 1)
)
if mibBuilder.loadTexts:
    mplsOutSegmentPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentPerfEntry.setDescription("An entry in this table contains statistical information about one outgoing segment configured in mplsOutSegmentTable.")
_MplsOutSegmentOctets_Type = Counter32
_MplsOutSegmentOctets_Object = MibTableColumn
mplsOutSegmentOctets = _MplsOutSegmentOctets_Object(
    (1, 3, 6, 1, 3, 96, 1, 7, 1, 1),
    _MplsOutSegmentOctets_Type()
)
mplsOutSegmentOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentOctets.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentOctets.setDescription("This value contains the total number of octets sent on this segment.")
_MplsOutSegmentPackets_Type = Counter32
_MplsOutSegmentPackets_Object = MibTableColumn
mplsOutSegmentPackets = _MplsOutSegmentPackets_Object(
    (1, 3, 6, 1, 3, 96, 1, 7, 1, 2),
    _MplsOutSegmentPackets_Type()
)
mplsOutSegmentPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentPackets.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentPackets.setDescription("This value contains the total number of packets sent on this segment.")
_MplsOutSegmentErrors_Type = Counter32
_MplsOutSegmentErrors_Object = MibTableColumn
mplsOutSegmentErrors = _MplsOutSegmentErrors_Object(
    (1, 3, 6, 1, 3, 96, 1, 7, 1, 3),
    _MplsOutSegmentErrors_Type()
)
mplsOutSegmentErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentErrors.setDescription("Number of packets that could not be sent due to errors on this segment.")
_MplsOutSegmentDiscards_Type = Counter32
_MplsOutSegmentDiscards_Object = MibTableColumn
mplsOutSegmentDiscards = _MplsOutSegmentDiscards_Object(
    (1, 3, 6, 1, 3, 96, 1, 7, 1, 4),
    _MplsOutSegmentDiscards_Type()
)
mplsOutSegmentDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentDiscards.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentDiscards.setDescription("The number of labeled packets received on this out- segment, which were chosen to be discarded even though no errors had been detected to prevent their being transmitted. One possible reason for discarding such a labeled packet could be to free up buffer space.")
_MplsOutSegmentHCOctets_Type = Counter64
_MplsOutSegmentHCOctets_Object = MibTableColumn
mplsOutSegmentHCOctets = _MplsOutSegmentHCOctets_Object(
    (1, 3, 6, 1, 3, 96, 1, 7, 1, 5),
    _MplsOutSegmentHCOctets_Type()
)
mplsOutSegmentHCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentHCOctets.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentHCOctets.setDescription("Total number of octets sent. This is the 64 bit version of mplsOutSegmentOctets.")
_MplsOutSegmentPerfDiscontinuityTime_Type = TimeStamp
_MplsOutSegmentPerfDiscontinuityTime_Object = MibTableColumn
mplsOutSegmentPerfDiscontinuityTime = _MplsOutSegmentPerfDiscontinuityTime_Object(
    (1, 3, 6, 1, 3, 96, 1, 7, 1, 6),
    _MplsOutSegmentPerfDiscontinuityTime_Type()
)
mplsOutSegmentPerfDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentPerfDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentPerfDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this segment's Counter32 or Counter64 suffered a discontinuity. If no such discontinuities have occurred since the last re- initialization of the local management subsystem, then this object contains a zero value.")


class _MplsXCIndexNext_Type(Integer32):
    """Custom type mplsXCIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsXCIndexNext_Type.__name__ = "Integer32"
_MplsXCIndexNext_Object = MibScalar
mplsXCIndexNext = _MplsXCIndexNext_Object(
    (1, 3, 6, 1, 3, 96, 1, 8),
    _MplsXCIndexNext_Type()
)
mplsXCIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsXCIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCIndexNext.setDescription("This object contains an appropriate value to be used for mplsXCIndex when creating entries in the mplsXCTable. The value 0 indicates that no unassigned entries are available. To obtain the value of mplsXCIndex for a new entry in the mplsXCTable, the manager issues a management protocol retrieval operation to obtain the current value of mplsXCIndex. After each retrieval operation, the agent should modify the value to reflect the next unassigned index. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_MplsXCTable_Object = MibTable
mplsXCTable = _MplsXCTable_Object(
    (1, 3, 6, 1, 3, 96, 1, 9)
)
if mibBuilder.loadTexts:
    mplsXCTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCTable.setDescription("This table specifies information for switching between LSP segments. It supports point-to-point, point-to-multipoint and multipoint-to-point connections. mplsLabelStackTable specifies the label stack information for a cross-connect LSR and is referred to from mplsXCTable.")
_MplsXCEntry_Object = MibTableRow
mplsXCEntry = _MplsXCEntry_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1)
)
mplsXCEntry.setIndexNames(
    (0, "MPLS-LSR-MIB", "mplsXCIndex"),
    (0, "MPLS-LSR-MIB", "mplsInSegmentIfIndex"),
    (0, "MPLS-LSR-MIB", "mplsInSegmentLabel"),
    (0, "MPLS-LSR-MIB", "mplsOutSegmentIndex"),
)
if mibBuilder.loadTexts:
    mplsXCEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCEntry.setDescription("A row in this table represents one cross-connect entry. The following objects index it: - cross-connect index mplsXCIndex that uniquely identifies a group of cross-connect entries - interface index of the in-segment, mplsInSegmentIfIndex - incoming label(s), mplsInSegmentLabel - out-segment index, mplsOutSegmentIndex Originating LSPs: These are represented by using the special combination of values mplsInSegmentIfIndex=0 and mplsInSegmentLabel=0 as indexes. In this case the mplsOutSegmentIndex MUST be non-zero. Terminating LSPs: These are represented by using the special value mplsOutSegmentIndex=0 as index. Special labels: Entries indexed by reserved MPLS label values 0 through 15 imply terminating LSPs and MUST have mplsOutSegmentIfIndex = 0. Note that situations where LSPs are terminated with incoming label equal to 0, should have mplsInSegmentIfIndex = 0 as well, but can be distinguished from originating LSPs because the mplsOutSegmentIfIndex = 0. The mplsOutSegmentIfIndex MUST only be set to 0 in cases of terminating LSPs. An entry can be created by a network administrator or by an SNMP agent as instructed by an MPLS signaling protocol.")


class _MplsXCIndex_Type(Integer32):
    """Custom type mplsXCIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsXCIndex_Type.__name__ = "Integer32"
_MplsXCIndex_Object = MibTableColumn
mplsXCIndex = _MplsXCIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1, 1),
    _MplsXCIndex_Type()
)
mplsXCIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsXCIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCIndex.setDescription("Primary index for the row identifying a group of cross-connect segments.")
_MplsXCLspId_Type = MplsLSPID
_MplsXCLspId_Object = MibTableColumn
mplsXCLspId = _MplsXCLspId_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1, 2),
    _MplsXCLspId_Type()
)
mplsXCLspId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsXCLspId.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCLspId.setDescription("This value identifies the label switched path that this cross-connect entry belongs to.")


class _MplsXCLabelStackIndex_Type(Integer32):
    """Custom type mplsXCLabelStackIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsXCLabelStackIndex_Type.__name__ = "Integer32"
_MplsXCLabelStackIndex_Object = MibTableColumn
mplsXCLabelStackIndex = _MplsXCLabelStackIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1, 3),
    _MplsXCLabelStackIndex_Type()
)
mplsXCLabelStackIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsXCLabelStackIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCLabelStackIndex.setDescription("Primary index into mplsLabelStackTable identifying a stack of labels to be pushed beneath the top label. Note that the top label identified by the out- segment ensures that all the components of a multipoint-to-point connection have the same outgoing label. A value of 0 indicates that no labels are to be stacked beneath the top label.")


class _MplsXCIsPersistent_Type(TruthValue):
    """Custom type mplsXCIsPersistent based on TruthValue"""
    defaultValue = 2


_MplsXCIsPersistent_Type.__name__ = "TruthValue"
_MplsXCIsPersistent_Object = MibTableColumn
mplsXCIsPersistent = _MplsXCIsPersistent_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1, 4),
    _MplsXCIsPersistent_Type()
)
mplsXCIsPersistent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsXCIsPersistent.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCIsPersistent.setDescription("Denotes whether or not this cross-connect entry and associated in- and out-segments should be restored automatically after failures. This value MUST be set to false in cases where this cross-connect entry was created by a signaling protocol.")
_MplsXCOwner_Type = MplsObjectOwner
_MplsXCOwner_Object = MibTableColumn
mplsXCOwner = _MplsXCOwner_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1, 5),
    _MplsXCOwner_Type()
)
mplsXCOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsXCOwner.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCOwner.setDescription("Denotes the entity that created and is responsible for managing this cross-connect.")
_MplsXCRowStatus_Type = RowStatus
_MplsXCRowStatus_Object = MibTableColumn
mplsXCRowStatus = _MplsXCRowStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1, 6),
    _MplsXCRowStatus_Type()
)
mplsXCRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsXCRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCRowStatus.setDescription("For creating, modifying, and deleting this row.")
_MplsXCStorageType_Type = StorageType
_MplsXCStorageType_Object = MibTableColumn
mplsXCStorageType = _MplsXCStorageType_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1, 7),
    _MplsXCStorageType_Type()
)
mplsXCStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsXCStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCStorageType.setDescription("Defines the storage type for this object.")


class _MplsXCAdminStatus_Type(Integer32):
    """Custom type mplsXCAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_MplsXCAdminStatus_Type.__name__ = "Integer32"
_MplsXCAdminStatus_Object = MibTableColumn
mplsXCAdminStatus = _MplsXCAdminStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1, 8),
    _MplsXCAdminStatus_Type()
)
mplsXCAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsXCAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCAdminStatus.setDescription("The desired operational status of this segment.")


class _MplsXCOperStatus_Type(Integer32):
    """Custom type mplsXCOperStatus based on Integer32"""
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
        *(("up", 1),
          ("down", 2),
          ("testing", 3),
          ("unknown", 4),
          ("dormant", 5),
          ("notPresent", 6),
          ("lowerLayerDown", 7))
    )


_MplsXCOperStatus_Type.__name__ = "Integer32"
_MplsXCOperStatus_Object = MibTableColumn
mplsXCOperStatus = _MplsXCOperStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 9, 1, 9),
    _MplsXCOperStatus_Type()
)
mplsXCOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsXCOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCOperStatus.setDescription("The actual operational status of this cross- connect.")


class _MplsMaxLabelStackDepth_Type(Integer32):
    """Custom type mplsMaxLabelStackDepth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsMaxLabelStackDepth_Type.__name__ = "Integer32"
_MplsMaxLabelStackDepth_Object = MibScalar
mplsMaxLabelStackDepth = _MplsMaxLabelStackDepth_Object(
    (1, 3, 6, 1, 3, 96, 1, 10),
    _MplsMaxLabelStackDepth_Type()
)
mplsMaxLabelStackDepth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsMaxLabelStackDepth.setStatus("current")
if mibBuilder.loadTexts:
    mplsMaxLabelStackDepth.setDescription("The maximum stack depth supported by this LSR.")


class _MplsLabelStackIndexNext_Type(Integer32):
    """Custom type mplsLabelStackIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsLabelStackIndexNext_Type.__name__ = "Integer32"
_MplsLabelStackIndexNext_Object = MibScalar
mplsLabelStackIndexNext = _MplsLabelStackIndexNext_Object(
    (1, 3, 6, 1, 3, 96, 1, 11),
    _MplsLabelStackIndexNext_Type()
)
mplsLabelStackIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLabelStackIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsLabelStackIndexNext.setDescription("This object contains an appropriate value to be used for mplsLabelStackIndex when creating entries in the mplsLabelStackTable. The value 0 indicates that no unassigned entries are available. To obtain an mplsLabelStackIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. After each retrieval operation, the agent should modify the value to reflect the next unassigned index. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_MplsLabelStackTable_Object = MibTable
mplsLabelStackTable = _MplsLabelStackTable_Object(
    (1, 3, 6, 1, 3, 96, 1, 12)
)
if mibBuilder.loadTexts:
    mplsLabelStackTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLabelStackTable.setDescription("This table specifies the label stack to be pushed onto a packet, beneath the top label. Entries into this table are referred to from mplsXCTable.")
_MplsLabelStackEntry_Object = MibTableRow
mplsLabelStackEntry = _MplsLabelStackEntry_Object(
    (1, 3, 6, 1, 3, 96, 1, 12, 1)
)
mplsLabelStackEntry.setIndexNames(
    (0, "MPLS-LSR-MIB", "mplsLabelStackIndex"),
    (0, "MPLS-LSR-MIB", "mplsLabelStackLabelIndex"),
)
if mibBuilder.loadTexts:
    mplsLabelStackEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLabelStackEntry.setDescription("An entry in this table represents one label which is to be pushed onto an outgoing packet, beneath the top label. An entry can be created by a network administrator or by an SNMP agent as instructed by an MPLS signaling protocol.")


class _MplsLabelStackIndex_Type(Integer32):
    """Custom type mplsLabelStackIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsLabelStackIndex_Type.__name__ = "Integer32"
_MplsLabelStackIndex_Object = MibTableColumn
mplsLabelStackIndex = _MplsLabelStackIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 12, 1, 1),
    _MplsLabelStackIndex_Type()
)
mplsLabelStackIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLabelStackIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLabelStackIndex.setDescription("Primary index for this row identifying a stack of labels to be pushed on an outgoing packet, beneath the top label.")


class _MplsLabelStackLabelIndex_Type(Integer32):
    """Custom type mplsLabelStackLabelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsLabelStackLabelIndex_Type.__name__ = "Integer32"
_MplsLabelStackLabelIndex_Object = MibTableColumn
mplsLabelStackLabelIndex = _MplsLabelStackLabelIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 12, 1, 2),
    _MplsLabelStackLabelIndex_Type()
)
mplsLabelStackLabelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLabelStackLabelIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLabelStackLabelIndex.setDescription("Secondary index for this row identifying one label of the stack. Note that an entry with a smaller mplsLabelStackLabelIndex would refer to a label higher up the label stack and would be popped at a downstream LSR before a label represented by a higher mplsLabelStackLabelIndex at a downstream LSR.")
_MplsLabelStackLabel_Type = MplsLabel
_MplsLabelStackLabel_Object = MibTableColumn
mplsLabelStackLabel = _MplsLabelStackLabel_Object(
    (1, 3, 6, 1, 3, 96, 1, 12, 1, 3),
    _MplsLabelStackLabel_Type()
)
mplsLabelStackLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLabelStackLabel.setStatus("current")
if mibBuilder.loadTexts:
    mplsLabelStackLabel.setDescription("The label to pushed.")
_MplsLabelStackRowStatus_Type = RowStatus
_MplsLabelStackRowStatus_Object = MibTableColumn
mplsLabelStackRowStatus = _MplsLabelStackRowStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 12, 1, 4),
    _MplsLabelStackRowStatus_Type()
)
mplsLabelStackRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLabelStackRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLabelStackRowStatus.setDescription("For creating, modifying, and deleting this row.")
_MplsLabelStackStorageType_Type = StorageType
_MplsLabelStackStorageType_Object = MibTableColumn
mplsLabelStackStorageType = _MplsLabelStackStorageType_Object(
    (1, 3, 6, 1, 3, 96, 1, 12, 1, 5),
    _MplsLabelStackStorageType_Type()
)
mplsLabelStackStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLabelStackStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLabelStackStorageType.setDescription("Defines the storage type for this object.")


class _MplsTrafficParamIndexNext_Type(Integer32):
    """Custom type mplsTrafficParamIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsTrafficParamIndexNext_Type.__name__ = "Integer32"
_MplsTrafficParamIndexNext_Object = MibScalar
mplsTrafficParamIndexNext = _MplsTrafficParamIndexNext_Object(
    (1, 3, 6, 1, 3, 96, 1, 13),
    _MplsTrafficParamIndexNext_Type()
)
mplsTrafficParamIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTrafficParamIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamIndexNext.setDescription("This object contains an appropriate value which will be used for mplsTrafficParamIndex when creating entries in the mplsTrafficParamTable. The value 0 indicates that no unassigned entries are available. To obtain the mplsTrafficParamIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. After each retrieval operation, the agent should modify the value to reflect the next unassigned index. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_MplsTrafficParamTable_Object = MibTable
mplsTrafficParamTable = _MplsTrafficParamTable_Object(
    (1, 3, 6, 1, 3, 96, 1, 14)
)
if mibBuilder.loadTexts:
    mplsTrafficParamTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamTable.setDescription("This table specifies the Traffic Parameter objects for in and out-segments.")
_MplsTrafficParamEntry_Object = MibTableRow
mplsTrafficParamEntry = _MplsTrafficParamEntry_Object(
    (1, 3, 6, 1, 3, 96, 1, 14, 1)
)
mplsTrafficParamEntry.setIndexNames(
    (0, "MPLS-LSR-MIB", "mplsTrafficParamIndex"),
)
if mibBuilder.loadTexts:
    mplsTrafficParamEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamEntry.setDescription("An entry in this table represents the TrafficParam objects for one or more in or out segments. A single entry can be pointed to by multiple segments indicating resource sharing.")


class _MplsTrafficParamIndex_Type(Integer32):
    """Custom type mplsTrafficParamIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsTrafficParamIndex_Type.__name__ = "Integer32"
_MplsTrafficParamIndex_Object = MibTableColumn
mplsTrafficParamIndex = _MplsTrafficParamIndex_Object(
    (1, 3, 6, 1, 3, 96, 1, 14, 1, 1),
    _MplsTrafficParamIndex_Type()
)
mplsTrafficParamIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTrafficParamIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamIndex.setDescription("Uniquely identifies this row of the table. Note that zero represents an invalid index.")
_MplsTrafficParamMaxRate_Type = MplsBitRate
_MplsTrafficParamMaxRate_Object = MibTableColumn
mplsTrafficParamMaxRate = _MplsTrafficParamMaxRate_Object(
    (1, 3, 6, 1, 3, 96, 1, 14, 1, 2),
    _MplsTrafficParamMaxRate_Type()
)
mplsTrafficParamMaxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTrafficParamMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamMaxRate.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    mplsTrafficParamMaxRate.setDescription("Maximum rate in kilobits/second.")
_MplsTrafficParamMeanRate_Type = MplsBitRate
_MplsTrafficParamMeanRate_Object = MibTableColumn
mplsTrafficParamMeanRate = _MplsTrafficParamMeanRate_Object(
    (1, 3, 6, 1, 3, 96, 1, 14, 1, 3),
    _MplsTrafficParamMeanRate_Type()
)
mplsTrafficParamMeanRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTrafficParamMeanRate.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamMeanRate.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    mplsTrafficParamMeanRate.setDescription("Mean rate in kilobits/second.")
_MplsTrafficParamMaxBurstSize_Type = MplsBurstSize
_MplsTrafficParamMaxBurstSize_Object = MibTableColumn
mplsTrafficParamMaxBurstSize = _MplsTrafficParamMaxBurstSize_Object(
    (1, 3, 6, 1, 3, 96, 1, 14, 1, 4),
    _MplsTrafficParamMaxBurstSize_Type()
)
mplsTrafficParamMaxBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTrafficParamMaxBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamMaxBurstSize.setUnits("bytes")
if mibBuilder.loadTexts:
    mplsTrafficParamMaxBurstSize.setDescription("Maximum burst size in bytes.")
_MplsTrafficParamRowStatus_Type = RowStatus
_MplsTrafficParamRowStatus_Object = MibTableColumn
mplsTrafficParamRowStatus = _MplsTrafficParamRowStatus_Object(
    (1, 3, 6, 1, 3, 96, 1, 14, 1, 5),
    _MplsTrafficParamRowStatus_Type()
)
mplsTrafficParamRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTrafficParamRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamRowStatus.setDescription("For creating, modifying, and deleting this row.")
_MplsTrafficParamStorageType_Type = StorageType
_MplsTrafficParamStorageType_Object = MibTableColumn
mplsTrafficParamStorageType = _MplsTrafficParamStorageType_Object(
    (1, 3, 6, 1, 3, 96, 1, 14, 1, 6),
    _MplsTrafficParamStorageType_Type()
)
mplsTrafficParamStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTrafficParamStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamStorageType.setDescription("The storage type for this object.")


class _MplsInSegmentTrapEnable_Type(TruthValue):
    """Custom type mplsInSegmentTrapEnable based on TruthValue"""
    defaultValue = 2


_MplsInSegmentTrapEnable_Type.__name__ = "TruthValue"
_MplsInSegmentTrapEnable_Object = MibScalar
mplsInSegmentTrapEnable = _MplsInSegmentTrapEnable_Object(
    (1, 3, 6, 1, 3, 96, 1, 15),
    _MplsInSegmentTrapEnable_Type()
)
mplsInSegmentTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsInSegmentTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentTrapEnable.setDescription("If this object is true, then it enables the generation of mplsInSegmentUp and mplsInSegmentDown traps, otherwise these traps are not emitted.")


class _MplsOutSegmentTrapEnable_Type(TruthValue):
    """Custom type mplsOutSegmentTrapEnable based on TruthValue"""
    defaultValue = 2


_MplsOutSegmentTrapEnable_Type.__name__ = "TruthValue"
_MplsOutSegmentTrapEnable_Object = MibScalar
mplsOutSegmentTrapEnable = _MplsOutSegmentTrapEnable_Object(
    (1, 3, 6, 1, 3, 96, 1, 16),
    _MplsOutSegmentTrapEnable_Type()
)
mplsOutSegmentTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsOutSegmentTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentTrapEnable.setDescription("If this object is true, then it enables the generation of mplsOutSegmentUp and mplsOutSegmentDown traps, otherwise these traps are not emitted.")


class _MplsXCTrapEnable_Type(TruthValue):
    """Custom type mplsXCTrapEnable based on TruthValue"""
    defaultValue = 2


_MplsXCTrapEnable_Type.__name__ = "TruthValue"
_MplsXCTrapEnable_Object = MibScalar
mplsXCTrapEnable = _MplsXCTrapEnable_Object(
    (1, 3, 6, 1, 3, 96, 1, 17),
    _MplsXCTrapEnable_Type()
)
mplsXCTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsXCTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCTrapEnable.setDescription("If this object is true, then it enables the generation of mplsXCUp and mplsXCDown traps, otherwise these traps are not emitted.")
_MplsLsrNotifications_ObjectIdentity = ObjectIdentity
mplsLsrNotifications = _MplsLsrNotifications_ObjectIdentity(
    (1, 3, 6, 1, 3, 96, 2)
)
_MplsLsrConformance_ObjectIdentity = ObjectIdentity
mplsLsrConformance = _MplsLsrConformance_ObjectIdentity(
    (1, 3, 6, 1, 3, 96, 3)
)
_MplsLsrGroups_ObjectIdentity = ObjectIdentity
mplsLsrGroups = _MplsLsrGroups_ObjectIdentity(
    (1, 3, 6, 1, 3, 96, 3, 1)
)
_MplsLsrCompliances_ObjectIdentity = ObjectIdentity
mplsLsrCompliances = _MplsLsrCompliances_ObjectIdentity(
    (1, 3, 6, 1, 3, 96, 3, 2)
)
mplsInterfaceConfEntry.registerAugmentions(
    ("MPLS-LSR-MIB",
     "mplsInterfacePerfEntry")
)
mplsInterfacePerfEntry.setIndexNames(*mplsInterfaceConfEntry.getIndexNames())
mplsInSegmentEntry.registerAugmentions(
    ("MPLS-LSR-MIB",
     "mplsInSegmentPerfEntry")
)
mplsInSegmentPerfEntry.setIndexNames(*mplsInSegmentEntry.getIndexNames())
mplsOutSegmentEntry.registerAugmentions(
    ("MPLS-LSR-MIB",
     "mplsOutSegmentPerfEntry")
)
mplsOutSegmentPerfEntry.setIndexNames(*mplsOutSegmentEntry.getIndexNames())

# Managed Objects groups

mplsInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 1)
)
mplsInterfaceGroup.setObjects(
      *(("MPLS-LSR-MIB", "mplsInterfaceLabelMinIn"),
        ("MPLS-LSR-MIB", "mplsInterfaceLabelMaxIn"),
        ("MPLS-LSR-MIB", "mplsInterfaceLabelMinOut"),
        ("MPLS-LSR-MIB", "mplsInterfaceLabelMaxOut"),
        ("MPLS-LSR-MIB", "mplsInterfaceTotalBandwidth"),
        ("MPLS-LSR-MIB", "mplsInterfaceAvailableBandwidth"),
        ("MPLS-LSR-MIB", "mplsInterfaceTotalBuffer"),
        ("MPLS-LSR-MIB", "mplsInterfaceAvailableBuffer"),
        ("MPLS-LSR-MIB", "mplsInterfaceLabelParticipationType"),
        ("MPLS-LSR-MIB", "mplsInterfaceConfStorageType"))
)
if mibBuilder.loadTexts:
    mplsInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsInterfaceGroup.setDescription("Collection of objects needed for MPLS interface configuration and performance information.")

mplsInSegmentGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 2)
)
mplsInSegmentGroup.setObjects(
      *(("MPLS-LSR-MIB", "mplsInSegmentNPop"),
        ("MPLS-LSR-MIB", "mplsInSegmentAddrFamily"),
        ("MPLS-LSR-MIB", "mplsInSegmentXCIndex"),
        ("MPLS-LSR-MIB", "mplsInSegmentOctets"),
        ("MPLS-LSR-MIB", "mplsInSegmentDiscards"),
        ("MPLS-LSR-MIB", "mplsInSegmentOwner"),
        ("MPLS-LSR-MIB", "mplsInSegmentAdminStatus"),
        ("MPLS-LSR-MIB", "mplsInSegmentOperStatus"),
        ("MPLS-LSR-MIB", "mplsInSegmentRowStatus"),
        ("MPLS-LSR-MIB", "mplsInSegmentTrapEnable"),
        ("MPLS-LSR-MIB", "mplsInSegmentStorageType"),
        ("MPLS-LSR-MIB", "mplsInSegmentTrafficParamPtr"))
)
if mibBuilder.loadTexts:
    mplsInSegmentGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentGroup.setDescription("Collection of objects needed to implement an in- segment.")

mplsOutSegmentGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 3)
)
mplsOutSegmentGroup.setObjects(
      *(("MPLS-LSR-MIB", "mplsOutSegmentIndexNext"),
        ("MPLS-LSR-MIB", "mplsOutSegmentIfIndex"),
        ("MPLS-LSR-MIB", "mplsOutSegmentPushTopLabel"),
        ("MPLS-LSR-MIB", "mplsOutSegmentTopLabel"),
        ("MPLS-LSR-MIB", "mplsOutSegmentNextHopIpAddrType"),
        ("MPLS-LSR-MIB", "mplsOutSegmentNextHopIpv4Addr"),
        ("MPLS-LSR-MIB", "mplsOutSegmentNextHopIpv6Addr"),
        ("MPLS-LSR-MIB", "mplsOutSegmentXCIndex"),
        ("MPLS-LSR-MIB", "mplsOutSegmentOwner"),
        ("MPLS-LSR-MIB", "mplsOutSegmentOctets"),
        ("MPLS-LSR-MIB", "mplsOutSegmentDiscards"),
        ("MPLS-LSR-MIB", "mplsOutSegmentErrors"),
        ("MPLS-LSR-MIB", "mplsOutSegmentAdminStatus"),
        ("MPLS-LSR-MIB", "mplsOutSegmentOperStatus"),
        ("MPLS-LSR-MIB", "mplsOutSegmentRowStatus"),
        ("MPLS-LSR-MIB", "mplsOutSegmentTrapEnable"),
        ("MPLS-LSR-MIB", "mplsOutSegmentStorageType"),
        ("MPLS-LSR-MIB", "mplsOutSegmentTrafficParamPtr"))
)
if mibBuilder.loadTexts:
    mplsOutSegmentGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentGroup.setDescription("Collection of objects needed to implement an out- segment.")

mplsXCGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 4)
)
mplsXCGroup.setObjects(
      *(("MPLS-LSR-MIB", "mplsXCIndexNext"),
        ("MPLS-LSR-MIB", "mplsXCLspId"),
        ("MPLS-LSR-MIB", "mplsXCLabelStackIndex"),
        ("MPLS-LSR-MIB", "mplsXCOwner"),
        ("MPLS-LSR-MIB", "mplsXCAdminStatus"),
        ("MPLS-LSR-MIB", "mplsXCOperStatus"),
        ("MPLS-LSR-MIB", "mplsXCRowStatus"),
        ("MPLS-LSR-MIB", "mplsXCTrapEnable"),
        ("MPLS-LSR-MIB", "mplsXCStorageType"))
)
if mibBuilder.loadTexts:
    mplsXCGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCGroup.setDescription("Collection of objects needed to implement a cross-connect entry.")

mplsPerfGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 5)
)
mplsPerfGroup.setObjects(
      *(("MPLS-LSR-MIB", "mplsInSegmentOctets"),
        ("MPLS-LSR-MIB", "mplsInSegmentPackets"),
        ("MPLS-LSR-MIB", "mplsInSegmentErrors"),
        ("MPLS-LSR-MIB", "mplsInSegmentDiscards"),
        ("MPLS-LSR-MIB", "mplsOutSegmentOctets"),
        ("MPLS-LSR-MIB", "mplsOutSegmentPackets"),
        ("MPLS-LSR-MIB", "mplsOutSegmentDiscards"),
        ("MPLS-LSR-MIB", "mplsInterfaceInLabelsUsed"),
        ("MPLS-LSR-MIB", "mplsInterfaceInPackets"),
        ("MPLS-LSR-MIB", "mplsInterfaceInDiscards"),
        ("MPLS-LSR-MIB", "mplsInterfaceFailedLabelLookup"),
        ("MPLS-LSR-MIB", "mplsInterfaceOutPackets"),
        ("MPLS-LSR-MIB", "mplsInterfaceOutDiscards"),
        ("MPLS-LSR-MIB", "mplsInterfaceOutFragments"),
        ("MPLS-LSR-MIB", "mplsInterfaceOutLabelsUsed"))
)
if mibBuilder.loadTexts:
    mplsPerfGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsPerfGroup.setDescription("Collection of objects providing performance information about an LSR.")

mplsHCInSegmentPerfGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 6)
)
mplsHCInSegmentPerfGroup.setObjects(
    ("MPLS-LSR-MIB", "mplsInSegmentHCOctets")
)
if mibBuilder.loadTexts:
    mplsHCInSegmentPerfGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsHCInSegmentPerfGroup.setDescription("Object(s) providing performance information specific to out-segments for which the object mplsInterfaceInOctets wraps around too quickly.")

mplsHCOutSegmentPerfGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 7)
)
mplsHCOutSegmentPerfGroup.setObjects(
    ("MPLS-LSR-MIB", "mplsOutSegmentHCOctets")
)
if mibBuilder.loadTexts:
    mplsHCOutSegmentPerfGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsHCOutSegmentPerfGroup.setDescription("Object(s) providing performance information specific to out-segments for which the object mplsInterfaceOutOctets wraps around too quickly.")

mplsTrafficParamGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 8)
)
mplsTrafficParamGroup.setObjects(
      *(("MPLS-LSR-MIB", "mplsTrafficParamIndexNext"),
        ("MPLS-LSR-MIB", "mplsTrafficParamMaxRate"),
        ("MPLS-LSR-MIB", "mplsTrafficParamMeanRate"),
        ("MPLS-LSR-MIB", "mplsTrafficParamMaxBurstSize"),
        ("MPLS-LSR-MIB", "mplsTrafficParamRowStatus"),
        ("MPLS-LSR-MIB", "mplsTrafficParamStorageType"))
)
if mibBuilder.loadTexts:
    mplsTrafficParamGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTrafficParamGroup.setDescription("Object(s) required for supporting QoS resource reservation.")

mplsXCIsPersistentGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 9)
)
mplsXCIsPersistentGroup.setObjects(
    ("MPLS-LSR-MIB", "mplsXCIsPersistent")
)
if mibBuilder.loadTexts:
    mplsXCIsPersistentGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCIsPersistentGroup.setDescription("Objects needed to support persistent cross- connects.")

mplsXCIsNotPersistentGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 10)
)
mplsXCIsNotPersistentGroup.setObjects(
    ("MPLS-LSR-MIB", "mplsXCIsPersistent")
)
if mibBuilder.loadTexts:
    mplsXCIsNotPersistentGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsXCIsNotPersistentGroup.setDescription("Objects needed to support non-persistent cross- connects.")

mplsLabelStackGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 11)
)
mplsLabelStackGroup.setObjects(
      *(("MPLS-LSR-MIB", "mplsLabelStackLabel"),
        ("MPLS-LSR-MIB", "mplsLabelStackRowStatus"),
        ("MPLS-LSR-MIB", "mplsLabelStackStorageType"),
        ("MPLS-LSR-MIB", "mplsMaxLabelStackDepth"),
        ("MPLS-LSR-MIB", "mplsLabelStackIndexNext"))
)
if mibBuilder.loadTexts:
    mplsLabelStackGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsLabelStackGroup.setDescription("Objects needed to support label stacking.")

mplsSegmentDiscontinuityGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 12)
)
mplsSegmentDiscontinuityGroup.setObjects(
      *(("MPLS-LSR-MIB", "mplsInSegmentPerfDiscontinuityTime"),
        ("MPLS-LSR-MIB", "mplsOutSegmentPerfDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    mplsSegmentDiscontinuityGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsSegmentDiscontinuityGroup.setDescription(" A collection of objects providing information specific to segment discontinuities..")


# Notification objects

mplsInSegmentUp = NotificationType(
    (1, 3, 6, 1, 3, 96, 2, 1)
)
mplsInSegmentUp.setObjects(
      *(("MPLS-LSR-MIB", "mplsInSegmentIfIndex"),
        ("MPLS-LSR-MIB", "mplsInSegmentLabel"),
        ("MPLS-LSR-MIB", "mplsInSegmentAdminStatus"),
        ("MPLS-LSR-MIB", "mplsInSegmentOperStatus"))
)
if mibBuilder.loadTexts:
    mplsInSegmentUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsInSegmentUp.setDescription("This notification is generated when a mplsInSegmentOperStatus object for one of the configured in-segments is about to leave the down state and transition into some other state (but not into the notPresent state). This other state is indicated by the included value of mplsInSegmentOperStatus.")

mplsInSegmentDown = NotificationType(
    (1, 3, 6, 1, 3, 96, 2, 2)
)
mplsInSegmentDown.setObjects(
      *(("MPLS-LSR-MIB", "mplsInSegmentIfIndex"),
        ("MPLS-LSR-MIB", "mplsInSegmentLabel"),
        ("MPLS-LSR-MIB", "mplsInSegmentAdminStatus"),
        ("MPLS-LSR-MIB", "mplsInSegmentOperStatus"))
)
if mibBuilder.loadTexts:
    mplsInSegmentDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsInSegmentDown.setDescription("This notification is generated when a mplsInSegmentOperStatus object for one of the configured in-segments is about to enter the down state from some other state (but not from the notPresent state). This other state is indicated by the included value of mplsInSegmentOperStatus.")

mplsOutSegmentUp = NotificationType(
    (1, 3, 6, 1, 3, 96, 2, 3)
)
mplsOutSegmentUp.setObjects(
      *(("MPLS-LSR-MIB", "mplsOutSegmentIndex"),
        ("MPLS-LSR-MIB", "mplsInSegmentAdminStatus"),
        ("MPLS-LSR-MIB", "mplsInSegmentOperStatus"))
)
if mibBuilder.loadTexts:
    mplsOutSegmentUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsOutSegmentUp.setDescription("This notification is generated when a mplsOutSegmentOperStatus object for one of the configured out-segments is about to leave the down state and transition into some other state (but not into the notPresent state). This other state is indicated by the included value of mplsOutSegmentOperStatus.")

mplsOutSegmentDown = NotificationType(
    (1, 3, 6, 1, 3, 96, 2, 4)
)
mplsOutSegmentDown.setObjects(
      *(("MPLS-LSR-MIB", "mplsOutSegmentIndex"),
        ("MPLS-LSR-MIB", "mplsInSegmentAdminStatus"),
        ("MPLS-LSR-MIB", "mplsInSegmentOperStatus"))
)
if mibBuilder.loadTexts:
    mplsOutSegmentDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsOutSegmentDown.setDescription("This notification is generated when a mplsOutSegmentOperStatus object for one of the configured out-segments is about to enter the down state from some other state (but not from the notPresent state). This other state is indicated by the included value of mplsOutSegmentOperStatus.")

mplsXCUp = NotificationType(
    (1, 3, 6, 1, 3, 96, 2, 5)
)
mplsXCUp.setObjects(
      *(("MPLS-LSR-MIB", "mplsXCIndex"),
        ("MPLS-LSR-MIB", "mplsInSegmentIfIndex"),
        ("MPLS-LSR-MIB", "mplsInSegmentLabel"),
        ("MPLS-LSR-MIB", "mplsOutSegmentIndex"),
        ("MPLS-LSR-MIB", "mplsXCAdminStatus"),
        ("MPLS-LSR-MIB", "mplsXCOperStatus"))
)
if mibBuilder.loadTexts:
    mplsXCUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsXCUp.setDescription("This notification is generated when a mplsXCOperStatus object for one of the configured cross-connect entries is about to leave the down state and transition into some other state (but not into the notPresent state). This other state is indicated by the included value of mplsXCOperStatus.")

mplsXCDown = NotificationType(
    (1, 3, 6, 1, 3, 96, 2, 6)
)
mplsXCDown.setObjects(
      *(("MPLS-LSR-MIB", "mplsXCIndex"),
        ("MPLS-LSR-MIB", "mplsInSegmentIfIndex"),
        ("MPLS-LSR-MIB", "mplsInSegmentLabel"),
        ("MPLS-LSR-MIB", "mplsOutSegmentIndex"),
        ("MPLS-LSR-MIB", "mplsXCAdminStatus"),
        ("MPLS-LSR-MIB", "mplsXCOperStatus"))
)
if mibBuilder.loadTexts:
    mplsXCDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsXCDown.setDescription("This notification is generated when a mplsXCOperStatus object for one of the configured cross-connect entries is about to enter the down state from some other state (but not from the notPresent state). This other state is indicated by the included value of mplsXCOperStatus.")


# Notifications groups

mplsLsrNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 3, 96, 3, 1, 13)
)
mplsLsrNotificationGroup.setObjects(
      *(("MPLS-LSR-MIB", "mplsInSegmentUp"),
        ("MPLS-LSR-MIB", "mplsInSegmentDown"),
        ("MPLS-LSR-MIB", "mplsOutSegmentUp"),
        ("MPLS-LSR-MIB", "mplsOutSegmentDown"),
        ("MPLS-LSR-MIB", "mplsXCUp"),
        ("MPLS-LSR-MIB", "mplsXCDown"))
)
if mibBuilder.loadTexts:
    mplsLsrNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLsrNotificationGroup.setDescription("Set of notifications implemented in this module. None is mandatory.")


# Agent capabilities


# Module compliance

mplsLsrModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 3, 96, 3, 2, 1)
)
mplsLsrModuleCompliance.setObjects(
      *(("MPLS-LSR-MIB", "mplsInSegmentGroup"),
        ("MPLS-LSR-MIB", "mplsOutSegmentGroup"),
        ("MPLS-LSR-MIB", "mplsXCGroup"),
        ("MPLS-LSR-MIB", "mplsInterfaceGroup"),
        ("MPLS-LSR-MIB", "mplsPerfGroup"),
        ("MPLS-LSR-MIB", "mplsSegmentDiscontinuityGroup"),
        ("MPLS-LSR-MIB", "mplsHCInSegmentPerfGroup"),
        ("MPLS-LSR-MIB", "mplsHCOutSegmentPerfGroup"),
        ("MPLS-LSR-MIB", "mplsTrafficParamGroup"),
        ("MPLS-LSR-MIB", "mplsXCIsPersistentGroup"),
        ("MPLS-LSR-MIB", "mplsXCIsNotPersistentGroup"))
)
if mibBuilder.loadTexts:
    mplsLsrModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLsrModuleCompliance.setDescription("Compliance statement for agents that support the MPLS LSR MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MPLS-LSR-MIB",
    **{"MplsLSPID": MplsLSPID,
       "MplsLabel": MplsLabel,
       "MplsBitRate": MplsBitRate,
       "MplsBurstSize": MplsBurstSize,
       "MplsBufferSize": MplsBufferSize,
       "MplsObjectOwner": MplsObjectOwner,
       "mplsLsrMIB": mplsLsrMIB,
       "mplsLsrObjects": mplsLsrObjects,
       "mplsInterfaceConfTable": mplsInterfaceConfTable,
       "mplsInterfaceConfEntry": mplsInterfaceConfEntry,
       "mplsInterfaceConfIndex": mplsInterfaceConfIndex,
       "mplsInterfaceLabelMinIn": mplsInterfaceLabelMinIn,
       "mplsInterfaceLabelMaxIn": mplsInterfaceLabelMaxIn,
       "mplsInterfaceLabelMinOut": mplsInterfaceLabelMinOut,
       "mplsInterfaceLabelMaxOut": mplsInterfaceLabelMaxOut,
       "mplsInterfaceTotalBandwidth": mplsInterfaceTotalBandwidth,
       "mplsInterfaceAvailableBandwidth": mplsInterfaceAvailableBandwidth,
       "mplsInterfaceTotalBuffer": mplsInterfaceTotalBuffer,
       "mplsInterfaceAvailableBuffer": mplsInterfaceAvailableBuffer,
       "mplsInterfaceLabelParticipationType": mplsInterfaceLabelParticipationType,
       "mplsInterfaceConfStorageType": mplsInterfaceConfStorageType,
       "mplsInterfacePerfTable": mplsInterfacePerfTable,
       "mplsInterfacePerfEntry": mplsInterfacePerfEntry,
       "mplsInterfaceInLabelsUsed": mplsInterfaceInLabelsUsed,
       "mplsInterfaceInPackets": mplsInterfaceInPackets,
       "mplsInterfaceInDiscards": mplsInterfaceInDiscards,
       "mplsInterfaceFailedLabelLookup": mplsInterfaceFailedLabelLookup,
       "mplsInterfaceOutLabelsUsed": mplsInterfaceOutLabelsUsed,
       "mplsInterfaceOutPackets": mplsInterfaceOutPackets,
       "mplsInterfaceOutDiscards": mplsInterfaceOutDiscards,
       "mplsInterfaceOutFragments": mplsInterfaceOutFragments,
       "mplsInSegmentTable": mplsInSegmentTable,
       "mplsInSegmentEntry": mplsInSegmentEntry,
       "mplsInSegmentIfIndex": mplsInSegmentIfIndex,
       "mplsInSegmentLabel": mplsInSegmentLabel,
       "mplsInSegmentNPop": mplsInSegmentNPop,
       "mplsInSegmentAddrFamily": mplsInSegmentAddrFamily,
       "mplsInSegmentXCIndex": mplsInSegmentXCIndex,
       "mplsInSegmentOwner": mplsInSegmentOwner,
       "mplsInSegmentTrafficParamPtr": mplsInSegmentTrafficParamPtr,
       "mplsInSegmentRowStatus": mplsInSegmentRowStatus,
       "mplsInSegmentStorageType": mplsInSegmentStorageType,
       "mplsInSegmentAdminStatus": mplsInSegmentAdminStatus,
       "mplsInSegmentOperStatus": mplsInSegmentOperStatus,
       "mplsInSegmentPerfTable": mplsInSegmentPerfTable,
       "mplsInSegmentPerfEntry": mplsInSegmentPerfEntry,
       "mplsInSegmentOctets": mplsInSegmentOctets,
       "mplsInSegmentPackets": mplsInSegmentPackets,
       "mplsInSegmentErrors": mplsInSegmentErrors,
       "mplsInSegmentDiscards": mplsInSegmentDiscards,
       "mplsInSegmentHCOctets": mplsInSegmentHCOctets,
       "mplsInSegmentPerfDiscontinuityTime": mplsInSegmentPerfDiscontinuityTime,
       "mplsOutSegmentIndexNext": mplsOutSegmentIndexNext,
       "mplsOutSegmentTable": mplsOutSegmentTable,
       "mplsOutSegmentEntry": mplsOutSegmentEntry,
       "mplsOutSegmentIndex": mplsOutSegmentIndex,
       "mplsOutSegmentIfIndex": mplsOutSegmentIfIndex,
       "mplsOutSegmentPushTopLabel": mplsOutSegmentPushTopLabel,
       "mplsOutSegmentTopLabel": mplsOutSegmentTopLabel,
       "mplsOutSegmentNextHopIpAddrType": mplsOutSegmentNextHopIpAddrType,
       "mplsOutSegmentNextHopIpv4Addr": mplsOutSegmentNextHopIpv4Addr,
       "mplsOutSegmentNextHopIpv6Addr": mplsOutSegmentNextHopIpv6Addr,
       "mplsOutSegmentXCIndex": mplsOutSegmentXCIndex,
       "mplsOutSegmentOwner": mplsOutSegmentOwner,
       "mplsOutSegmentTrafficParamPtr": mplsOutSegmentTrafficParamPtr,
       "mplsOutSegmentRowStatus": mplsOutSegmentRowStatus,
       "mplsOutSegmentStorageType": mplsOutSegmentStorageType,
       "mplsOutSegmentAdminStatus": mplsOutSegmentAdminStatus,
       "mplsOutSegmentOperStatus": mplsOutSegmentOperStatus,
       "mplsOutSegmentPerfTable": mplsOutSegmentPerfTable,
       "mplsOutSegmentPerfEntry": mplsOutSegmentPerfEntry,
       "mplsOutSegmentOctets": mplsOutSegmentOctets,
       "mplsOutSegmentPackets": mplsOutSegmentPackets,
       "mplsOutSegmentErrors": mplsOutSegmentErrors,
       "mplsOutSegmentDiscards": mplsOutSegmentDiscards,
       "mplsOutSegmentHCOctets": mplsOutSegmentHCOctets,
       "mplsOutSegmentPerfDiscontinuityTime": mplsOutSegmentPerfDiscontinuityTime,
       "mplsXCIndexNext": mplsXCIndexNext,
       "mplsXCTable": mplsXCTable,
       "mplsXCEntry": mplsXCEntry,
       "mplsXCIndex": mplsXCIndex,
       "mplsXCLspId": mplsXCLspId,
       "mplsXCLabelStackIndex": mplsXCLabelStackIndex,
       "mplsXCIsPersistent": mplsXCIsPersistent,
       "mplsXCOwner": mplsXCOwner,
       "mplsXCRowStatus": mplsXCRowStatus,
       "mplsXCStorageType": mplsXCStorageType,
       "mplsXCAdminStatus": mplsXCAdminStatus,
       "mplsXCOperStatus": mplsXCOperStatus,
       "mplsMaxLabelStackDepth": mplsMaxLabelStackDepth,
       "mplsLabelStackIndexNext": mplsLabelStackIndexNext,
       "mplsLabelStackTable": mplsLabelStackTable,
       "mplsLabelStackEntry": mplsLabelStackEntry,
       "mplsLabelStackIndex": mplsLabelStackIndex,
       "mplsLabelStackLabelIndex": mplsLabelStackLabelIndex,
       "mplsLabelStackLabel": mplsLabelStackLabel,
       "mplsLabelStackRowStatus": mplsLabelStackRowStatus,
       "mplsLabelStackStorageType": mplsLabelStackStorageType,
       "mplsTrafficParamIndexNext": mplsTrafficParamIndexNext,
       "mplsTrafficParamTable": mplsTrafficParamTable,
       "mplsTrafficParamEntry": mplsTrafficParamEntry,
       "mplsTrafficParamIndex": mplsTrafficParamIndex,
       "mplsTrafficParamMaxRate": mplsTrafficParamMaxRate,
       "mplsTrafficParamMeanRate": mplsTrafficParamMeanRate,
       "mplsTrafficParamMaxBurstSize": mplsTrafficParamMaxBurstSize,
       "mplsTrafficParamRowStatus": mplsTrafficParamRowStatus,
       "mplsTrafficParamStorageType": mplsTrafficParamStorageType,
       "mplsInSegmentTrapEnable": mplsInSegmentTrapEnable,
       "mplsOutSegmentTrapEnable": mplsOutSegmentTrapEnable,
       "mplsXCTrapEnable": mplsXCTrapEnable,
       "mplsLsrNotifications": mplsLsrNotifications,
       "mplsInSegmentUp": mplsInSegmentUp,
       "mplsInSegmentDown": mplsInSegmentDown,
       "mplsOutSegmentUp": mplsOutSegmentUp,
       "mplsOutSegmentDown": mplsOutSegmentDown,
       "mplsXCUp": mplsXCUp,
       "mplsXCDown": mplsXCDown,
       "mplsLsrConformance": mplsLsrConformance,
       "mplsLsrGroups": mplsLsrGroups,
       "mplsInterfaceGroup": mplsInterfaceGroup,
       "mplsInSegmentGroup": mplsInSegmentGroup,
       "mplsOutSegmentGroup": mplsOutSegmentGroup,
       "mplsXCGroup": mplsXCGroup,
       "mplsPerfGroup": mplsPerfGroup,
       "mplsHCInSegmentPerfGroup": mplsHCInSegmentPerfGroup,
       "mplsHCOutSegmentPerfGroup": mplsHCOutSegmentPerfGroup,
       "mplsTrafficParamGroup": mplsTrafficParamGroup,
       "mplsXCIsPersistentGroup": mplsXCIsPersistentGroup,
       "mplsXCIsNotPersistentGroup": mplsXCIsNotPersistentGroup,
       "mplsLabelStackGroup": mplsLabelStackGroup,
       "mplsSegmentDiscontinuityGroup": mplsSegmentDiscontinuityGroup,
       "mplsLsrNotificationGroup": mplsLsrNotificationGroup,
       "mplsLsrCompliances": mplsLsrCompliances,
       "mplsLsrModuleCompliance": mplsLsrModuleCompliance}
)
