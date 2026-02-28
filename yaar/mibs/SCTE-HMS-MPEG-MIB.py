# SNMP MIB module (SCTE-HMS-MPEG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\SCTE-HMS-MPEG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:38:26 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

(HePIDValue,
 ProgDataType) = mibBuilder.importSymbols(
    "SCTE-HMS-HEADENDIDENT-TC-MIB",
    "HePIDValue",
    "ProgDataType")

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
 enterprises,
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
    "enterprises",
    "iso")

(AutonomousType,
 DateAndTime,
 DisplayString,
 PhysAddress,
 RowPointer,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

heMpegCommonMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1)
)
if mibBuilder.loadTexts:
    heMpegCommonMIB.setRevisions(
        ("2008-10-03 17:00",
         "2008-10-03 06:49",
         "2008-10-03 01:35",
         "2008-10-03 00:00",
         "2008-02-04 17:00",
         "2007-12-17 17:00",
         "2007-10-03 17:00")
    )
if mibBuilder.loadTexts:
    heMpegCommonMIB.setLastUpdated("200810031700Z")
if mibBuilder.loadTexts:
    heMpegCommonMIB.setOrganization("SCTE HMS Subcommittee")
if mibBuilder.loadTexts:
    heMpegCommonMIB.setContactInfo("SCTE HMS Subcommittee, Chairman mailto:standards@scte.org ")
if mibBuilder.loadTexts:
    heMpegCommonMIB.setDescription("This MIB module is for representing MPEG equipment present in the headend and is supported by a SNMP agent. It defines both the MPEG input and output MIB objects for managing MPEG input and output transport streams, programs and elementary streams. It provides both input and output related statistics, as well as program mapping and video session information. All the tables, except mpegProgramMappingTable and mpegVideoSessionTable, capture and store the information related to active transport streams only. Optional MIB objects will have default values defined in this MIB file.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_MpegMIBObjects_ObjectIdentity = ObjectIdentity
mpegMIBObjects = _MpegMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1)
)
if mibBuilder.loadTexts:
    mpegMIBObjects.setStatus("current")
if mibBuilder.loadTexts:
    mpegMIBObjects.setDescription("This branch specifies the MPEG Common MIB objects that can be common to any device using MPEG.")
_MpegDigitalInputs_ObjectIdentity = ObjectIdentity
mpegDigitalInputs = _MpegDigitalInputs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1)
)
if mibBuilder.loadTexts:
    mpegDigitalInputs.setStatus("current")
if mibBuilder.loadTexts:
    mpegDigitalInputs.setDescription("This branch specifies the attributes of the incoming streams to the MPEG device.")
_MpegLossOfSignalTimeout_Type = Unsigned32
_MpegLossOfSignalTimeout_Object = MibScalar
mpegLossOfSignalTimeout = _MpegLossOfSignalTimeout_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 1),
    _MpegLossOfSignalTimeout_Type()
)
mpegLossOfSignalTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mpegLossOfSignalTimeout.setStatus("current")
if mibBuilder.loadTexts:
    mpegLossOfSignalTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    mpegLossOfSignalTimeout.setDescription("This object specifies the loss of signal timeout on any incoming stream.")
_MpegInputTSTable_Object = MibTable
mpegInputTSTable = _MpegInputTSTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2)
)
if mibBuilder.loadTexts:
    mpegInputTSTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSTable.setDescription("This table specifies the attributes of video sessions or SPTSs.")
_MpegInputTSEntry_Object = MibTableRow
mpegInputTSEntry = _MpegInputTSEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1)
)
mpegInputTSEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegInputTSIndex"),
)
if mibBuilder.loadTexts:
    mpegInputTSEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSEntry.setDescription("Each entry specifies the attributes of a transport stream (SPTS/MPTS).")
_MpegInputTSIndex_Type = Unsigned32
_MpegInputTSIndex_Object = MibTableColumn
mpegInputTSIndex = _MpegInputTSIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 1),
    _MpegInputTSIndex_Type()
)
mpegInputTSIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegInputTSIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSIndex.setDescription("The unique identifier of the Input TS.")


class _MpegInputTSType_Type(Integer32):
    """Custom type mpegInputTSType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("spts", 1),
          ("mpts", 2))
    )


_MpegInputTSType_Type.__name__ = "Integer32"
_MpegInputTSType_Object = MibTableColumn
mpegInputTSType = _MpegInputTSType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 2),
    _MpegInputTSType_Type()
)
mpegInputTSType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSType.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSType.setDescription("The type of stream, e.g., SPTS or MPTS.")


class _MpegInputTSConnectionType_Type(Integer32):
    """Custom type mpegInputTSConnectionType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("udp", 2))
    )


_MpegInputTSConnectionType_Type.__name__ = "Integer32"
_MpegInputTSConnectionType_Object = MibTableColumn
mpegInputTSConnectionType = _MpegInputTSConnectionType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 3),
    _MpegInputTSConnectionType_Type()
)
mpegInputTSConnectionType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSConnectionType.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSConnectionType.setDescription("The type of input flow of the stream. The value 'udp' indicates either unicast or multicast udp origination flows.")
_MpegInputTSConnection_Type = RowPointer
_MpegInputTSConnection_Object = MibTableColumn
mpegInputTSConnection = _MpegInputTSConnection_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 4),
    _MpegInputTSConnection_Type()
)
mpegInputTSConnection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSConnection.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSConnection.setDescription("The reference to the start of the data source table that feeds content to the input stream. For the Connection Type 'udp' this object contains the pointer to the first entry of the UDP Origination table Below is an example of the value expected for a Connection Type 'udp'. An input stream (mpegInputTSIndex = 8) is being feed by a udp Connection (mpegInputUdpOriginationIndex = 4) with 3 associated udp streams each one identified by mpegInputUdpOriginationId = 1,2,3. mpegInputTSEntry TSIndex ConnectionType Connection 1 1 <any> 2 1 <any> ... 8 1 mpegInputUdpOriginationIfIndex.4.3 9 2 <any> MpegInputUdpOriginationEntry UdpOriginationIndex UdpOriginationId 3 1,4,5 4 1,2,3 ...")
_MpegInputTSActiveConnection_Type = RowPointer
_MpegInputTSActiveConnection_Object = MibTableColumn
mpegInputTSActiveConnection = _MpegInputTSActiveConnection_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 5),
    _MpegInputTSActiveConnection_Type()
)
mpegInputTSActiveConnection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSActiveConnection.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSActiveConnection.setDescription("The reference to the instance of the data source that is feeding the input stream. For the Connection Type 'udp' this object contains the pointer to the UDP Origination table that the input Stream is using. Below is an example of the value expected for a Connection Type 'udp'. An input stream (mpegInputTSIndex = 8) is being feed by a udp Connection (mpegInputUdpOriginationIndex = 4) have associated 3 udp streams each one identified by mpegInputUdpOriginationId = 1,2,3. The Udp stream 3 is currently used by the input transport stream. mpegInputTSEntry TSIndex ConnectionType ActiveConnection 1 1 <any> 2 1 <any> ... 8 1 mpegInputUdpOriginationIfIndex.4.3 9 2 <any> MpegInputUdpOriginationEntry UdpOriginationIndex UdpOriginationId 3 1,4,5 4 1,2,3 ... Note in the example that the sub oid 4 (in mpegInputUdpOriginationIfIndex.4.3) represents the sub-oid that aggregates all the udp origination flows associated with the transport stream.")
_MpegInputTSPsiDetected_Type = TruthValue
_MpegInputTSPsiDetected_Object = MibTableColumn
mpegInputTSPsiDetected = _MpegInputTSPsiDetected_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 6),
    _MpegInputTSPsiDetected_Type()
)
mpegInputTSPsiDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSPsiDetected.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSPsiDetected.setDescription("A simple check that Program Specific Information has or has not been detected. The value 'true' indicates PSI was detected.")
_MpegInputTSStartTime_Type = DateAndTime
_MpegInputTSStartTime_Object = MibTableColumn
mpegInputTSStartTime = _MpegInputTSStartTime_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 7),
    _MpegInputTSStartTime_Type()
)
mpegInputTSStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSStartTime.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSStartTime.setDescription("Specifies the time the MPEG device started receiving the stream, i.e., the time the entry was added to the table.")
_MpegInputTSResourceAllocated_Type = TruthValue
_MpegInputTSResourceAllocated_Object = MibTableColumn
mpegInputTSResourceAllocated = _MpegInputTSResourceAllocated_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 8),
    _MpegInputTSResourceAllocated_Type()
)
mpegInputTSResourceAllocated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSResourceAllocated.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSResourceAllocated.setDescription("If true, all resources have been allocated for the stream.")
_MpegInputTSNumPrograms_Type = Unsigned32
_MpegInputTSNumPrograms_Object = MibTableColumn
mpegInputTSNumPrograms = _MpegInputTSNumPrograms_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 9),
    _MpegInputTSNumPrograms_Type()
)
mpegInputTSNumPrograms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSNumPrograms.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSNumPrograms.setDescription("The number of programs in the input transport stream.")
_MpegInputTSRate_Type = Unsigned32
_MpegInputTSRate_Object = MibTableColumn
mpegInputTSRate = _MpegInputTSRate_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 10),
    _MpegInputTSRate_Type()
)
mpegInputTSRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSRate.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSRate.setDescription("The data rate of the incoming program or SPTS.")
_MpegInputTSMaxRate_Type = Unsigned32
_MpegInputTSMaxRate_Object = MibTableColumn
mpegInputTSMaxRate = _MpegInputTSMaxRate_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 11),
    _MpegInputTSMaxRate_Type()
)
mpegInputTSMaxRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSMaxRate.setDescription("The maximum data rate of the incoming stream for either a variable or constant bit rate stream (VBR/CVR).")


class _MpegInputTSPatVersion_Type(Integer32):
    """Custom type mpegInputTSPatVersion based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 31),
    )


_MpegInputTSPatVersion_Type.__name__ = "Integer32"
_MpegInputTSPatVersion_Object = MibTableColumn
mpegInputTSPatVersion = _MpegInputTSPatVersion_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 12),
    _MpegInputTSPatVersion_Type()
)
mpegInputTSPatVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSPatVersion.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSPatVersion.setDescription("Program Association Table version of the transport stream. The value -1 means PAT version is not supported for input transport stream.")


class _MpegInputTSCatVersion_Type(Integer32):
    """Custom type mpegInputTSCatVersion based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 31),
    )


_MpegInputTSCatVersion_Type.__name__ = "Integer32"
_MpegInputTSCatVersion_Object = MibTableColumn
mpegInputTSCatVersion = _MpegInputTSCatVersion_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 13),
    _MpegInputTSCatVersion_Type()
)
mpegInputTSCatVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSCatVersion.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSCatVersion.setDescription("The Conditional Access Table version number of transport stream. The value -1 means CAT version is not supported for input transport stream.")
_MpegInputTSNitPid_Type = HePIDValue
_MpegInputTSNitPid_Object = MibTableColumn
mpegInputTSNitPid = _MpegInputTSNitPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 14),
    _MpegInputTSNitPid_Type()
)
mpegInputTSNitPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSNitPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSNitPid.setDescription("NIT PID of the input transport stream.")


class _MpegInputTSNumEmms_Type(Unsigned32):
    """Custom type mpegInputTSNumEmms based on Unsigned32"""
    defaultValue = 9999


_MpegInputTSNumEmms_Type.__name__ = "Unsigned32"
_MpegInputTSNumEmms_Object = MibTableColumn
mpegInputTSNumEmms = _MpegInputTSNumEmms_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 15),
    _MpegInputTSNumEmms_Type()
)
mpegInputTSNumEmms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSNumEmms.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSNumEmms.setDescription("The number of EMMs in the input stream. The default value 9999 means the device does not support encryption.")
_MpegInputTSTSID_Type = Unsigned32
_MpegInputTSTSID_Object = MibTableColumn
mpegInputTSTSID = _MpegInputTSTSID_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 16),
    _MpegInputTSTSID_Type()
)
mpegInputTSTSID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSTSID.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSTSID.setDescription("The input TSID of the transport stream. A valid TSID is of 16 bits length. If TSID is not supported, all 32-bits shall be set to 1.")


class _MpegInputTSLock_Type(Integer32):
    """Custom type mpegInputTSLock based on Integer32"""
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
        *(("locked", 1),
          ("notLocked", 2),
          ("intermittent", 3),
          ("notMonitored", 4))
    )


_MpegInputTSLock_Type.__name__ = "Integer32"
_MpegInputTSLock_Object = MibTableColumn
mpegInputTSLock = _MpegInputTSLock_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 2, 1, 17),
    _MpegInputTSLock_Type()
)
mpegInputTSLock.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSLock.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSLock.setDescription("Indicates the lock status of the transport stream. 'intermittent' means the transport stream is transitioning between lock and unlock state over a period of time. This condition is vendor-specific. 'notMonitored' means the device is not tracking the locking state.")
_MpegInputProgTable_Object = MibTable
mpegInputProgTable = _MpegInputProgTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3)
)
if mibBuilder.loadTexts:
    mpegInputProgTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgTable.setDescription("The table describing the PSI of each incoming program.")
_MpegInputProgEntry_Object = MibTableRow
mpegInputProgEntry = _MpegInputProgEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1)
)
mpegInputProgEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegInputTSIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegInputProgIndex"),
)
if mibBuilder.loadTexts:
    mpegInputProgEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgEntry.setDescription("Each entry specifies the parameters for each incoming program.")
_MpegInputProgIndex_Type = Unsigned32
_MpegInputProgIndex_Object = MibTableColumn
mpegInputProgIndex = _MpegInputProgIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 1),
    _MpegInputProgIndex_Type()
)
mpegInputProgIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegInputProgIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgIndex.setDescription("This object serves as the third index of this mib table. The index should uniquely identify a program given a transport stream index. In other words, it's unique within same transport stream.")
_MpegInputProgNo_Type = Unsigned32
_MpegInputProgNo_Object = MibTableColumn
mpegInputProgNo = _MpegInputProgNo_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 2),
    _MpegInputProgNo_Type()
)
mpegInputProgNo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgNo.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgNo.setDescription("This object specifies the identifier of the program present in the transport stream of the incoming video stream. This information is contained in PAT table.")


class _MpegInputProgPmtVersion_Type(Unsigned32):
    """Custom type mpegInputProgPmtVersion based on Unsigned32"""
    defaultValue = 0


_MpegInputProgPmtVersion_Type.__name__ = "Unsigned32"
_MpegInputProgPmtVersion_Object = MibTableColumn
mpegInputProgPmtVersion = _MpegInputProgPmtVersion_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 3),
    _MpegInputProgPmtVersion_Type()
)
mpegInputProgPmtVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgPmtVersion.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgPmtVersion.setDescription("This object specifies the PMT version of the program. It is a 5-bit unsigned integer. The default value of 0 means input program PMT version is no supported.")
_MpegInputProgPmtPid_Type = HePIDValue
_MpegInputProgPmtPid_Object = MibTableColumn
mpegInputProgPmtPid = _MpegInputProgPmtPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 4),
    _MpegInputProgPmtPid_Type()
)
mpegInputProgPmtPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgPmtPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgPmtPid.setDescription("PMT PID of the program.")
_MpegInputProgPcrPid_Type = HePIDValue
_MpegInputProgPcrPid_Object = MibTableColumn
mpegInputProgPcrPid = _MpegInputProgPcrPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 5),
    _MpegInputProgPcrPid_Type()
)
mpegInputProgPcrPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgPcrPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgPcrPid.setDescription("PCR PID of the program.")
_MpegInputProgEcmPid_Type = HePIDValue
_MpegInputProgEcmPid_Object = MibTableColumn
mpegInputProgEcmPid = _MpegInputProgEcmPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 6),
    _MpegInputProgEcmPid_Type()
)
mpegInputProgEcmPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgEcmPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgEcmPid.setDescription("This object specifies the ECM PID of the program.")
_MpegInputProgNumElems_Type = Unsigned32
_MpegInputProgNumElems_Object = MibTableColumn
mpegInputProgNumElems = _MpegInputProgNumElems_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 7),
    _MpegInputProgNumElems_Type()
)
mpegInputProgNumElems.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgNumElems.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgNumElems.setDescription("The number of elementary streams in the program.")


class _MpegInputProgNumEcms_Type(Unsigned32):
    """Custom type mpegInputProgNumEcms based on Unsigned32"""
    defaultValue = 9999


_MpegInputProgNumEcms_Type.__name__ = "Unsigned32"
_MpegInputProgNumEcms_Object = MibTableColumn
mpegInputProgNumEcms = _MpegInputProgNumEcms_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 8),
    _MpegInputProgNumEcms_Type()
)
mpegInputProgNumEcms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgNumEcms.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgNumEcms.setDescription("The number of ECMs for the program. The default value 9999 means the device does not support encryption.")


class _MpegInputProgCaDescr_Type(OctetString):
    """Custom type mpegInputProgCaDescr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_MpegInputProgCaDescr_Type.__name__ = "OctetString"
_MpegInputProgCaDescr_Object = MibTableColumn
mpegInputProgCaDescr = _MpegInputProgCaDescr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 9),
    _MpegInputProgCaDescr_Type()
)
mpegInputProgCaDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgCaDescr.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgCaDescr.setDescription("Conditional access descriptor is used to specify both system-wide conditional access management information such as EMMS and elementary stream-specific information such as ECMs. If any elementary stream is scrambled, a CA descriptor shall be present for the program containing that elementary stream. This object specifies the CA descriptor for this program. If the program does not have an associated CA descriptor, then this object has a zero-length string.")


class _MpegInputProgScte35Descr_Type(OctetString):
    """Custom type mpegInputProgScte35Descr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_MpegInputProgScte35Descr_Type.__name__ = "OctetString"
_MpegInputProgScte35Descr_Object = MibTableColumn
mpegInputProgScte35Descr = _MpegInputProgScte35Descr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 10),
    _MpegInputProgScte35Descr_Type()
)
mpegInputProgScte35Descr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgScte35Descr.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgScte35Descr.setDescription("SCTE 35 descriptor. If not present, a zero-length string is returned. This field is optional for some devices that supports large number of input programs due to the fact that extensive decoding can be resource intensive and effect scalability. A zero-length string is returned. ")


class _MpegInputProgScte18Descr_Type(OctetString):
    """Custom type mpegInputProgScte18Descr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_MpegInputProgScte18Descr_Type.__name__ = "OctetString"
_MpegInputProgScte18Descr_Object = MibTableColumn
mpegInputProgScte18Descr = _MpegInputProgScte18Descr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 3, 1, 11),
    _MpegInputProgScte18Descr_Type()
)
mpegInputProgScte18Descr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputProgScte18Descr.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgScte18Descr.setDescription("SCTE 18 descriptor. If not present, a zero-length string is returned. This field is optional for some devices that supports large number of input programs due to the fact that extensive decoding can be resource intensive and effect scalability. A zero-length string is returned. ")
_MpegProgESTable_Object = MibTable
mpegProgESTable = _MpegProgESTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 4)
)
if mibBuilder.loadTexts:
    mpegProgESTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgESTable.setDescription("This table contains information about the elementary streams in a program.")
_MpegProgESEntry_Object = MibTableRow
mpegProgESEntry = _MpegProgESEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 4, 1)
)
mpegProgESEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegInputTSIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegInputProgIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegProgESIndex"),
)
if mibBuilder.loadTexts:
    mpegProgESEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgESEntry.setDescription("A combination of mpegInputTSIndex, mpegInputProgIndex and mpegProgESIndex uniquely identifies an entry in the mpegProgESTable.")
_MpegProgESIndex_Type = Unsigned32
_MpegProgESIndex_Object = MibTableColumn
mpegProgESIndex = _MpegProgESIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 4, 1, 1),
    _MpegProgESIndex_Type()
)
mpegProgESIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegProgESIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgESIndex.setDescription("The unique index of the elementary stream.")
_MpegProgESPID_Type = Integer32
_MpegProgESPID_Object = MibTableColumn
mpegProgESPID = _MpegProgESPID_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 4, 1, 2),
    _MpegProgESPID_Type()
)
mpegProgESPID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegProgESPID.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgESPID.setDescription("This is the PID for each transport stream packet which carries the program element.")
_MpegProgESType_Type = ProgDataType
_MpegProgESType_Object = MibTableColumn
mpegProgESType = _MpegProgESType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 4, 1, 3),
    _MpegProgESType_Type()
)
mpegProgESType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegProgESType.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgESType.setDescription("The type of elementary stream(video, audio, or data) of the incoming video session received from the video server.")


class _MpegProgESCaDescr_Type(OctetString):
    """Custom type mpegProgESCaDescr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_MpegProgESCaDescr_Type.__name__ = "OctetString"
_MpegProgESCaDescr_Object = MibTableColumn
mpegProgESCaDescr = _MpegProgESCaDescr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 4, 1, 4),
    _MpegProgESCaDescr_Type()
)
mpegProgESCaDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegProgESCaDescr.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgESCaDescr.setDescription("CA descriptor associated with the elementary stream. If there is no CA descriptor for the elementary stream, then this object has a zero-length string.")


class _MpegProgESScte35Descr_Type(OctetString):
    """Custom type mpegProgESScte35Descr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_MpegProgESScte35Descr_Type.__name__ = "OctetString"
_MpegProgESScte35Descr_Object = MibTableColumn
mpegProgESScte35Descr = _MpegProgESScte35Descr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 4, 1, 5),
    _MpegProgESScte35Descr_Type()
)
mpegProgESScte35Descr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegProgESScte35Descr.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgESScte35Descr.setDescription("SCTE 35 descriptor. If not supported or present, a zero-length string is returned.")


class _MpegProgESScte18Descr_Type(OctetString):
    """Custom type mpegProgESScte18Descr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_MpegProgESScte18Descr_Type.__name__ = "OctetString"
_MpegProgESScte18Descr_Object = MibTableColumn
mpegProgESScte18Descr = _MpegProgESScte18Descr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 4, 1, 6),
    _MpegProgESScte18Descr_Type()
)
mpegProgESScte18Descr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegProgESScte18Descr.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgESScte18Descr.setDescription("SCTE 18 descriptor. If not supported or present, a zero-length string is returned.")
_MpegInputStatsTable_Object = MibTable
mpegInputStatsTable = _MpegInputStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5)
)
if mibBuilder.loadTexts:
    mpegInputStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsTable.setDescription("Stream statistics, SPTS or MPTS.")
_MpegInputStatsEntry_Object = MibTableRow
mpegInputStatsEntry = _MpegInputStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5, 1)
)
mpegInputStatsEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegInputTSIndex"),
)
if mibBuilder.loadTexts:
    mpegInputStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsEntry.setDescription("Each entry describes statistics for each Input TS.")


class _MpegInputStatsPcrJitter_Type(Integer32):
    """Custom type mpegInputStatsPcrJitter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_MpegInputStatsPcrJitter_Type.__name__ = "Integer32"
_MpegInputStatsPcrJitter_Object = MibTableColumn
mpegInputStatsPcrJitter = _MpegInputStatsPcrJitter_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5, 1, 1),
    _MpegInputStatsPcrJitter_Type()
)
mpegInputStatsPcrJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputStatsPcrJitter.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsPcrJitter.setUnits("nanoseconds")
if mibBuilder.loadTexts:
    mpegInputStatsPcrJitter.setDescription("This object stores the difference between the actual value of the PCR and its expected value. It is expressed in nanoseconds. This object is default to -1 if it's not supported.")


class _MpegInputStatsMaxPacketJitter_Type(Integer32):
    """Custom type mpegInputStatsMaxPacketJitter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_MpegInputStatsMaxPacketJitter_Type.__name__ = "Integer32"
_MpegInputStatsMaxPacketJitter_Object = MibTableColumn
mpegInputStatsMaxPacketJitter = _MpegInputStatsMaxPacketJitter_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5, 1, 2),
    _MpegInputStatsMaxPacketJitter_Type()
)
mpegInputStatsMaxPacketJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputStatsMaxPacketJitter.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsMaxPacketJitter.setUnits("milliseconds")
if mibBuilder.loadTexts:
    mpegInputStatsMaxPacketJitter.setDescription("This object stores the measurement of the maximum variation in arrival time or delay between individual packets. It is expressed in milliseconds. This object is default to -1 if it's not supported.")
_MpegInputStatsPcrPackets_Type = Counter32
_MpegInputStatsPcrPackets_Object = MibTableColumn
mpegInputStatsPcrPackets = _MpegInputStatsPcrPackets_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5, 1, 3),
    _MpegInputStatsPcrPackets_Type()
)
mpegInputStatsPcrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputStatsPcrPackets.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsPcrPackets.setDescription("This reflects the number of MPEG transport packets, having PCR, received for the stream.")
_MpegInputStatsNonPcrPackets_Type = Counter32
_MpegInputStatsNonPcrPackets_Object = MibTableColumn
mpegInputStatsNonPcrPackets = _MpegInputStatsNonPcrPackets_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5, 1, 4),
    _MpegInputStatsNonPcrPackets_Type()
)
mpegInputStatsNonPcrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputStatsNonPcrPackets.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsNonPcrPackets.setDescription("This reflects the number of MPEG transport packets, without PCR, received for the stream. ")
_MpegInputStatsUnexpectedPackets_Type = Counter32
_MpegInputStatsUnexpectedPackets_Object = MibTableColumn
mpegInputStatsUnexpectedPackets = _MpegInputStatsUnexpectedPackets_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5, 1, 5),
    _MpegInputStatsUnexpectedPackets_Type()
)
mpegInputStatsUnexpectedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputStatsUnexpectedPackets.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsUnexpectedPackets.setDescription("This reflects the number of transport packets whose PIDs are not expected.")
_MpegInputStatsContinuityErrors_Type = Counter32
_MpegInputStatsContinuityErrors_Object = MibTableColumn
mpegInputStatsContinuityErrors = _MpegInputStatsContinuityErrors_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5, 1, 6),
    _MpegInputStatsContinuityErrors_Type()
)
mpegInputStatsContinuityErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputStatsContinuityErrors.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsContinuityErrors.setDescription("Transport packets have continuity counters. Successive packets have contiguous values in the continuity counter. Continuity counter error occurs when the successive packets do not have contiguous value and discontinuity indicator is not set. This object reflects the number of continuity counter errors.")
_MpegInputStatsSyncLossPackets_Type = Counter32
_MpegInputStatsSyncLossPackets_Object = MibTableColumn
mpegInputStatsSyncLossPackets = _MpegInputStatsSyncLossPackets_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5, 1, 7),
    _MpegInputStatsSyncLossPackets_Type()
)
mpegInputStatsSyncLossPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputStatsSyncLossPackets.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsSyncLossPackets.setDescription("When a sync byte is missing in a MPEG packet this value is incremented. This value indicates the number of MPEG packets that had missing sync byte per stream.")
_MpegInputStatsPcrIntervalExceeds_Type = Counter32
_MpegInputStatsPcrIntervalExceeds_Object = MibTableColumn
mpegInputStatsPcrIntervalExceeds = _MpegInputStatsPcrIntervalExceeds_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 5, 1, 8),
    _MpegInputStatsPcrIntervalExceeds_Type()
)
mpegInputStatsPcrIntervalExceeds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputStatsPcrIntervalExceeds.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputStatsPcrIntervalExceeds.setDescription("Indicates the number of times that the interval between two successive PCR packets for any program in the transport stream exceeds 100 milliseconds.")
_MpegInputUdpOriginationTable_Object = MibTable
mpegInputUdpOriginationTable = _MpegInputUdpOriginationTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6)
)
if mibBuilder.loadTexts:
    mpegInputUdpOriginationTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationTable.setDescription("Specifies the UDP unicast or multicast flows of an input transport stram. For unicast it represents the UDP port and optionally destination IP address of the input TS origination UDP IP flow. for Multicast it represents the set of SSM multicast groups of the input TS origination UDP IP flow.")
_MpegInputUdpOriginationEntry_Object = MibTableRow
mpegInputUdpOriginationEntry = _MpegInputUdpOriginationEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1)
)
mpegInputUdpOriginationEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationId"),
)
if mibBuilder.loadTexts:
    mpegInputUdpOriginationEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationEntry.setDescription("Each entry specifies the IP UDP information of the input TS origination.")
_MpegInputUdpOriginationIndex_Type = Unsigned32
_MpegInputUdpOriginationIndex_Object = MibTableColumn
mpegInputUdpOriginationIndex = _MpegInputUdpOriginationIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 1),
    _MpegInputUdpOriginationIndex_Type()
)
mpegInputUdpOriginationIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationIndex.setDescription("The unique identifier of the UDP input TS origination information.")
_MpegInputUdpOriginationId_Type = Unsigned32
_MpegInputUdpOriginationId_Object = MibTableColumn
mpegInputUdpOriginationId = _MpegInputUdpOriginationId_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 2),
    _MpegInputUdpOriginationId_Type()
)
mpegInputUdpOriginationId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationId.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationId.setDescription("The unique identifier of each UDP IP flow associated with the input TS UDP origination.")
_MpegInputUdpOriginationIfIndex_Type = InterfaceIndex
_MpegInputUdpOriginationIfIndex_Object = MibTableColumn
mpegInputUdpOriginationIfIndex = _MpegInputUdpOriginationIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 3),
    _MpegInputUdpOriginationIfIndex_Type()
)
mpegInputUdpOriginationIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationIfIndex.setDescription("The interface index where the UDP flow is being received.")
_MpegInputUdpOriginationInetAddrType_Type = InetAddressType
_MpegInputUdpOriginationInetAddrType_Object = MibTableColumn
mpegInputUdpOriginationInetAddrType = _MpegInputUdpOriginationInetAddrType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 4),
    _MpegInputUdpOriginationInetAddrType_Type()
)
mpegInputUdpOriginationInetAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationInetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationInetAddrType.setDescription("The address type associated with input TS origination UDP IP flow. 'ipv4' and 'ipv6' are the only used types.")
_MpegInputUdpOriginationSrcInetAddr_Type = InetAddress
_MpegInputUdpOriginationSrcInetAddr_Object = MibTableColumn
mpegInputUdpOriginationSrcInetAddr = _MpegInputUdpOriginationSrcInetAddr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 5),
    _MpegInputUdpOriginationSrcInetAddr_Type()
)
mpegInputUdpOriginationSrcInetAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationSrcInetAddr.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationSrcInetAddr.setDescription("For Multicast it represents the Source Specific Multicast IP Address of the UDP IP flow. For unicast UDP IP flows is either the the IP source address of the IP flow or the all zeros address if unknown or irrelevant for the input TS.")
_MpegInputUdpOriginationDestInetAddr_Type = InetAddress
_MpegInputUdpOriginationDestInetAddr_Object = MibTableColumn
mpegInputUdpOriginationDestInetAddr = _MpegInputUdpOriginationDestInetAddr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 6),
    _MpegInputUdpOriginationDestInetAddr_Type()
)
mpegInputUdpOriginationDestInetAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationDestInetAddr.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationDestInetAddr.setDescription("For multicast it represents the group address of the SSM origination input TS. For unicast UDP IP flows is either the IP destination address of the udp flow or the all zeros address if unknown or irrelevant for the input TS.")
_MpegInputUdpOriginationDestPort_Type = InetPortNumber
_MpegInputUdpOriginationDestPort_Object = MibTableColumn
mpegInputUdpOriginationDestPort = _MpegInputUdpOriginationDestPort_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 7),
    _MpegInputUdpOriginationDestPort_Type()
)
mpegInputUdpOriginationDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationDestPort.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationDestPort.setDescription("The UDP destination port of the UDP IP flow of the input TS.")
_MpegInputUdpOriginationActive_Type = TruthValue
_MpegInputUdpOriginationActive_Object = MibTableColumn
mpegInputUdpOriginationActive = _MpegInputUdpOriginationActive_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 8),
    _MpegInputUdpOriginationActive_Type()
)
mpegInputUdpOriginationActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationActive.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationActive.setDescription("The activation state of the UDP flow. The value 'true' indicates the UDP flow data stream is being sensed or buffered for the input TS, independently of that flow being used for a video session. Otherwise the value 'false' is reported. For multicast UDP origination flows the value 'true' indicates the UDP flow was successfully joined.")
_MpegInputUdpOriginationPacketsDetected_Type = TruthValue
_MpegInputUdpOriginationPacketsDetected_Object = MibTableColumn
mpegInputUdpOriginationPacketsDetected = _MpegInputUdpOriginationPacketsDetected_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 9),
    _MpegInputUdpOriginationPacketsDetected_Type()
)
mpegInputUdpOriginationPacketsDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationPacketsDetected.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationPacketsDetected.setDescription("Indicates whether UDP flow packets are being detected. It is vendor dependent the determination if packets for a UDP flow are being detected.")
_MpegInputUdpOriginationRank_Type = Unsigned32
_MpegInputUdpOriginationRank_Object = MibTableColumn
mpegInputUdpOriginationRank = _MpegInputUdpOriginationRank_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 10),
    _MpegInputUdpOriginationRank_Type()
)
mpegInputUdpOriginationRank.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationRank.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationRank.setDescription("Indicates the Rank Priority used to determine the UDP flow selected for the input TS processing and Video Session assignments.")
_MpegInputUdpOriginationInputTSIndex_Type = Unsigned32
_MpegInputUdpOriginationInputTSIndex_Object = MibTableColumn
mpegInputUdpOriginationInputTSIndex = _MpegInputUdpOriginationInputTSIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 1, 6, 1, 11),
    _MpegInputUdpOriginationInputTSIndex_Type()
)
mpegInputUdpOriginationInputTSIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationInputTSIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputUdpOriginationInputTSIndex.setDescription("The mpegInputTSIndex that this entry is associated with")
_MpegOutputs_ObjectIdentity = ObjectIdentity
mpegOutputs = _MpegOutputs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2)
)
if mibBuilder.loadTexts:
    mpegOutputs.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputs.setDescription("This branch specifies the attributes of the output streams of the MPEG device.")
_MpegInsertPacketTable_Object = MibTable
mpegInsertPacketTable = _MpegInsertPacketTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    mpegInsertPacketTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketTable.setDescription("This table describes packet insertion information. Typical packets that are inserted at the RF output of a device are PSI, PSIP, and CVCT MPEG packets. These packets have their own PID. This table may be empty if the video device does not support packet insertion or do not have any packet insertion configured.")
_MpegInsertPacketEntry_Object = MibTableRow
mpegInsertPacketEntry = _MpegInsertPacketEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1, 1)
)
mpegInsertPacketEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegInsertPacketIndex"),
)
if mibBuilder.loadTexts:
    mpegInsertPacketEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketEntry.setDescription("An entry in the Packet Management Table.")


class _MpegInsertPacketIndex_Type(Unsigned32):
    """Custom type mpegInsertPacketIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65536),
    )


_MpegInsertPacketIndex_Type.__name__ = "Unsigned32"
_MpegInsertPacketIndex_Object = MibTableColumn
mpegInsertPacketIndex = _MpegInsertPacketIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1, 1, 1),
    _MpegInsertPacketIndex_Type()
)
mpegInsertPacketIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegInsertPacketIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketIndex.setDescription("Index of list of packets being inserted into all MPEG streams. This index is unique within the SNMP agent that may be managing multiple MPEG devices.")


class _MpegInsertPacketListId_Type(Unsigned32):
    """Custom type mpegInsertPacketListId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MpegInsertPacketListId_Type.__name__ = "Unsigned32"
_MpegInsertPacketListId_Object = MibTableColumn
mpegInsertPacketListId = _MpegInsertPacketListId_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1, 1, 2),
    _MpegInsertPacketListId_Type()
)
mpegInsertPacketListId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInsertPacketListId.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketListId.setDescription("Reference number of packets being inserted into MPEG stream.")
_MpegInsertPacketImmediateExecution_Type = TruthValue
_MpegInsertPacketImmediateExecution_Object = MibTableColumn
mpegInsertPacketImmediateExecution = _MpegInsertPacketImmediateExecution_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1, 1, 3),
    _MpegInsertPacketImmediateExecution_Type()
)
mpegInsertPacketImmediateExecution.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInsertPacketImmediateExecution.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketImmediateExecution.setDescription("If true, packet insertion starts immediately.")
_MpegInsertPacketStartTime_Type = DateAndTime
_MpegInsertPacketStartTime_Object = MibTableColumn
mpegInsertPacketStartTime = _MpegInsertPacketStartTime_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1, 1, 4),
    _MpegInsertPacketStartTime_Type()
)
mpegInsertPacketStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInsertPacketStartTime.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketStartTime.setDescription("Unix epoch start time for insertions (if Immediate Execution is false).")


class _MpegInsertPacketRepeat_Type(Integer32):
    """Custom type mpegInsertPacketRepeat based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("repeat", 1),
          ("oneTime", 2))
    )


_MpegInsertPacketRepeat_Type.__name__ = "Integer32"
_MpegInsertPacketRepeat_Object = MibTableColumn
mpegInsertPacketRepeat = _MpegInsertPacketRepeat_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1, 1, 5),
    _MpegInsertPacketRepeat_Type()
)
mpegInsertPacketRepeat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInsertPacketRepeat.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketRepeat.setDescription("Indicates whether the insert packet is one-time or repetitive.")
_MpegInsertPacketContinuousFlag_Type = TruthValue
_MpegInsertPacketContinuousFlag_Object = MibTableColumn
mpegInsertPacketContinuousFlag = _MpegInsertPacketContinuousFlag_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1, 1, 6),
    _MpegInsertPacketContinuousFlag_Type()
)
mpegInsertPacketContinuousFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInsertPacketContinuousFlag.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketContinuousFlag.setDescription("If true, packet will be sent periodically, until cancelled.")
_MpegInsertPacketRate_Type = Unsigned32
_MpegInsertPacketRate_Object = MibTableColumn
mpegInsertPacketRate = _MpegInsertPacketRate_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1, 1, 7),
    _MpegInsertPacketRate_Type()
)
mpegInsertPacketRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInsertPacketRate.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketRate.setUnits("milliseconds")
if mibBuilder.loadTexts:
    mpegInsertPacketRate.setDescription("Rate at which packet list should be inserted.")
_MpegInsertPacketDeviceIfIndex_Type = InterfaceIndex
_MpegInsertPacketDeviceIfIndex_Object = MibTableColumn
mpegInsertPacketDeviceIfIndex = _MpegInsertPacketDeviceIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 1, 1, 8),
    _MpegInsertPacketDeviceIfIndex_Type()
)
mpegInsertPacketDeviceIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInsertPacketDeviceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegInsertPacketDeviceIfIndex.setDescription("The ifIndex of the output device interface that the packet will be inserted at.")
_MpegOutputStatsTable_Object = MibTable
mpegOutputStatsTable = _MpegOutputStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 2)
)
if mibBuilder.loadTexts:
    mpegOutputStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputStatsTable.setDescription("The table specifies the diagnostic stats objects for the outputs transport stream of an MPEG device.")
_MpegOutputStatsEntry_Object = MibTableRow
mpegOutputStatsEntry = _MpegOutputStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 2, 1)
)
mpegOutputStatsEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegOutputTSIndex"),
)
if mibBuilder.loadTexts:
    mpegOutputStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputStatsEntry.setDescription("Each entry specifies the diagnostics for each output TS.")
_MpegOutputStatsDroppedPackets_Type = Counter32
_MpegOutputStatsDroppedPackets_Object = MibTableColumn
mpegOutputStatsDroppedPackets = _MpegOutputStatsDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 2, 1, 1),
    _MpegOutputStatsDroppedPackets_Type()
)
mpegOutputStatsDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputStatsDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputStatsDroppedPackets.setDescription("Number of MPEG packets dropped on this output transport stream.")
_MpegOutputStatsFifoOverflow_Type = Counter32
_MpegOutputStatsFifoOverflow_Object = MibTableColumn
mpegOutputStatsFifoOverflow = _MpegOutputStatsFifoOverflow_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 2, 1, 2),
    _MpegOutputStatsFifoOverflow_Type()
)
mpegOutputStatsFifoOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputStatsFifoOverflow.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputStatsFifoOverflow.setDescription("Number of FIFO overflows on this output transport stream.")
_MpegOutputStatsFifoUnderflow_Type = Counter32
_MpegOutputStatsFifoUnderflow_Object = MibTableColumn
mpegOutputStatsFifoUnderflow = _MpegOutputStatsFifoUnderflow_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 2, 1, 3),
    _MpegOutputStatsFifoUnderflow_Type()
)
mpegOutputStatsFifoUnderflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputStatsFifoUnderflow.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputStatsFifoUnderflow.setDescription("Number of FIFO underflows on this output transport stream.")
_MpegOutputStatsDataRate_Type = Unsigned32
_MpegOutputStatsDataRate_Object = MibTableColumn
mpegOutputStatsDataRate = _MpegOutputStatsDataRate_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 2, 1, 4),
    _MpegOutputStatsDataRate_Type()
)
mpegOutputStatsDataRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputStatsDataRate.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputStatsDataRate.setUnits("bps")
if mibBuilder.loadTexts:
    mpegOutputStatsDataRate.setDescription("Data rate for the content on this output transport stream.")
_MpegOutputStatsAvailableBandwidth_Type = Unsigned32
_MpegOutputStatsAvailableBandwidth_Object = MibTableColumn
mpegOutputStatsAvailableBandwidth = _MpegOutputStatsAvailableBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 2, 1, 5),
    _MpegOutputStatsAvailableBandwidth_Type()
)
mpegOutputStatsAvailableBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputStatsAvailableBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputStatsAvailableBandwidth.setUnits("bps")
if mibBuilder.loadTexts:
    mpegOutputStatsAvailableBandwidth.setDescription("Unused bandwidth on this port.")


class _MpegOutputStatsChannelUtilization_Type(Integer32):
    """Custom type mpegOutputStatsChannelUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 1000),
    )


_MpegOutputStatsChannelUtilization_Type.__name__ = "Integer32"
_MpegOutputStatsChannelUtilization_Object = MibTableColumn
mpegOutputStatsChannelUtilization = _MpegOutputStatsChannelUtilization_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 2, 1, 6),
    _MpegOutputStatsChannelUtilization_Type()
)
mpegOutputStatsChannelUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputStatsChannelUtilization.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputStatsChannelUtilization.setUnits("0.1 Percent")
if mibBuilder.loadTexts:
    mpegOutputStatsChannelUtilization.setDescription("The current utilization of a channel defined as (measured data rate / total bandwidth ) * 1000. If not applicable, a value of -1 is returned.")
_MpegOutputStatsTotalPackets_Type = Counter64
_MpegOutputStatsTotalPackets_Object = MibTableColumn
mpegOutputStatsTotalPackets = _MpegOutputStatsTotalPackets_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 2, 1, 7),
    _MpegOutputStatsTotalPackets_Type()
)
mpegOutputStatsTotalPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputStatsTotalPackets.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputStatsTotalPackets.setDescription("The total number of packets output for this transport stream since the start of the output stream.")
_MpegOutputTSTable_Object = MibTable
mpegOutputTSTable = _MpegOutputTSTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3)
)
if mibBuilder.loadTexts:
    mpegOutputTSTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSTable.setDescription("This table specifies the attributes of an outgoing transport stream SPTS or MPTS.")
_MpegOutputTSEntry_Object = MibTableRow
mpegOutputTSEntry = _MpegOutputTSEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1)
)
mpegOutputTSEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegOutputTSIndex"),
)
if mibBuilder.loadTexts:
    mpegOutputTSEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSEntry.setDescription("Each entry specifies the attributes of an output transport stream, SPTS or MPTS.")
_MpegOutputTSIndex_Type = Unsigned32
_MpegOutputTSIndex_Object = MibTableColumn
mpegOutputTSIndex = _MpegOutputTSIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 1),
    _MpegOutputTSIndex_Type()
)
mpegOutputTSIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegOutputTSIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSIndex.setDescription("Table index. It uniquely identifies a mpegOutputTSEntry. This index is independent from mpegOutputTSTSID.")


class _MpegOutputTSType_Type(Integer32):
    """Custom type mpegOutputTSType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("spts", 1),
          ("mpts", 2))
    )


_MpegOutputTSType_Type.__name__ = "Integer32"
_MpegOutputTSType_Object = MibTableColumn
mpegOutputTSType = _MpegOutputTSType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 2),
    _MpegOutputTSType_Type()
)
mpegOutputTSType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSType.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSType.setDescription("The type of stream, e.g., SPTS or MPTS.")


class _MpegOutputTSConnectionType_Type(Integer32):
    """Custom type mpegOutputTSConnectionType based on Integer32"""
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
          ("qam", 2),
          ("udp", 3))
    )


_MpegOutputTSConnectionType_Type.__name__ = "Integer32"
_MpegOutputTSConnectionType_Object = MibTableColumn
mpegOutputTSConnectionType = _MpegOutputTSConnectionType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 3),
    _MpegOutputTSConnectionType_Type()
)
mpegOutputTSConnectionType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSConnectionType.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSConnectionType.setDescription("The type of output flow of the stream. The value 'qam' indicates a QAM output for the stream The value 'udp' indicates either unicast or multicast udp destination flows for the stream.")
_MpegOutputTSConnection_Type = RowPointer
_MpegOutputTSConnection_Object = MibTableColumn
mpegOutputTSConnection = _MpegOutputTSConnection_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 4),
    _MpegOutputTSConnection_Type()
)
mpegOutputTSConnection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSConnection.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSConnection.setDescription("The reference to the instance of the output connection fpr the output stream. For the Connection Type 'qam' this object contains the ifIndex object identifier of the QAM channel for the output stream. For the Connection Type 'udp' this object contains the pointer to the UDP Destination table being used for the output stream. This is similar to mpegInputTSConnection - See description for details.")
_MpegOutputTSNumPrograms_Type = Unsigned32
_MpegOutputTSNumPrograms_Object = MibTableColumn
mpegOutputTSNumPrograms = _MpegOutputTSNumPrograms_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 5),
    _MpegOutputTSNumPrograms_Type()
)
mpegOutputTSNumPrograms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSNumPrograms.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSNumPrograms.setDescription("The number of programs in the output transport stream.")
_MpegOutputTSTSID_Type = Unsigned32
_MpegOutputTSTSID_Object = MibTableColumn
mpegOutputTSTSID = _MpegOutputTSTSID_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 6),
    _MpegOutputTSTSID_Type()
)
mpegOutputTSTSID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSTSID.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSTSID.setDescription("The TSID of the output transport stream.")
_MpegOutputTSNitPid_Type = HePIDValue
_MpegOutputTSNitPid_Object = MibTableColumn
mpegOutputTSNitPid = _MpegOutputTSNitPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 7),
    _MpegOutputTSNitPid_Type()
)
mpegOutputTSNitPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSNitPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSNitPid.setDescription("NIT PID of the outgoing transport stream.")
_MpegOutputTSCaPid_Type = HePIDValue
_MpegOutputTSCaPid_Object = MibTableColumn
mpegOutputTSCaPid = _MpegOutputTSCaPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 8),
    _MpegOutputTSCaPid_Type()
)
mpegOutputTSCaPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSCaPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSCaPid.setDescription("The CA PID of the outgoing transport stream.")
_MpegOutputTSCatInsertRate_Type = Unsigned32
_MpegOutputTSCatInsertRate_Object = MibTableColumn
mpegOutputTSCatInsertRate = _MpegOutputTSCatInsertRate_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 9),
    _MpegOutputTSCatInsertRate_Type()
)
mpegOutputTSCatInsertRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSCatInsertRate.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSCatInsertRate.setUnits("tables/ms")
if mibBuilder.loadTexts:
    mpegOutputTSCatInsertRate.setDescription("The CAT insertion rate.")
_MpegOutputTSPatInsertRate_Type = Unsigned32
_MpegOutputTSPatInsertRate_Object = MibTableColumn
mpegOutputTSPatInsertRate = _MpegOutputTSPatInsertRate_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 10),
    _MpegOutputTSPatInsertRate_Type()
)
mpegOutputTSPatInsertRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSPatInsertRate.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSPatInsertRate.setUnits("tables/ms")
if mibBuilder.loadTexts:
    mpegOutputTSPatInsertRate.setDescription("The PAT table interval expressed in ms.")
_MpegOutputTSPmtInsertRate_Type = Unsigned32
_MpegOutputTSPmtInsertRate_Object = MibTableColumn
mpegOutputTSPmtInsertRate = _MpegOutputTSPmtInsertRate_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 11),
    _MpegOutputTSPmtInsertRate_Type()
)
mpegOutputTSPmtInsertRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSPmtInsertRate.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSPmtInsertRate.setUnits("tables/ms")
if mibBuilder.loadTexts:
    mpegOutputTSPmtInsertRate.setDescription("The PMT insertion rate. This is expressed in tables/second.")
_MpegOutputTSStartTime_Type = DateAndTime
_MpegOutputTSStartTime_Object = MibTableColumn
mpegOutputTSStartTime = _MpegOutputTSStartTime_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 3, 1, 12),
    _MpegOutputTSStartTime_Type()
)
mpegOutputTSStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputTSStartTime.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputTSStartTime.setDescription("This object specifies the time the MPEG device started transmitting the output stream, i.e., the time the entry was added to the table. The support of this object is optional. If not supported, this object is default to a zero length string.")
_MpegOutputProgTable_Object = MibTable
mpegOutputProgTable = _MpegOutputProgTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4)
)
if mibBuilder.loadTexts:
    mpegOutputProgTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgTable.setDescription("The table describing the PSI of each outgoing program.")
_MpegOutputProgEntry_Object = MibTableRow
mpegOutputProgEntry = _MpegOutputProgEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1)
)
mpegOutputProgEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegOutputTSIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegOutputProgIndex"),
)
if mibBuilder.loadTexts:
    mpegOutputProgEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgEntry.setDescription("Each entry specifies the parameters for each incoming program.")
_MpegOutputProgIndex_Type = Unsigned32
_MpegOutputProgIndex_Object = MibTableColumn
mpegOutputProgIndex = _MpegOutputProgIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 1),
    _MpegOutputProgIndex_Type()
)
mpegOutputProgIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegOutputProgIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgIndex.setDescription("This object is the table index for output program.")
_MpegOutputProgNo_Type = Unsigned32
_MpegOutputProgNo_Object = MibTableColumn
mpegOutputProgNo = _MpegOutputProgNo_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 2),
    _MpegOutputProgNo_Type()
)
mpegOutputProgNo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgNo.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgNo.setDescription("This object specifies the identifier of the program present in the transport stream of the outgoing program.")


class _MpegOutputProgPmtVersion_Type(Unsigned32):
    """Custom type mpegOutputProgPmtVersion based on Unsigned32"""
    defaultValue = 0


_MpegOutputProgPmtVersion_Type.__name__ = "Unsigned32"
_MpegOutputProgPmtVersion_Object = MibTableColumn
mpegOutputProgPmtVersion = _MpegOutputProgPmtVersion_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 3),
    _MpegOutputProgPmtVersion_Type()
)
mpegOutputProgPmtVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgPmtVersion.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgPmtVersion.setDescription("This object specifies the PMT version of the outgoing program. The default value of 0 means output program PMT version is not supported.")
_MpegOutputProgPmtPid_Type = HePIDValue
_MpegOutputProgPmtPid_Object = MibTableColumn
mpegOutputProgPmtPid = _MpegOutputProgPmtPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 4),
    _MpegOutputProgPmtPid_Type()
)
mpegOutputProgPmtPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgPmtPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgPmtPid.setDescription("PMT PID of the outgoing program.")
_MpegOutputProgPcrPid_Type = HePIDValue
_MpegOutputProgPcrPid_Object = MibTableColumn
mpegOutputProgPcrPid = _MpegOutputProgPcrPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 5),
    _MpegOutputProgPcrPid_Type()
)
mpegOutputProgPcrPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgPcrPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgPcrPid.setDescription("PCR PID of the outgoing program.")
_MpegOutputProgEcmPid_Type = HePIDValue
_MpegOutputProgEcmPid_Object = MibTableColumn
mpegOutputProgEcmPid = _MpegOutputProgEcmPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 6),
    _MpegOutputProgEcmPid_Type()
)
mpegOutputProgEcmPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgEcmPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgEcmPid.setDescription("This object specifies the ECM PID of the outgoing program.")
_MpegOutputProgNumElems_Type = Unsigned32
_MpegOutputProgNumElems_Object = MibTableColumn
mpegOutputProgNumElems = _MpegOutputProgNumElems_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 7),
    _MpegOutputProgNumElems_Type()
)
mpegOutputProgNumElems.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgNumElems.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgNumElems.setDescription("The number of elementary streams in the outgoing program.")


class _MpegOutputProgNumEcms_Type(Unsigned32):
    """Custom type mpegOutputProgNumEcms based on Unsigned32"""
    defaultValue = 9999


_MpegOutputProgNumEcms_Type.__name__ = "Unsigned32"
_MpegOutputProgNumEcms_Object = MibTableColumn
mpegOutputProgNumEcms = _MpegOutputProgNumEcms_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 8),
    _MpegOutputProgNumEcms_Type()
)
mpegOutputProgNumEcms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgNumEcms.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgNumEcms.setDescription("The number of ECMs for the outgoing program. The default value 9999 means the device does not support encryption.")


class _MpegOutputProgCaDescr_Type(OctetString):
    """Custom type mpegOutputProgCaDescr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_MpegOutputProgCaDescr_Type.__name__ = "OctetString"
_MpegOutputProgCaDescr_Object = MibTableColumn
mpegOutputProgCaDescr = _MpegOutputProgCaDescr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 9),
    _MpegOutputProgCaDescr_Type()
)
mpegOutputProgCaDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgCaDescr.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgCaDescr.setDescription("Conditional access descriptor is used to specify both system-wide conditional access management information such as EMMS and elementary stream-specific information such as ECMs. If any elementary stream is scrambled, a CA descriptor shall be present for the program containing that elementary stream. This object specifies the CA descriptor for this program. If the outgoing program does not have an associated CA descriptor, then this object has a zero-length string.")


class _MpegOutputProgScte35Descr_Type(OctetString):
    """Custom type mpegOutputProgScte35Descr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_MpegOutputProgScte35Descr_Type.__name__ = "OctetString"
_MpegOutputProgScte35Descr_Object = MibTableColumn
mpegOutputProgScte35Descr = _MpegOutputProgScte35Descr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 10),
    _MpegOutputProgScte35Descr_Type()
)
mpegOutputProgScte35Descr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgScte35Descr.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgScte35Descr.setDescription("SCTE 35 descriptor in the outgoing program. This object is set to a string of zero-length if there's no SCTE 35 descriptor in the outgoing program or not supported.")


class _MpegOutputProgScte18Descr_Type(OctetString):
    """Custom type mpegOutputProgScte18Descr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_MpegOutputProgScte18Descr_Type.__name__ = "OctetString"
_MpegOutputProgScte18Descr_Object = MibTableColumn
mpegOutputProgScte18Descr = _MpegOutputProgScte18Descr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 4, 1, 11),
    _MpegOutputProgScte18Descr_Type()
)
mpegOutputProgScte18Descr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgScte18Descr.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgScte18Descr.setDescription("SCTE 18 descriptor. If not present or not supported, a zero-length string is returned.")
_MpegOutputProgElemStatsTable_Object = MibTable
mpegOutputProgElemStatsTable = _MpegOutputProgElemStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 5)
)
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsTable.setDescription("The stats associated with the elementary streams of an MPEG program.")
_MpegOutputProgElemStatsEntry_Object = MibTableRow
mpegOutputProgElemStatsEntry = _MpegOutputProgElemStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 5, 1)
)
mpegOutputProgElemStatsEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegOutputTSIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegOutputProgIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegOutputProgElemStatsIndex"),
)
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsEntry.setDescription("Each entry constitutes the stats for a program associated with a transport stream.")
_MpegOutputProgElemStatsIndex_Type = Unsigned32
_MpegOutputProgElemStatsIndex_Object = MibTableColumn
mpegOutputProgElemStatsIndex = _MpegOutputProgElemStatsIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 5, 1, 1),
    _MpegOutputProgElemStatsIndex_Type()
)
mpegOutputProgElemStatsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsIndex.setDescription("The unique identifier of the elementary stream.")
_MpegOutputProgElemStatsPid_Type = HePIDValue
_MpegOutputProgElemStatsPid_Object = MibTableColumn
mpegOutputProgElemStatsPid = _MpegOutputProgElemStatsPid_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 5, 1, 2),
    _MpegOutputProgElemStatsPid_Type()
)
mpegOutputProgElemStatsPid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsPid.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsPid.setDescription("The Pid of output program elementary stream.")


class _MpegOutputProgElemStatsElemType_Type(Integer32):
    """Custom type mpegOutputProgElemStatsElemType based on Integer32"""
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
        *(("video", 1),
          ("audio", 2),
          ("data", 3),
          ("scte18", 4),
          ("scte35", 5),
          ("unknown", 6))
    )


_MpegOutputProgElemStatsElemType_Type.__name__ = "Integer32"
_MpegOutputProgElemStatsElemType_Object = MibTableColumn
mpegOutputProgElemStatsElemType = _MpegOutputProgElemStatsElemType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 5, 1, 3),
    _MpegOutputProgElemStatsElemType_Type()
)
mpegOutputProgElemStatsElemType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsElemType.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsElemType.setDescription("The type of elementary stream (video, audio, or data) of the program. Some devices, such as device, may choose not to report exact type due to scalability issues, in which case, this object shall be set to unknown.")
_MpegOutputProgElemStatsDataRate_Type = Integer32
_MpegOutputProgElemStatsDataRate_Object = MibTableColumn
mpegOutputProgElemStatsDataRate = _MpegOutputProgElemStatsDataRate_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 5, 1, 4),
    _MpegOutputProgElemStatsDataRate_Type()
)
mpegOutputProgElemStatsDataRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsDataRate.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsDataRate.setUnits("bps")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsDataRate.setDescription("The data rate of the elementary stream. Return -1 if not supported.")
_MpegOutputUdpDestinationTable_Object = MibTable
mpegOutputUdpDestinationTable = _MpegOutputUdpDestinationTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6)
)
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationTable.setDescription("Specifies the UDP unicast or multicast of the output TS this entry references. For unicast it represents the UDP port and optionally destination IP address of the output TS destination UDP IP flow. for Multicast it represents the set of SSM multicast groups of the output TS destination UDP IP flow.")
_MpegOutputUdpDestinationEntry_Object = MibTableRow
mpegOutputUdpDestinationEntry = _MpegOutputUdpDestinationEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6, 1)
)
mpegOutputUdpDestinationEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegOutputUdpDestinationIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegOutputUdpDestinationId"),
)
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationEntry.setDescription("Each entry specifies the IP UDP information of the output TS destination.")
_MpegOutputUdpDestinationIndex_Type = Unsigned32
_MpegOutputUdpDestinationIndex_Object = MibTableColumn
mpegOutputUdpDestinationIndex = _MpegOutputUdpDestinationIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6, 1, 1),
    _MpegOutputUdpDestinationIndex_Type()
)
mpegOutputUdpDestinationIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationIndex.setDescription("The unique identifier of the UDP output TS destination information.")
_MpegOutputUdpDestinationId_Type = Unsigned32
_MpegOutputUdpDestinationId_Object = MibTableColumn
mpegOutputUdpDestinationId = _MpegOutputUdpDestinationId_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6, 1, 2),
    _MpegOutputUdpDestinationId_Type()
)
mpegOutputUdpDestinationId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationId.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationId.setDescription("The unique identifier of each UDP IP flow associated with the output TS UDP destination.")
_MpegOutputUdpDestinationIfIndex_Type = InterfaceIndex
_MpegOutputUdpDestinationIfIndex_Object = MibTableColumn
mpegOutputUdpDestinationIfIndex = _MpegOutputUdpDestinationIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6, 1, 3),
    _MpegOutputUdpDestinationIfIndex_Type()
)
mpegOutputUdpDestinationIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationIfIndex.setDescription("The interface index where the UDP flow is being sent.")
_MpegOutputUdpDestinationInetAddrType_Type = InetAddressType
_MpegOutputUdpDestinationInetAddrType_Object = MibTableColumn
mpegOutputUdpDestinationInetAddrType = _MpegOutputUdpDestinationInetAddrType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6, 1, 4),
    _MpegOutputUdpDestinationInetAddrType_Type()
)
mpegOutputUdpDestinationInetAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationInetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationInetAddrType.setDescription("The address type associated with output TS destination UDP IP flow.")
_MpegOutputUdpDestinationSrcInetAddr_Type = InetAddress
_MpegOutputUdpDestinationSrcInetAddr_Object = MibTableColumn
mpegOutputUdpDestinationSrcInetAddr = _MpegOutputUdpDestinationSrcInetAddr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6, 1, 5),
    _MpegOutputUdpDestinationSrcInetAddr_Type()
)
mpegOutputUdpDestinationSrcInetAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationSrcInetAddr.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationSrcInetAddr.setDescription("For Multicast it represents the Source Specific Multicast IP Address of the UDP IP flow. For unicast UDP IP flows is either the the IP source address of the IP flow or the all zeros address if unknown or irrelevant for the destination output TS.")
_MpegOutputUdpDestinationDestInetAddr_Type = InetAddress
_MpegOutputUdpDestinationDestInetAddr_Object = MibTableColumn
mpegOutputUdpDestinationDestInetAddr = _MpegOutputUdpDestinationDestInetAddr_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6, 1, 6),
    _MpegOutputUdpDestinationDestInetAddr_Type()
)
mpegOutputUdpDestinationDestInetAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationDestInetAddr.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationDestInetAddr.setDescription("For multicast it represents the group address of the SSM destination output TS. For unicast UDP IP flows is either the IP destination address of the udp flow or the all zeros address if unknown or irrelevant for the destination output TS.")
_MpegOutputUdpDestinationDestPort_Type = InetPortNumber
_MpegOutputUdpDestinationDestPort_Object = MibTableColumn
mpegOutputUdpDestinationDestPort = _MpegOutputUdpDestinationDestPort_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6, 1, 7),
    _MpegOutputUdpDestinationDestPort_Type()
)
mpegOutputUdpDestinationDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationDestPort.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationDestPort.setDescription("The UDP port of the UDP IP flow of the output TS.")
_MpegOutputUdpDestinationOutputTSIndex_Type = Unsigned32
_MpegOutputUdpDestinationOutputTSIndex_Object = MibTableColumn
mpegOutputUdpDestinationOutputTSIndex = _MpegOutputUdpDestinationOutputTSIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 2, 6, 1, 8),
    _MpegOutputUdpDestinationOutputTSIndex_Type()
)
mpegOutputUdpDestinationOutputTSIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationOutputTSIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputUdpDestinationOutputTSIndex.setDescription("The mpegOutputTSIndex that this entry is associated with.")
_MpegProgramMappingTable_Object = MibTable
mpegProgramMappingTable = _MpegProgramMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 3)
)
if mibBuilder.loadTexts:
    mpegProgramMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgramMappingTable.setDescription("This table describes program mappings, i.e., ties the input destination to the output destination for every program active in the device.")
_MpegProgramMappingEntry_Object = MibTableRow
mpegProgramMappingEntry = _MpegProgramMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 3, 1)
)
mpegProgramMappingEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegProgramMappingIndex"),
)
if mibBuilder.loadTexts:
    mpegProgramMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgramMappingEntry.setDescription("Each entry describes the mapping, i.e., ties input destination to output destination for a given program.")
_MpegProgramMappingIndex_Type = Unsigned32
_MpegProgramMappingIndex_Object = MibTableColumn
mpegProgramMappingIndex = _MpegProgramMappingIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 3, 1, 1),
    _MpegProgramMappingIndex_Type()
)
mpegProgramMappingIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegProgramMappingIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgramMappingIndex.setDescription("The table index uniquely identifies an entry in mpegProgramMappingTable. This index should be unique within the same SNMP agent that may be managing multiple MPEG devices.")
_MpegProgramMappingOutputProgIndex_Type = Unsigned32
_MpegProgramMappingOutputProgIndex_Object = MibTableColumn
mpegProgramMappingOutputProgIndex = _MpegProgramMappingOutputProgIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 3, 1, 2),
    _MpegProgramMappingOutputProgIndex_Type()
)
mpegProgramMappingOutputProgIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegProgramMappingOutputProgIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgramMappingOutputProgIndex.setDescription("This object is set to mpegOutputProgIndex of the corresponding entry in mpegOutputProgTable for a given output program.")
_MpegProgramMappingOutputTSIndex_Type = Unsigned32
_MpegProgramMappingOutputTSIndex_Object = MibTableColumn
mpegProgramMappingOutputTSIndex = _MpegProgramMappingOutputTSIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 3, 1, 3),
    _MpegProgramMappingOutputTSIndex_Type()
)
mpegProgramMappingOutputTSIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegProgramMappingOutputTSIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgramMappingOutputTSIndex.setDescription("This object is set to mpegOutputTSIndex of the corresponding entry in mpegOutputProgTable for a given output program.")
_MpegProgramMappingInputProgIndex_Type = Unsigned32
_MpegProgramMappingInputProgIndex_Object = MibTableColumn
mpegProgramMappingInputProgIndex = _MpegProgramMappingInputProgIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 3, 1, 4),
    _MpegProgramMappingInputProgIndex_Type()
)
mpegProgramMappingInputProgIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegProgramMappingInputProgIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgramMappingInputProgIndex.setDescription("This object is set to the value of mpegInputProgIndex of the corresponding entry in mpegInputProgTable for a given input program.")
_MpegProgramMappingInputTSIndex_Type = Unsigned32
_MpegProgramMappingInputTSIndex_Object = MibTableColumn
mpegProgramMappingInputTSIndex = _MpegProgramMappingInputTSIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 3, 1, 5),
    _MpegProgramMappingInputTSIndex_Type()
)
mpegProgramMappingInputTSIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegProgramMappingInputTSIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegProgramMappingInputTSIndex.setDescription("This object is set to the value of mpegInputTSIndex of the corresponding entry in mpegInputProgTable for a given input program.")
_MpegVideoSessionTable_Object = MibTable
mpegVideoSessionTable = _MpegVideoSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4)
)
if mibBuilder.loadTexts:
    mpegVideoSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionTable.setDescription("This table is used to store video session information. The session may be of VOD, SDV or DB type. It captures logical information about a video stream, such as source and destination addresses, UDP port etc, and also ties it with its direct mapping of input and output programs. This table captures video sessions provisioned by both session-based and table-based method. It is capable to support N-M mapping of video programs that's required for redundant source or video stream cloning etc.")
_MpegVideoSessionEntry_Object = MibTableRow
mpegVideoSessionEntry = _MpegVideoSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1)
)
mpegVideoSessionEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionIndex"),
)
if mibBuilder.loadTexts:
    mpegVideoSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionEntry.setDescription("Each entry describes a logical video session.")
_MpegVideoSessionIndex_Type = Unsigned32
_MpegVideoSessionIndex_Object = MibTableColumn
mpegVideoSessionIndex = _MpegVideoSessionIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 1),
    _MpegVideoSessionIndex_Type()
)
mpegVideoSessionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegVideoSessionIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionIndex.setDescription("The table index uniquely identifies an entry in mpegVideoSessionTable. This index should be unique within the same SNMP agent that may be managing multiple MPEG devices.")
_MpegVideoSessionPhyMappingIndex_Type = Unsigned32
_MpegVideoSessionPhyMappingIndex_Object = MibTableColumn
mpegVideoSessionPhyMappingIndex = _MpegVideoSessionPhyMappingIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 2),
    _MpegVideoSessionPhyMappingIndex_Type()
)
mpegVideoSessionPhyMappingIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionPhyMappingIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPhyMappingIndex.setDescription("This object shall be set to mpegProgramMappingIndex of the corresponding mpegProgramMappingEntry which contains physical mapping between the input and output program.")
_MpegVideoSessionPIDRemap_Type = TruthValue
_MpegVideoSessionPIDRemap_Object = MibTableColumn
mpegVideoSessionPIDRemap = _MpegVideoSessionPIDRemap_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 3),
    _MpegVideoSessionPIDRemap_Type()
)
mpegVideoSessionPIDRemap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionPIDRemap.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPIDRemap.setDescription("This object value 'true' indicates that the session has PID remapping. The value 'false' indicates that the session has no PID remapping.")


class _MpegVideoSessionMode_Type(Integer32):
    """Custom type mpegVideoSessionMode based on Integer32"""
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
          ("passThrough", 2),
          ("multiplexing", 3))
    )


_MpegVideoSessionMode_Type.__name__ = "Integer32"
_MpegVideoSessionMode_Object = MibTableColumn
mpegVideoSessionMode = _MpegVideoSessionMode_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 4),
    _MpegVideoSessionMode_Type()
)
mpegVideoSessionMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionMode.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionMode.setDescription("Indicates whether the transport stream is associated with a multiplexed session or is pass-through. For pass-through type transport streams, all elementary stream level information in optional.")


class _MpegVideoSessionState_Type(Integer32):
    """Custom type mpegVideoSessionState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("provisioned", 2))
    )


_MpegVideoSessionState_Type.__name__ = "Integer32"
_MpegVideoSessionState_Object = MibTableColumn
mpegVideoSessionState = _MpegVideoSessionState_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 5),
    _MpegVideoSessionState_Type()
)
mpegVideoSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionState.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionState.setDescription("active means in-use, provisioned means not-in-use or active such as video session provisioned for redundant source.")


class _MpegVideoSessionProvMethod_Type(Integer32):
    """Custom type mpegVideoSessionProvMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("tableBased", 1),
          ("sessionBased", 2),
          ("other", 3))
    )


_MpegVideoSessionProvMethod_Type.__name__ = "Integer32"
_MpegVideoSessionProvMethod_Object = MibTableColumn
mpegVideoSessionProvMethod = _MpegVideoSessionProvMethod_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 6),
    _MpegVideoSessionProvMethod_Type()
)
mpegVideoSessionProvMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionProvMethod.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionProvMethod.setDescription("The type of session, e.g., in QAM table-based or session-based.")


class _MpegVideoSessionEncryptionType_Type(Integer32):
    """Custom type mpegVideoSessionEncryptionType based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("other", 2),
          ("preencrypted", 3),
          ("des", 4),
          ("des3", 5),
          ("aes", 6),
          ("dvbCsa", 7),
          ("pkey", 8),
          ("mediac", 9),
          ("dvs042", 10))
    )


_MpegVideoSessionEncryptionType_Type.__name__ = "Integer32"
_MpegVideoSessionEncryptionType_Object = MibTableColumn
mpegVideoSessionEncryptionType = _MpegVideoSessionEncryptionType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 7),
    _MpegVideoSessionEncryptionType_Type()
)
mpegVideoSessionEncryptionType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionEncryptionType.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionEncryptionType.setDescription("Indicates the encryption algorithm of the session.")
_MpegVideoSessionEncryptionInfo_Type = AutonomousType
_MpegVideoSessionEncryptionInfo_Object = MibTableColumn
mpegVideoSessionEncryptionInfo = _MpegVideoSessionEncryptionInfo_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 8),
    _MpegVideoSessionEncryptionInfo_Type()
)
mpegVideoSessionEncryptionInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionEncryptionInfo.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionEncryptionInfo.setDescription("Indicates a vendor-specific reference to information associated to the session encryption algorithm.")
_MpegVideoSessionBitRate_Type = Unsigned32
_MpegVideoSessionBitRate_Object = MibTableColumn
mpegVideoSessionBitRate = _MpegVideoSessionBitRate_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 9),
    _MpegVideoSessionBitRate_Type()
)
mpegVideoSessionBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionBitRate.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionBitRate.setUnits("bps")
if mibBuilder.loadTexts:
    mpegVideoSessionBitRate.setDescription("Indicates a session throughtput in bps.")


class _MpegVideoSessionID_Type(OctetString):
    """Custom type mpegVideoSessionID based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_MpegVideoSessionID_Type.__name__ = "OctetString"
_MpegVideoSessionID_Object = MibTableColumn
mpegVideoSessionID = _MpegVideoSessionID_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 10),
    _MpegVideoSessionID_Type()
)
mpegVideoSessionID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionID.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionID.setDescription("The session ID associated with the stream in the case of a session-based QAM. This is not applicable to a table-based QAM. This ID may be used by NMS system to uniquely identify an input program to output program mapping.")
_MpegVideoSessionSelectedInput_Type = RowPointer
_MpegVideoSessionSelectedInput_Object = MibTableColumn
mpegVideoSessionSelectedInput = _MpegVideoSessionSelectedInput_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 11),
    _MpegVideoSessionSelectedInput_Type()
)
mpegVideoSessionSelectedInput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionSelectedInput.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionSelectedInput.setDescription("The reference to the entry of the input flow currently being used in the video session.")
_MpegVideoSessionSelectedOutput_Type = RowPointer
_MpegVideoSessionSelectedOutput_Object = MibTableColumn
mpegVideoSessionSelectedOutput = _MpegVideoSessionSelectedOutput_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 4, 1, 12),
    _MpegVideoSessionSelectedOutput_Type()
)
mpegVideoSessionSelectedOutput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionSelectedOutput.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionSelectedOutput.setDescription("The reference to the entry of the output flow currently being used in the video session.")
_MpegVideoSessionPtrTable_Object = MibTable
mpegVideoSessionPtrTable = _MpegVideoSessionPtrTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5)
)
if mibBuilder.loadTexts:
    mpegVideoSessionPtrTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrTable.setDescription("This table is used to provide a quick reference of the Program Mapping and input/output TS connection information associated with a Video Session.")
_MpegVideoSessionPtrEntry_Object = MibTableRow
mpegVideoSessionPtrEntry = _MpegVideoSessionPtrEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1)
)
mpegVideoSessionPtrEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionPtrInputProgIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionPtrInputTSIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionPtrInputTSConnType"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionPtrInputTSConnection"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionPtrOutputProgIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionPtrOutputTSIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionPtrOutputTSConnType"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionPtrOutputTSConnection"),
)
if mibBuilder.loadTexts:
    mpegVideoSessionPtrEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrEntry.setDescription("Each entry describes the associations with ProgramMapping and transport stream connections.")
_MpegVideoSessionPtrInputProgIndex_Type = Unsigned32
_MpegVideoSessionPtrInputProgIndex_Object = MibTableColumn
mpegVideoSessionPtrInputProgIndex = _MpegVideoSessionPtrInputProgIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1, 1),
    _MpegVideoSessionPtrInputProgIndex_Type()
)
mpegVideoSessionPtrInputProgIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrInputProgIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrInputProgIndex.setDescription("Indicates the Input Program index value of the video session.")
_MpegVideoSessionPtrInputTSIndex_Type = Unsigned32
_MpegVideoSessionPtrInputTSIndex_Object = MibTableColumn
mpegVideoSessionPtrInputTSIndex = _MpegVideoSessionPtrInputTSIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1, 2),
    _MpegVideoSessionPtrInputTSIndex_Type()
)
mpegVideoSessionPtrInputTSIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrInputTSIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrInputTSIndex.setDescription("Indicates the input TS index value of the video session.")
_MpegVideoSessionPtrInputTSConnType_Type = Unsigned32
_MpegVideoSessionPtrInputTSConnType_Object = MibTableColumn
mpegVideoSessionPtrInputTSConnType = _MpegVideoSessionPtrInputTSConnType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1, 3),
    _MpegVideoSessionPtrInputTSConnType_Type()
)
mpegVideoSessionPtrInputTSConnType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrInputTSConnType.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrInputTSConnType.setDescription("Indicates the Input TS Connection type value of the video session.")
_MpegVideoSessionPtrInputTSConnection_Type = Unsigned32
_MpegVideoSessionPtrInputTSConnection_Object = MibTableColumn
mpegVideoSessionPtrInputTSConnection = _MpegVideoSessionPtrInputTSConnection_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1, 4),
    _MpegVideoSessionPtrInputTSConnection_Type()
)
mpegVideoSessionPtrInputTSConnection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrInputTSConnection.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrInputTSConnection.setDescription("Indicates the Input TS Connection value of the video session.")
_MpegVideoSessionPtrOutputProgIndex_Type = Unsigned32
_MpegVideoSessionPtrOutputProgIndex_Object = MibTableColumn
mpegVideoSessionPtrOutputProgIndex = _MpegVideoSessionPtrOutputProgIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1, 5),
    _MpegVideoSessionPtrOutputProgIndex_Type()
)
mpegVideoSessionPtrOutputProgIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrOutputProgIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrOutputProgIndex.setDescription("Indicates the Output Program index value of the video session.")
_MpegVideoSessionPtrOutputTSIndex_Type = Unsigned32
_MpegVideoSessionPtrOutputTSIndex_Object = MibTableColumn
mpegVideoSessionPtrOutputTSIndex = _MpegVideoSessionPtrOutputTSIndex_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1, 6),
    _MpegVideoSessionPtrOutputTSIndex_Type()
)
mpegVideoSessionPtrOutputTSIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrOutputTSIndex.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrOutputTSIndex.setDescription("Indicates the Output TS index value of the video session.")
_MpegVideoSessionPtrOutputTSConnType_Type = Unsigned32
_MpegVideoSessionPtrOutputTSConnType_Object = MibTableColumn
mpegVideoSessionPtrOutputTSConnType = _MpegVideoSessionPtrOutputTSConnType_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1, 7),
    _MpegVideoSessionPtrOutputTSConnType_Type()
)
mpegVideoSessionPtrOutputTSConnType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrOutputTSConnType.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrOutputTSConnType.setDescription("Indicates the Output TS Connection type value of the video session.")
_MpegVideoSessionPtrOutputTSConnection_Type = Unsigned32
_MpegVideoSessionPtrOutputTSConnection_Object = MibTableColumn
mpegVideoSessionPtrOutputTSConnection = _MpegVideoSessionPtrOutputTSConnection_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1, 8),
    _MpegVideoSessionPtrOutputTSConnection_Type()
)
mpegVideoSessionPtrOutputTSConnection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrOutputTSConnection.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrOutputTSConnection.setDescription("Indicates the Output TS Connection value of the video session.")


class _MpegVideoSessionPtrStatus_Type(Integer32):
    """Custom type mpegVideoSessionPtrStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("closed", 2))
    )


_MpegVideoSessionPtrStatus_Type.__name__ = "Integer32"
_MpegVideoSessionPtrStatus_Object = MibTableColumn
mpegVideoSessionPtrStatus = _MpegVideoSessionPtrStatus_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 5, 1, 9),
    _MpegVideoSessionPtrStatus_Type()
)
mpegVideoSessionPtrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrStatus.setStatus("current")
if mibBuilder.loadTexts:
    mpegVideoSessionPtrStatus.setDescription("Indicates the status of the session. Only active sessions need to be reported.")
_MpegInputTSOutputSessionTable_Object = MibTable
mpegInputTSOutputSessionTable = _MpegInputTSOutputSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 6)
)
if mibBuilder.loadTexts:
    mpegInputTSOutputSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSOutputSessionTable.setDescription("Specifies the list of Output Session indexes that the Input TS entry is feeding. For unicast it will typically point to just one output Session. For multicast, it will point to all the output Sessions using this internally replicated input TS.")
_MpegInputTSOutputSessionEntry_Object = MibTableRow
mpegInputTSOutputSessionEntry = _MpegInputTSOutputSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 6, 1)
)
mpegInputTSOutputSessionEntry.setIndexNames(
    (0, "SCTE-HMS-MPEG-MIB", "mpegInputTSIndex"),
    (0, "SCTE-HMS-MPEG-MIB", "mpegVideoSessionIndex"),
)
if mibBuilder.loadTexts:
    mpegInputTSOutputSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSOutputSessionEntry.setDescription("Each entry specifies the sessionID associated with the Input TS Entry Index.")
_MpegInputTSOutputSessionCreateTime_Type = DateAndTime
_MpegInputTSOutputSessionCreateTime_Object = MibTableColumn
mpegInputTSOutputSessionCreateTime = _MpegInputTSOutputSessionCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 1, 6, 1, 1),
    _MpegInputTSOutputSessionCreateTime_Type()
)
mpegInputTSOutputSessionCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpegInputTSOutputSessionCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputTSOutputSessionCreateTime.setDescription("Indicates the Creation Time of the session referenced by this entry.")
_MpegMIBConformance_ObjectIdentity = ObjectIdentity
mpegMIBConformance = _MpegMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2)
)
if mibBuilder.loadTexts:
    mpegMIBConformance.setStatus("current")
if mibBuilder.loadTexts:
    mpegMIBConformance.setDescription("This branch describes the different MPEG MIB object groups and the different levels of compliance.")
_MpegMIBCompliances_ObjectIdentity = ObjectIdentity
mpegMIBCompliances = _MpegMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2, 1)
)
if mibBuilder.loadTexts:
    mpegMIBCompliances.setStatus("current")
if mibBuilder.loadTexts:
    mpegMIBCompliances.setDescription("The different levels of compliance to the MPEG MIB.")
_MpegMIBGroups_ObjectIdentity = ObjectIdentity
mpegMIBGroups = _MpegMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2, 2)
)
if mibBuilder.loadTexts:
    mpegMIBGroups.setStatus("current")
if mibBuilder.loadTexts:
    mpegMIBGroups.setDescription("The MPEG MIB object groups.")

# Managed Objects groups

mpegInputGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2, 2, 1)
)
mpegInputGroup.setObjects(
      *(("SCTE-HMS-MPEG-MIB", "mpegInputTSType"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSConnectionType"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSConnection"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSActiveConnection"),
        ("SCTE-HMS-MPEG-MIB", "mpegLossOfSignalTimeout"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSPsiDetected"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSStartTime"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSResourceAllocated"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSNumPrograms"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSRate"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSMaxRate"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSPatVersion"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSCatVersion"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSNitPid"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSNumEmms"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSTSID"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSLock"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationIfIndex"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationInetAddrType"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationSrcInetAddr"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationDestInetAddr"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationDestPort"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationActive"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationPacketsDetected"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationRank"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputUdpOriginationInputTSIndex"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgPmtVersion"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgNo"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgPmtVersion"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgPmtPid"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgPcrPid"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgEcmPid"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgNumElems"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgNumEcms"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgCaDescr"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgScte35Descr"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgScte18Descr"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputStatsPcrPackets"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputStatsNonPcrPackets"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputStatsUnexpectedPackets"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputStatsContinuityErrors"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputStatsSyncLossPackets"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputStatsPcrIntervalExceeds"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputStatsPcrJitter"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputStatsMaxPacketJitter"))
)
if mibBuilder.loadTexts:
    mpegInputGroup.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputGroup.setDescription("The input objects of the MPEG device.")

mpegInputProgESGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2, 2, 2)
)
mpegInputProgESGroup.setObjects(
      *(("SCTE-HMS-MPEG-MIB", "mpegProgESScte18Descr"),
        ("SCTE-HMS-MPEG-MIB", "mpegProgESScte35Descr"),
        ("SCTE-HMS-MPEG-MIB", "mpegProgESCaDescr"),
        ("SCTE-HMS-MPEG-MIB", "mpegProgESPID"),
        ("SCTE-HMS-MPEG-MIB", "mpegProgESType"))
)
if mibBuilder.loadTexts:
    mpegInputProgESGroup.setStatus("current")
if mibBuilder.loadTexts:
    mpegInputProgESGroup.setDescription("This table contains information about the elementary streams in a program. ")

mpegOutputGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2, 2, 3)
)
mpegOutputGroup.setObjects(
      *(("SCTE-HMS-MPEG-MIB", "mpegInsertPacketListId"),
        ("SCTE-HMS-MPEG-MIB", "mpegInsertPacketImmediateExecution"),
        ("SCTE-HMS-MPEG-MIB", "mpegInsertPacketStartTime"),
        ("SCTE-HMS-MPEG-MIB", "mpegInsertPacketRepeat"),
        ("SCTE-HMS-MPEG-MIB", "mpegInsertPacketContinuousFlag"),
        ("SCTE-HMS-MPEG-MIB", "mpegInsertPacketRate"),
        ("SCTE-HMS-MPEG-MIB", "mpegInsertPacketDeviceIfIndex"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputStatsDroppedPackets"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputStatsFifoOverflow"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputStatsFifoUnderflow"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputStatsDataRate"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputStatsAvailableBandwidth"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgNo"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgPmtVersion"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgPmtPid"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgPcrPid"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgEcmPid"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgNumElems"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgNumEcms"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgCaDescr"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgScte35Descr"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSType"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSConnectionType"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSConnection"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSNumPrograms"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSTSID"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSNitPid"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSCaPid"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSCatInsertRate"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSPatInsertRate"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgScte18Descr"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSPmtInsertRate"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputTSStartTime"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputUdpDestinationIfIndex"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputUdpDestinationInetAddrType"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputUdpDestinationSrcInetAddr"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputUdpDestinationDestInetAddr"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputUdpDestinationDestPort"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputUdpDestinationOutputTSIndex"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputStatsChannelUtilization"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputStatsTotalPackets"))
)
if mibBuilder.loadTexts:
    mpegOutputGroup.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputGroup.setDescription("The output objects of the MPEG device.")

mpegOutputProgElemStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2, 2, 4)
)
mpegOutputProgElemStatsGroup.setObjects(
      *(("SCTE-HMS-MPEG-MIB", "mpegOutputProgElemStatsDataRate"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgElemStatsElemType"))
)
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    mpegOutputProgElemStatsGroup.setDescription("The stats associated with the elementary streams of an MPEG program.")

mpegMappingsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2, 2, 5)
)
mpegMappingsGroup.setObjects(
      *(("SCTE-HMS-MPEG-MIB", "mpegProgramMappingOutputProgIndex"),
        ("SCTE-HMS-MPEG-MIB", "mpegProgramMappingOutputTSIndex"),
        ("SCTE-HMS-MPEG-MIB", "mpegProgramMappingInputProgIndex"),
        ("SCTE-HMS-MPEG-MIB", "mpegProgramMappingInputTSIndex"))
)
if mibBuilder.loadTexts:
    mpegMappingsGroup.setStatus("current")
if mibBuilder.loadTexts:
    mpegMappingsGroup.setDescription("The group of objects describing program mappings within the Device.")

mpegSessionsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2, 2, 6)
)
mpegSessionsGroup.setObjects(
      *(("SCTE-HMS-MPEG-MIB", "mpegVideoSessionPhyMappingIndex"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionPIDRemap"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionMode"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionState"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionProvMethod"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionEncryptionType"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionEncryptionInfo"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionBitRate"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionID"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionSelectedInput"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionSelectedOutput"),
        ("SCTE-HMS-MPEG-MIB", "mpegVideoSessionPtrStatus"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputTSOutputSessionCreateTime"))
)
if mibBuilder.loadTexts:
    mpegSessionsGroup.setStatus("current")
if mibBuilder.loadTexts:
    mpegSessionsGroup.setDescription("The group of objects describing program mappings within the Device.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

mpegSupport = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 5591, 1, 11, 5, 4, 1, 2, 1, 1)
)
mpegSupport.setObjects(
      *(("SCTE-HMS-MPEG-MIB", "mpegInputGroup"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputGroup"),
        ("SCTE-HMS-MPEG-MIB", "mpegMappingsGroup"),
        ("SCTE-HMS-MPEG-MIB", "mpegSessionsGroup"),
        ("SCTE-HMS-MPEG-MIB", "mpegInputProgESGroup"),
        ("SCTE-HMS-MPEG-MIB", "mpegOutputProgElemStatsGroup"))
)
if mibBuilder.loadTexts:
    mpegSupport.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mpegSupport.setDescription("These objects describe the support level for MPEG.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "SCTE-HMS-MPEG-MIB",
    **{"heMpegCommonMIB": heMpegCommonMIB,
       "mpegMIBObjects": mpegMIBObjects,
       "mpegDigitalInputs": mpegDigitalInputs,
       "mpegLossOfSignalTimeout": mpegLossOfSignalTimeout,
       "mpegInputTSTable": mpegInputTSTable,
       "mpegInputTSEntry": mpegInputTSEntry,
       "mpegInputTSIndex": mpegInputTSIndex,
       "mpegInputTSType": mpegInputTSType,
       "mpegInputTSConnectionType": mpegInputTSConnectionType,
       "mpegInputTSConnection": mpegInputTSConnection,
       "mpegInputTSActiveConnection": mpegInputTSActiveConnection,
       "mpegInputTSPsiDetected": mpegInputTSPsiDetected,
       "mpegInputTSStartTime": mpegInputTSStartTime,
       "mpegInputTSResourceAllocated": mpegInputTSResourceAllocated,
       "mpegInputTSNumPrograms": mpegInputTSNumPrograms,
       "mpegInputTSRate": mpegInputTSRate,
       "mpegInputTSMaxRate": mpegInputTSMaxRate,
       "mpegInputTSPatVersion": mpegInputTSPatVersion,
       "mpegInputTSCatVersion": mpegInputTSCatVersion,
       "mpegInputTSNitPid": mpegInputTSNitPid,
       "mpegInputTSNumEmms": mpegInputTSNumEmms,
       "mpegInputTSTSID": mpegInputTSTSID,
       "mpegInputTSLock": mpegInputTSLock,
       "mpegInputProgTable": mpegInputProgTable,
       "mpegInputProgEntry": mpegInputProgEntry,
       "mpegInputProgIndex": mpegInputProgIndex,
       "mpegInputProgNo": mpegInputProgNo,
       "mpegInputProgPmtVersion": mpegInputProgPmtVersion,
       "mpegInputProgPmtPid": mpegInputProgPmtPid,
       "mpegInputProgPcrPid": mpegInputProgPcrPid,
       "mpegInputProgEcmPid": mpegInputProgEcmPid,
       "mpegInputProgNumElems": mpegInputProgNumElems,
       "mpegInputProgNumEcms": mpegInputProgNumEcms,
       "mpegInputProgCaDescr": mpegInputProgCaDescr,
       "mpegInputProgScte35Descr": mpegInputProgScte35Descr,
       "mpegInputProgScte18Descr": mpegInputProgScte18Descr,
       "mpegProgESTable": mpegProgESTable,
       "mpegProgESEntry": mpegProgESEntry,
       "mpegProgESIndex": mpegProgESIndex,
       "mpegProgESPID": mpegProgESPID,
       "mpegProgESType": mpegProgESType,
       "mpegProgESCaDescr": mpegProgESCaDescr,
       "mpegProgESScte35Descr": mpegProgESScte35Descr,
       "mpegProgESScte18Descr": mpegProgESScte18Descr,
       "mpegInputStatsTable": mpegInputStatsTable,
       "mpegInputStatsEntry": mpegInputStatsEntry,
       "mpegInputStatsPcrJitter": mpegInputStatsPcrJitter,
       "mpegInputStatsMaxPacketJitter": mpegInputStatsMaxPacketJitter,
       "mpegInputStatsPcrPackets": mpegInputStatsPcrPackets,
       "mpegInputStatsNonPcrPackets": mpegInputStatsNonPcrPackets,
       "mpegInputStatsUnexpectedPackets": mpegInputStatsUnexpectedPackets,
       "mpegInputStatsContinuityErrors": mpegInputStatsContinuityErrors,
       "mpegInputStatsSyncLossPackets": mpegInputStatsSyncLossPackets,
       "mpegInputStatsPcrIntervalExceeds": mpegInputStatsPcrIntervalExceeds,
       "mpegInputUdpOriginationTable": mpegInputUdpOriginationTable,
       "mpegInputUdpOriginationEntry": mpegInputUdpOriginationEntry,
       "mpegInputUdpOriginationIndex": mpegInputUdpOriginationIndex,
       "mpegInputUdpOriginationId": mpegInputUdpOriginationId,
       "mpegInputUdpOriginationIfIndex": mpegInputUdpOriginationIfIndex,
       "mpegInputUdpOriginationInetAddrType": mpegInputUdpOriginationInetAddrType,
       "mpegInputUdpOriginationSrcInetAddr": mpegInputUdpOriginationSrcInetAddr,
       "mpegInputUdpOriginationDestInetAddr": mpegInputUdpOriginationDestInetAddr,
       "mpegInputUdpOriginationDestPort": mpegInputUdpOriginationDestPort,
       "mpegInputUdpOriginationActive": mpegInputUdpOriginationActive,
       "mpegInputUdpOriginationPacketsDetected": mpegInputUdpOriginationPacketsDetected,
       "mpegInputUdpOriginationRank": mpegInputUdpOriginationRank,
       "mpegInputUdpOriginationInputTSIndex": mpegInputUdpOriginationInputTSIndex,
       "mpegOutputs": mpegOutputs,
       "mpegInsertPacketTable": mpegInsertPacketTable,
       "mpegInsertPacketEntry": mpegInsertPacketEntry,
       "mpegInsertPacketIndex": mpegInsertPacketIndex,
       "mpegInsertPacketListId": mpegInsertPacketListId,
       "mpegInsertPacketImmediateExecution": mpegInsertPacketImmediateExecution,
       "mpegInsertPacketStartTime": mpegInsertPacketStartTime,
       "mpegInsertPacketRepeat": mpegInsertPacketRepeat,
       "mpegInsertPacketContinuousFlag": mpegInsertPacketContinuousFlag,
       "mpegInsertPacketRate": mpegInsertPacketRate,
       "mpegInsertPacketDeviceIfIndex": mpegInsertPacketDeviceIfIndex,
       "mpegOutputStatsTable": mpegOutputStatsTable,
       "mpegOutputStatsEntry": mpegOutputStatsEntry,
       "mpegOutputStatsDroppedPackets": mpegOutputStatsDroppedPackets,
       "mpegOutputStatsFifoOverflow": mpegOutputStatsFifoOverflow,
       "mpegOutputStatsFifoUnderflow": mpegOutputStatsFifoUnderflow,
       "mpegOutputStatsDataRate": mpegOutputStatsDataRate,
       "mpegOutputStatsAvailableBandwidth": mpegOutputStatsAvailableBandwidth,
       "mpegOutputStatsChannelUtilization": mpegOutputStatsChannelUtilization,
       "mpegOutputStatsTotalPackets": mpegOutputStatsTotalPackets,
       "mpegOutputTSTable": mpegOutputTSTable,
       "mpegOutputTSEntry": mpegOutputTSEntry,
       "mpegOutputTSIndex": mpegOutputTSIndex,
       "mpegOutputTSType": mpegOutputTSType,
       "mpegOutputTSConnectionType": mpegOutputTSConnectionType,
       "mpegOutputTSConnection": mpegOutputTSConnection,
       "mpegOutputTSNumPrograms": mpegOutputTSNumPrograms,
       "mpegOutputTSTSID": mpegOutputTSTSID,
       "mpegOutputTSNitPid": mpegOutputTSNitPid,
       "mpegOutputTSCaPid": mpegOutputTSCaPid,
       "mpegOutputTSCatInsertRate": mpegOutputTSCatInsertRate,
       "mpegOutputTSPatInsertRate": mpegOutputTSPatInsertRate,
       "mpegOutputTSPmtInsertRate": mpegOutputTSPmtInsertRate,
       "mpegOutputTSStartTime": mpegOutputTSStartTime,
       "mpegOutputProgTable": mpegOutputProgTable,
       "mpegOutputProgEntry": mpegOutputProgEntry,
       "mpegOutputProgIndex": mpegOutputProgIndex,
       "mpegOutputProgNo": mpegOutputProgNo,
       "mpegOutputProgPmtVersion": mpegOutputProgPmtVersion,
       "mpegOutputProgPmtPid": mpegOutputProgPmtPid,
       "mpegOutputProgPcrPid": mpegOutputProgPcrPid,
       "mpegOutputProgEcmPid": mpegOutputProgEcmPid,
       "mpegOutputProgNumElems": mpegOutputProgNumElems,
       "mpegOutputProgNumEcms": mpegOutputProgNumEcms,
       "mpegOutputProgCaDescr": mpegOutputProgCaDescr,
       "mpegOutputProgScte35Descr": mpegOutputProgScte35Descr,
       "mpegOutputProgScte18Descr": mpegOutputProgScte18Descr,
       "mpegOutputProgElemStatsTable": mpegOutputProgElemStatsTable,
       "mpegOutputProgElemStatsEntry": mpegOutputProgElemStatsEntry,
       "mpegOutputProgElemStatsIndex": mpegOutputProgElemStatsIndex,
       "mpegOutputProgElemStatsPid": mpegOutputProgElemStatsPid,
       "mpegOutputProgElemStatsElemType": mpegOutputProgElemStatsElemType,
       "mpegOutputProgElemStatsDataRate": mpegOutputProgElemStatsDataRate,
       "mpegOutputUdpDestinationTable": mpegOutputUdpDestinationTable,
       "mpegOutputUdpDestinationEntry": mpegOutputUdpDestinationEntry,
       "mpegOutputUdpDestinationIndex": mpegOutputUdpDestinationIndex,
       "mpegOutputUdpDestinationId": mpegOutputUdpDestinationId,
       "mpegOutputUdpDestinationIfIndex": mpegOutputUdpDestinationIfIndex,
       "mpegOutputUdpDestinationInetAddrType": mpegOutputUdpDestinationInetAddrType,
       "mpegOutputUdpDestinationSrcInetAddr": mpegOutputUdpDestinationSrcInetAddr,
       "mpegOutputUdpDestinationDestInetAddr": mpegOutputUdpDestinationDestInetAddr,
       "mpegOutputUdpDestinationDestPort": mpegOutputUdpDestinationDestPort,
       "mpegOutputUdpDestinationOutputTSIndex": mpegOutputUdpDestinationOutputTSIndex,
       "mpegProgramMappingTable": mpegProgramMappingTable,
       "mpegProgramMappingEntry": mpegProgramMappingEntry,
       "mpegProgramMappingIndex": mpegProgramMappingIndex,
       "mpegProgramMappingOutputProgIndex": mpegProgramMappingOutputProgIndex,
       "mpegProgramMappingOutputTSIndex": mpegProgramMappingOutputTSIndex,
       "mpegProgramMappingInputProgIndex": mpegProgramMappingInputProgIndex,
       "mpegProgramMappingInputTSIndex": mpegProgramMappingInputTSIndex,
       "mpegVideoSessionTable": mpegVideoSessionTable,
       "mpegVideoSessionEntry": mpegVideoSessionEntry,
       "mpegVideoSessionIndex": mpegVideoSessionIndex,
       "mpegVideoSessionPhyMappingIndex": mpegVideoSessionPhyMappingIndex,
       "mpegVideoSessionPIDRemap": mpegVideoSessionPIDRemap,
       "mpegVideoSessionMode": mpegVideoSessionMode,
       "mpegVideoSessionState": mpegVideoSessionState,
       "mpegVideoSessionProvMethod": mpegVideoSessionProvMethod,
       "mpegVideoSessionEncryptionType": mpegVideoSessionEncryptionType,
       "mpegVideoSessionEncryptionInfo": mpegVideoSessionEncryptionInfo,
       "mpegVideoSessionBitRate": mpegVideoSessionBitRate,
       "mpegVideoSessionID": mpegVideoSessionID,
       "mpegVideoSessionSelectedInput": mpegVideoSessionSelectedInput,
       "mpegVideoSessionSelectedOutput": mpegVideoSessionSelectedOutput,
       "mpegVideoSessionPtrTable": mpegVideoSessionPtrTable,
       "mpegVideoSessionPtrEntry": mpegVideoSessionPtrEntry,
       "mpegVideoSessionPtrInputProgIndex": mpegVideoSessionPtrInputProgIndex,
       "mpegVideoSessionPtrInputTSIndex": mpegVideoSessionPtrInputTSIndex,
       "mpegVideoSessionPtrInputTSConnType": mpegVideoSessionPtrInputTSConnType,
       "mpegVideoSessionPtrInputTSConnection": mpegVideoSessionPtrInputTSConnection,
       "mpegVideoSessionPtrOutputProgIndex": mpegVideoSessionPtrOutputProgIndex,
       "mpegVideoSessionPtrOutputTSIndex": mpegVideoSessionPtrOutputTSIndex,
       "mpegVideoSessionPtrOutputTSConnType": mpegVideoSessionPtrOutputTSConnType,
       "mpegVideoSessionPtrOutputTSConnection": mpegVideoSessionPtrOutputTSConnection,
       "mpegVideoSessionPtrStatus": mpegVideoSessionPtrStatus,
       "mpegInputTSOutputSessionTable": mpegInputTSOutputSessionTable,
       "mpegInputTSOutputSessionEntry": mpegInputTSOutputSessionEntry,
       "mpegInputTSOutputSessionCreateTime": mpegInputTSOutputSessionCreateTime,
       "mpegMIBConformance": mpegMIBConformance,
       "mpegMIBCompliances": mpegMIBCompliances,
       "mpegSupport": mpegSupport,
       "mpegMIBGroups": mpegMIBGroups,
       "mpegInputGroup": mpegInputGroup,
       "mpegInputProgESGroup": mpegInputProgESGroup,
       "mpegOutputGroup": mpegOutputGroup,
       "mpegOutputProgElemStatsGroup": mpegOutputProgElemStatsGroup,
       "mpegMappingsGroup": mpegMappingsGroup,
       "mpegSessionsGroup": mpegSessionsGroup}
)
