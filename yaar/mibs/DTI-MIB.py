# SNMP MIB module (DTI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DTI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:57 2026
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

(clabProjDocsis,) = mibBuilder.importSymbols(
    "CLAB-DEF-MIB",
    "clabProjDocsis")

(PhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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

dtiMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7)
)
if mibBuilder.loadTexts:
    dtiMib.setRevisions(
        ("2006-06-28 00:00",
         "2005-08-05 00:00")
    )
if mibBuilder.loadTexts:
    dtiMib.setLastUpdated("200606280000Z")
if mibBuilder.loadTexts:
    dtiMib.setOrganization("CableLabs Cable Television Laboratories, Inc")
if mibBuilder.loadTexts:
    dtiMib.setContactInfo("Postal: Cable Television Laboratories, Inc 858 Coal Creek Circle Louisville, CO 80027 U.S.A. Phone: +1 303-661-9100 Fax: +1 303-661-9199 E-mail: mibs@cablelabs.com")
if mibBuilder.loadTexts:
    dtiMib.setDescription("This MIB module provides the management objects necessary to configure and manage the DOCSIS Timing Interface devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class DtiCableAdvance(TextualConvention, OctetString):
    status = "current"
    displayHint = "2d-1d"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(3, 3),
    )
    fixed_length = 3

    if mibBuilder.loadTexts:
        description = "The early time adjustment the Client applies to the DTI timing frame to mitigate the propagation delay between the DTI server and client. The cable advance value is calculated by the DTI server and sent to the DTI client. The DTI cable Advance is a 24-bit field. The first two bytes represent the integer value of the 149.8 MHz sample clock cycles that measure the Cable advance value; the third octet represents the remaining fraction of the cable advance value in units of the 256th of the 149.8 MHz clock cycle."


# MIB Managed Objects in the order of their OIDs

_DtiNotifications_ObjectIdentity = ObjectIdentity
dtiNotifications = _DtiNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 0)
)
_DtiMibObjects_ObjectIdentity = ObjectIdentity
dtiMibObjects = _DtiMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1)
)
_DtiProtocolObjects_ObjectIdentity = ObjectIdentity
dtiProtocolObjects = _DtiProtocolObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1)
)
_DtiProtocolTable_Object = MibTable
dtiProtocolTable = _DtiProtocolTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1)
)
if mibBuilder.loadTexts:
    dtiProtocolTable.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolTable.setDescription("This table describes the DTI protocol related information contained in Server and Client Frames of a DTI client-server pair.")
_DtiProtocolEntry_Object = MibTableRow
dtiProtocolEntry = _DtiProtocolEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1)
)
dtiProtocolEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    dtiProtocolEntry.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolEntry.setDescription("A conceptual row entry in the DTI Protocol table. A DTI server has an entry for each client interface. A DTI client has an entry for each server connection. A DTI server (proxy) is a client of the root server DTI input.")


class _DtiProtocolEntityType_Type(Integer32):
    """Custom type dtiProtocolEntityType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("root", 1),
          ("server", 2),
          ("client", 3))
    )


_DtiProtocolEntityType_Type.__name__ = "Integer32"
_DtiProtocolEntityType_Object = MibTableColumn
dtiProtocolEntityType = _DtiProtocolEntityType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 1),
    _DtiProtocolEntityType_Type()
)
dtiProtocolEntityType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolEntityType.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolEntityType.setDescription("The type of DTI interface of this entry in the managed entity. 'root' indicates the interface generates DTI Server Frames and processes DTI Client Frames from a proxy server or a client. 'server' indicates the interface generates DTI Server Frames and processes DTI Client Frames from a DTI client. 'client' indicates the interface processes DTI Server Frames and generates DTI Client Frames.")


class _DtiProtocolClientClockType_Type(Integer32):
    """Custom type dtiProtocolClientClockType based on Integer32"""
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
        *(("ituI", 1),
          ("ituII", 2),
          ("ituIII", 3),
          ("st3", 4),
          ("dtiClock", 5))
    )


_DtiProtocolClientClockType_Type.__name__ = "Integer32"
_DtiProtocolClientClockType_Object = MibTableColumn
dtiProtocolClientClockType = _DtiProtocolClientClockType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 2),
    _DtiProtocolClientClockType_Type()
)
dtiProtocolClientClockType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientClockType.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientClockType.setDescription("The clock Type of the client as reported in DTI client Frames.")


class _DtiProtocolServerStatusFlag_Type(Integer32):
    """Custom type dtiProtocolServerStatusFlag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("warmup", 1),
          ("freerun", 2),
          ("fastTrackingMode", 3),
          ("normalMode", 4),
          ("holdoverMode", 5),
          ("clientStable", 6),
          ("testMode", 7))
    )


_DtiProtocolServerStatusFlag_Type.__name__ = "Integer32"
_DtiProtocolServerStatusFlag_Object = MibTableColumn
dtiProtocolServerStatusFlag = _DtiProtocolServerStatusFlag_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 3),
    _DtiProtocolServerStatusFlag_Type()
)
dtiProtocolServerStatusFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolServerStatusFlag.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolServerStatusFlag.setReference("DOCSIS Timing Interface Specification, DTI Server-Client Protocol Interaction.")
if mibBuilder.loadTexts:
    dtiProtocolServerStatusFlag.setDescription("The current Operational Status of the server side of the DTI interface. This MIB object should be updated no more than once per second. The Server reports the status of the DTI interface associated to this entry as follows: 'warmup' The server clock has not yet stabilized and has not acquired a stable Time of Day. 'freerun' The server has a stable clock and Time of Day but is not locked to an external clock reference. 'fastTrackingMode' The server is in the process of locking to the timing reference. 'normalMode' The server is locked to the timing reference. 'holdover' The server has lost the timing reference and is in holdover mode. 'clientStable' The server has verified that the Client phase error is acceptable for this DTI interface entry. This value is deprecated as does not indicate the status of the server side of the DTI interface. The performace stable client is reported by dtiProtocolServerClientStableFlag. 'testMode' The server has entered in Test Mode for this DTI entry interface due a set to 'true' of dtiProtocolControlTestMode or because is receiving test mode frames from the DTI client remote end.")


class _DtiProtocolClientStatusFlag_Type(Integer32):
    """Custom type dtiProtocolClientStatusFlag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("warmup", 1),
          ("freerun", 2),
          ("fastTrackingMode", 3),
          ("normalMode", 4),
          ("holdoverMode", 5),
          ("bridgingMode", 6),
          ("testMode", 7))
    )


_DtiProtocolClientStatusFlag_Type.__name__ = "Integer32"
_DtiProtocolClientStatusFlag_Object = MibTableColumn
dtiProtocolClientStatusFlag = _DtiProtocolClientStatusFlag_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 4),
    _DtiProtocolClientStatusFlag_Type()
)
dtiProtocolClientStatusFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientStatusFlag.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientStatusFlag.setReference("DOCSIS Timing Interface Specification, DTI Client Operation.")
if mibBuilder.loadTexts:
    dtiProtocolClientStatusFlag.setDescription("The current Operational Status of the client side of the DTI interface. This MIB object should be updated no more than once per second. The Client status values are: 'warmup' The client clock has not stabilized yet. 'freerun' The client has a stable clock but has not locked to an external clock reference yet. 'fastTrackingMode' The client is in the process of locking to the timing reference. 'normalMode' The client is locked to the timing reference. 'holdover' The client has lost the timing reference and is in holdover mode. 'bridgingMode' The client has lost its timing reference but is under acceptable operational conditions based on previous data acquired in 'normalMode' state. 'testMode' (Rephrase this definition) The client has entered in Test Mode for this DTI interface entry due to a set to 'true' of dtiProtocolControlTestMode or because is receiving Test Signaling frames from the DTI Server remote end.")


class _DtiProtocolServerToDState_Type(Integer32):
    """Custom type dtiProtocolServerToDState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("valid", 1),
          ("invalid", 2))
    )


_DtiProtocolServerToDState_Type.__name__ = "Integer32"
_DtiProtocolServerToDState_Object = MibTableColumn
dtiProtocolServerToDState = _DtiProtocolServerToDState_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 5),
    _DtiProtocolServerToDState_Type()
)
dtiProtocolServerToDState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolServerToDState.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolServerToDState.setDescription("Indicates the validity of the Time of Day. Possible values are 'valid' and 'invalid'. When the object dtiProtocolControlToDValue Corresponding to this Client-Server connection or the global object dtiServerGlobalToDValue is set by a manager rather than acquired via the protocol, 'valid'. A ToD invalid state could be a consequence of an improper configuration of dtiServerToDSources or connectivity problems within the ToD protocol.")


class _DtiProtocolServerToDType_Type(Integer32):
    """Custom type dtiProtocolServerToDType based on Integer32"""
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
        *(("default", 1),
          ("userTime", 2),
          ("ntpv4", 3),
          ("gps", 4))
    )


_DtiProtocolServerToDType_Type.__name__ = "Integer32"
_DtiProtocolServerToDType_Object = MibTableColumn
dtiProtocolServerToDType = _DtiProtocolServerToDType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 6),
    _DtiProtocolServerToDType_Type()
)
dtiProtocolServerToDType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolServerToDType.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolServerToDType.setDescription("Indicates the current Time of Day source for DTI Server-Client connection. 'default' indicates the ToD of the DTI server is used and implies that this value is not updated via GPS or NTP. 'userTime' indicates the ToD value was configured by the management interface. This object reports 'userTime' when dtiProtocolServerToDValue is set by a manager entity. 'ntpv4' indicates NTP, Network Time Protocol version 4. 'gps' indicates GPS ToD gpssec.")


class _DtiProtocolServerToDValue_Type(OctetString):
    """Custom type dtiProtocolServerToDValue based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(33, 33),
    )


_DtiProtocolServerToDValue_Type.__name__ = "OctetString"
_DtiProtocolServerToDValue_Object = MibTableColumn
dtiProtocolServerToDValue = _DtiProtocolServerToDValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 7),
    _DtiProtocolServerToDValue_Type()
)
dtiProtocolServerToDValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolServerToDValue.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolServerToDValue.setDescription("The value of the Time of Day sent by the server in the format DDDDD.YYYY/MM/DD.HH:MM:SS.SHH:F.D independent of being transmitted in short or verbose message format in the DTI Server Frame. Reading this object returns the ToD value for the specific DTI Client-Server connection.")


class _DtiProtocolServerCableAdvanceFlag_Type(Integer32):
    """Custom type dtiProtocolServerCableAdvanceFlag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("valid", 1),
          ("invalid", 2),
          ("manual", 3))
    )


_DtiProtocolServerCableAdvanceFlag_Type.__name__ = "Integer32"
_DtiProtocolServerCableAdvanceFlag_Object = MibTableColumn
dtiProtocolServerCableAdvanceFlag = _DtiProtocolServerCableAdvanceFlag_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 8),
    _DtiProtocolServerCableAdvanceFlag_Type()
)
dtiProtocolServerCableAdvanceFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolServerCableAdvanceFlag.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolServerCableAdvanceFlag.setDescription("This object indicates the cable advance status of the DTI Server Frame. This object is not updated more than once per second. If dtiProtocolServerCableAdvanceValue is set to a valid value by a manager entity, this objects reports 'manual'.")
_DtiProtocolServerCableAdvanceValue_Type = DtiCableAdvance
_DtiProtocolServerCableAdvanceValue_Object = MibTableColumn
dtiProtocolServerCableAdvanceValue = _DtiProtocolServerCableAdvanceValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 9),
    _DtiProtocolServerCableAdvanceValue_Type()
)
dtiProtocolServerCableAdvanceValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiProtocolServerCableAdvanceValue.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolServerCableAdvanceValue.setUnits("clockSamples")
if mibBuilder.loadTexts:
    dtiProtocolServerCableAdvanceValue.setDescription("A Set to zero-length string returns the control of the Cable Advance Field and Cable Advance Flag Bit to the DTI server. Setting this object to a valid value sets the DTI Server Frames Frame Cable Advance field to the specified value and sets the Cable Advance Status Flag BIT to '1' (valid), and sets the object dtiProtocolServerCableAdvanceFlag to 'manual' for this entry.")


class _DtiProtocolClientPhaseError_Type(Integer32):
    """Custom type dtiProtocolClientPhaseError based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-32767, 32767),
    )


_DtiProtocolClientPhaseError_Type.__name__ = "Integer32"
_DtiProtocolClientPhaseError_Object = MibTableColumn
dtiProtocolClientPhaseError = _DtiProtocolClientPhaseError_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 10),
    _DtiProtocolClientPhaseError_Type()
)
dtiProtocolClientPhaseError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientPhaseError.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientPhaseError.setDescription("The phase error measured at the client as reported to the server in the DTI Client Frames. This object is quantified in units of a 149.8MHz clock cycles. This object represents the 16 MSB bits of the 3 octet Client Clock Integrated Phase field.")


class _DtiProtocolClientVersion_Type(Unsigned32):
    """Custom type dtiProtocolClientVersion based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_DtiProtocolClientVersion_Type.__name__ = "Unsigned32"
_DtiProtocolClientVersion_Object = MibTableColumn
dtiProtocolClientVersion = _DtiProtocolClientVersion_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 11),
    _DtiProtocolClientVersion_Type()
)
dtiProtocolClientVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientVersion.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientVersion.setDescription("This object reports the client DTI protocol version as indicated in the 10-bit field 'CLIENT DTI VERSION'.")


class _DtiProtocolClientPathTraceability_Type(Unsigned32):
    """Custom type dtiProtocolClientPathTraceability based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DtiProtocolClientPathTraceability_Type.__name__ = "Unsigned32"
_DtiProtocolClientPathTraceability_Object = MibTableColumn
dtiProtocolClientPathTraceability = _DtiProtocolClientPathTraceability_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 12),
    _DtiProtocolClientPathTraceability_Type()
)
dtiProtocolClientPathTraceability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientPathTraceability.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientPathTraceability.setDescription("A reference to the index of dtiPathTraceabilityTable to which this DTI Client-Server connection has associated its traceable path. It is likely that many traceable paths of DTI clients would have the same rootServer and proxy server for multiple Client Server. A manager application can build the Traceability Path, e.g., of a DTI client, if reading this entry from a proxy DTI server as follows: Client: This entry DTI Client IP Address, This entry ifIndex, (see below) dtiProtocolClientVersion Proxy Server: dtiPathTraceabilityServerInetAddr, dtiPathTraceabilityServerOutPhyIdx, dtiPathTraceabilityServerProtVersion RootServer: dtiPathTraceabilityRootServerInetAddr, dtiPathTraceabilityRootServerOutPhyIdx, dtiPathTraceabilityRootServerProtVersion For the DTI client the Physical port would correspond to: PhysicalIndex where entAliasMappingIdentifier.PhysicalIndex = ifIndex")


class _DtiProtocolServerClientStableFlag_Type(Integer32):
    """Custom type dtiProtocolServerClientStableFlag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("valid", 1),
          ("invalid", 2))
    )


_DtiProtocolServerClientStableFlag_Type.__name__ = "Integer32"
_DtiProtocolServerClientStableFlag_Object = MibTableColumn
dtiProtocolServerClientStableFlag = _DtiProtocolServerClientStableFlag_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 1, 1, 13),
    _DtiProtocolServerClientStableFlag_Type()
)
dtiProtocolServerClientStableFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolServerClientStableFlag.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolServerClientStableFlag.setDescription("This object indicates the client performance stable status of the DTI Server Frame. This object is not updated more than once per second.")
_DtiProtocolControlTable_Object = MibTable
dtiProtocolControlTable = _DtiProtocolControlTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 2)
)
if mibBuilder.loadTexts:
    dtiProtocolControlTable.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolControlTable.setDescription("This table is an extension of dtiProtocolTable for the control of individual DTI Client-Server connections.")
_DtiProtocolControlEntry_Object = MibTableRow
dtiProtocolControlEntry = _DtiProtocolControlEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 2, 1)
)
dtiProtocolControlEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    dtiProtocolControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolControlEntry.setDescription("A conceptual row entry of this table.")


class _DtiProtocolControlTimeInterval_Type(Unsigned32):
    """Custom type dtiProtocolControlTimeInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_DtiProtocolControlTimeInterval_Type.__name__ = "Unsigned32"
_DtiProtocolControlTimeInterval_Object = MibTableColumn
dtiProtocolControlTimeInterval = _DtiProtocolControlTimeInterval_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 2, 1, 1),
    _DtiProtocolControlTimeInterval_Type()
)
dtiProtocolControlTimeInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiProtocolControlTimeInterval.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolControlTimeInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    dtiProtocolControlTimeInterval.setDescription("The time interval used to calculate dtiProtocolPerformanceDelay and dtiProtocolPerformanceWanderTSeconds for this Client-Server connection. The value zero indicates the Wander for T Seconds and Protocol Delay is not calculated.")


class _DtiProtocolControlErrorRateInterval_Type(Unsigned32):
    """Custom type dtiProtocolControlErrorRateInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_DtiProtocolControlErrorRateInterval_Type.__name__ = "Unsigned32"
_DtiProtocolControlErrorRateInterval_Object = MibTableColumn
dtiProtocolControlErrorRateInterval = _DtiProtocolControlErrorRateInterval_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 2, 1, 2),
    _DtiProtocolControlErrorRateInterval_Type()
)
dtiProtocolControlErrorRateInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiProtocolControlErrorRateInterval.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolControlErrorRateInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    dtiProtocolControlErrorRateInterval.setDescription("The time interval used to calculate the value of dtiProtocolPerformanceFrameErrorRate for this Client-Server connection. The value zero indicates no current FER measurements are being taken.")


class _DtiProtocolControlJitterTimeInterval_Type(Unsigned32):
    """Custom type dtiProtocolControlJitterTimeInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_DtiProtocolControlJitterTimeInterval_Type.__name__ = "Unsigned32"
_DtiProtocolControlJitterTimeInterval_Object = MibTableColumn
dtiProtocolControlJitterTimeInterval = _DtiProtocolControlJitterTimeInterval_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 2, 1, 3),
    _DtiProtocolControlJitterTimeInterval_Type()
)
dtiProtocolControlJitterTimeInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiProtocolControlJitterTimeInterval.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolControlJitterTimeInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    dtiProtocolControlJitterTimeInterval.setDescription("The time interval used to calculate dtiProtocolPerformancePeakToPeakJitter for this Client-Server connection. The value zero indicates no Jitter measurements are being taken.")
_DtiProtocolControlTestMode_Type = TruthValue
_DtiProtocolControlTestMode_Object = MibTableColumn
dtiProtocolControlTestMode = _DtiProtocolControlTestMode_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 2, 1, 4),
    _DtiProtocolControlTestMode_Type()
)
dtiProtocolControlTestMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiProtocolControlTestMode.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolControlTestMode.setDescription("If set to 'true' starts the sequence of Test Mode on this DTI Client-Server connection. The Test Mode consist in a sequence of all DTI frames set to '1' before the Manchester line code is applied.")


class _DtiProtocolControlToDValue_Type(OctetString):
    """Custom type dtiProtocolControlToDValue based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(33, 33),
    )


_DtiProtocolControlToDValue_Type.__name__ = "OctetString"
_DtiProtocolControlToDValue_Object = MibTableColumn
dtiProtocolControlToDValue = _DtiProtocolControlToDValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 2, 1, 5),
    _DtiProtocolControlToDValue_Type()
)
dtiProtocolControlToDValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiProtocolControlToDValue.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolControlToDValue.setDescription("The control object to specify a particular ToD value to a Client-Server connection. The format of this object is DDDDD.YYYY/MM/DD.HH:MM:SS.SHH:F.D independent of being transmitted in short or verbose message format in the DTI Server Frame. Setting this object to a zero length string resets the ToD source of this DTI Client-Server connection to the current Server ToD reference of dtiServerGlobalToDMethod and dtiServerGlobalToDValue. Reading this value returns the last set value of this object or zero length string if a global ToD value and/or method were lately performed.")
_DtiProtocolPerformanceTable_Object = MibTable
dtiProtocolPerformanceTable = _DtiProtocolPerformanceTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 3)
)
if mibBuilder.loadTexts:
    dtiProtocolPerformanceTable.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceTable.setDescription("The DTI protocol performance metrics of a DTI Client-Server Connection. In the DTI server an entry of this table registers the DTI Client frames performance. In the DTI client the measurements correspond to the DTI server frames performance.")
_DtiProtocolPerformanceEntry_Object = MibTableRow
dtiProtocolPerformanceEntry = _DtiProtocolPerformanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 3, 1)
)
dtiProtocolPerformanceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    dtiProtocolPerformanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceEntry.setDescription("A conceptual row entry in the DTI performance table. This table is an extension of dtiProtocolTable for entries with dtiProtocolEntityType equals to 'root' and 'server'.")
_DtiProtocolPerformanceDelay_Type = Unsigned32
_DtiProtocolPerformanceDelay_Object = MibTableColumn
dtiProtocolPerformanceDelay = _DtiProtocolPerformanceDelay_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 3, 1, 1),
    _DtiProtocolPerformanceDelay_Type()
)
dtiProtocolPerformanceDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceDelay.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceDelay.setUnits("nanoseconds")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceDelay.setDescription("The roundtrip delay measured in nanoseconds.")
_DtiProtocolPerformanceFrameErrorRate_Type = Unsigned32
_DtiProtocolPerformanceFrameErrorRate_Object = MibTableColumn
dtiProtocolPerformanceFrameErrorRate = _DtiProtocolPerformanceFrameErrorRate_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 3, 1, 2),
    _DtiProtocolPerformanceFrameErrorRate_Type()
)
dtiProtocolPerformanceFrameErrorRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceFrameErrorRate.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceFrameErrorRate.setUnits("FER")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceFrameErrorRate.setDescription("Frame Error Rate (FER) corresponds to the ratio of DTI protocol frames in error and the total of frames received during a period of time. Frames in error and total frames correspond to the delta of ifErrors and ifUcastPackets MIB objects respectively during the period of time defined by dtiFrameErrorRateInterval object. For the DTI server the FER value is based on the DTI client interval frames and for the DTI client, corresponds to the DTI server interval frames.")


class _DtiProtocolPerformancePeakToPeakJitter_Type(Integer32):
    """Custom type dtiProtocolPerformancePeakToPeakJitter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-10000, 10000),
    )


_DtiProtocolPerformancePeakToPeakJitter_Type.__name__ = "Integer32"
_DtiProtocolPerformancePeakToPeakJitter_Object = MibTableColumn
dtiProtocolPerformancePeakToPeakJitter = _DtiProtocolPerformancePeakToPeakJitter_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 3, 1, 3),
    _DtiProtocolPerformancePeakToPeakJitter_Type()
)
dtiProtocolPerformancePeakToPeakJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolPerformancePeakToPeakJitter.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolPerformancePeakToPeakJitter.setUnits("picoseconds")
if mibBuilder.loadTexts:
    dtiProtocolPerformancePeakToPeakJitter.setDescription("The maximum phase variation (with frequency components > 10 Hz) in the client frame with respect to the master clock and reported in the DTI client frame for the time interval specified in dtiProtocolControlJitterTimeInterval object.")


class _DtiProtocolPerformanceWander35Second_Type(Unsigned32):
    """Custom type dtiProtocolPerformanceWander35Second based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DtiProtocolPerformanceWander35Second_Type.__name__ = "Unsigned32"
_DtiProtocolPerformanceWander35Second_Object = MibTableColumn
dtiProtocolPerformanceWander35Second = _DtiProtocolPerformanceWander35Second_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 3, 1, 4),
    _DtiProtocolPerformanceWander35Second_Type()
)
dtiProtocolPerformanceWander35Second.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceWander35Second.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceWander35Second.setUnits("picoseconds")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceWander35Second.setDescription("The largest wander value observed by the server in a 35-second interval for the corresponding Client-Server connection.")


class _DtiProtocolPerformanceWanderTSeconds_Type(Unsigned32):
    """Custom type dtiProtocolPerformanceWanderTSeconds based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DtiProtocolPerformanceWanderTSeconds_Type.__name__ = "Unsigned32"
_DtiProtocolPerformanceWanderTSeconds_Object = MibTableColumn
dtiProtocolPerformanceWanderTSeconds = _DtiProtocolPerformanceWanderTSeconds_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 3, 1, 5),
    _DtiProtocolPerformanceWanderTSeconds_Type()
)
dtiProtocolPerformanceWanderTSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceWanderTSeconds.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceWanderTSeconds.setUnits("picoseconds")
if mibBuilder.loadTexts:
    dtiProtocolPerformanceWanderTSeconds.setDescription("The largest wander value observed by the server in a time interval defined by dtiWanderTimeInterval for the corresponding Client-Server connection.")
_DtiPathTraceabilityTable_Object = MibTable
dtiPathTraceabilityTable = _DtiPathTraceabilityTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4)
)
if mibBuilder.loadTexts:
    dtiPathTraceabilityTable.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityTable.setDescription("The Traceable Path information sent from the DTI server to the client. The traceability path includes node information about DTI root server and DTI server (proxy). The entries of this table are pointed by dtiProtocolTable in both DTI Server and Client. The DTI server may aggregate in a single entry all the root-to-server traceable paths that are common across multiple DTI clients.")
_DtiPathTraceabilityEntry_Object = MibTableRow
dtiPathTraceabilityEntry = _DtiPathTraceabilityEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1)
)
dtiPathTraceabilityEntry.setIndexNames(
    (0, "DTI-MIB", "dtiPathTraceabilityIndex"),
)
if mibBuilder.loadTexts:
    dtiPathTraceabilityEntry.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityEntry.setDescription("A conceptual row entry in the DTI Path Traceability table. This table is an expansion of the dtiProtocolTable for entries with dtiProtocolEntityType equal to 'server' and 'client'.")


class _DtiPathTraceabilityIndex_Type(Unsigned32):
    """Custom type dtiPathTraceabilityIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DtiPathTraceabilityIndex_Type.__name__ = "Unsigned32"
_DtiPathTraceabilityIndex_Object = MibTableColumn
dtiPathTraceabilityIndex = _DtiPathTraceabilityIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1, 1),
    _DtiPathTraceabilityIndex_Type()
)
dtiPathTraceabilityIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dtiPathTraceabilityIndex.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityIndex.setDescription("The index of this conceptual entry.")
_DtiPathTraceabilityRootServerInetAddrType_Type = InetAddressType
_DtiPathTraceabilityRootServerInetAddrType_Object = MibTableColumn
dtiPathTraceabilityRootServerInetAddrType = _DtiPathTraceabilityRootServerInetAddrType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1, 2),
    _DtiPathTraceabilityRootServerInetAddrType_Type()
)
dtiPathTraceabilityRootServerInetAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiPathTraceabilityRootServerInetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityRootServerInetAddrType.setDescription("The type of internet address for dtiPathTraceabilityRootServerInetAddr.")
_DtiPathTraceabilityRootServerInetAddr_Type = InetAddress
_DtiPathTraceabilityRootServerInetAddr_Object = MibTableColumn
dtiPathTraceabilityRootServerInetAddr = _DtiPathTraceabilityRootServerInetAddr_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1, 3),
    _DtiPathTraceabilityRootServerInetAddr_Type()
)
dtiPathTraceabilityRootServerInetAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiPathTraceabilityRootServerInetAddr.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityRootServerInetAddr.setDescription("The IP address of the clock synchronization root server. If this management entity has dtiServerExternalSource 'notExternal' this value returns an empty octet string and dtiPathTraceabilityRootServerInetAddrType. The type of this address is determined by the value of the dtiPathTraceabilityRootServerInetAddrType object.")
_DtiPathTraceabilityRootServerOutPhyIdx_Type = PhysicalIndex
_DtiPathTraceabilityRootServerOutPhyIdx_Object = MibTableColumn
dtiPathTraceabilityRootServerOutPhyIdx = _DtiPathTraceabilityRootServerOutPhyIdx_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1, 4),
    _DtiPathTraceabilityRootServerOutPhyIdx_Type()
)
dtiPathTraceabilityRootServerOutPhyIdx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiPathTraceabilityRootServerOutPhyIdx.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityRootServerOutPhyIdx.setDescription("The physical port number of the clock synchronization root server.")
_DtiPathTraceabilityServerInetAddrType_Type = InetAddressType
_DtiPathTraceabilityServerInetAddrType_Object = MibTableColumn
dtiPathTraceabilityServerInetAddrType = _DtiPathTraceabilityServerInetAddrType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1, 5),
    _DtiPathTraceabilityServerInetAddrType_Type()
)
dtiPathTraceabilityServerInetAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiPathTraceabilityServerInetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityServerInetAddrType.setDescription("The type of internet address for dtiPathTraceabilityServerInetAddr.")
_DtiPathTraceabilityServerInetAddr_Type = InetAddress
_DtiPathTraceabilityServerInetAddr_Object = MibTableColumn
dtiPathTraceabilityServerInetAddr = _DtiPathTraceabilityServerInetAddr_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1, 6),
    _DtiPathTraceabilityServerInetAddr_Type()
)
dtiPathTraceabilityServerInetAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiPathTraceabilityServerInetAddr.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityServerInetAddr.setDescription("The IP address of the clock synchronization server associated with this management entity. The type of this address is determined by the value of the dtiPathTraceabilityServerInetAddrType object.")
_DtiPathTraceabilityServerOutPhyIdx_Type = PhysicalIndex
_DtiPathTraceabilityServerOutPhyIdx_Object = MibTableColumn
dtiPathTraceabilityServerOutPhyIdx = _DtiPathTraceabilityServerOutPhyIdx_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1, 7),
    _DtiPathTraceabilityServerOutPhyIdx_Type()
)
dtiPathTraceabilityServerOutPhyIdx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiPathTraceabilityServerOutPhyIdx.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityServerOutPhyIdx.setDescription("The physical port number of the clock synchronization server associated with this management entity.")
_DtiPathTraceabilityRootServerProtVersion_Type = Unsigned32
_DtiPathTraceabilityRootServerProtVersion_Object = MibTableColumn
dtiPathTraceabilityRootServerProtVersion = _DtiPathTraceabilityRootServerProtVersion_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1, 8),
    _DtiPathTraceabilityRootServerProtVersion_Type()
)
dtiPathTraceabilityRootServerProtVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiPathTraceabilityRootServerProtVersion.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityRootServerProtVersion.setDescription("The DTI Protocol Version of the clock synchronization root server.")
_DtiPathTraceabilityServerProtVersion_Type = Unsigned32
_DtiPathTraceabilityServerProtVersion_Object = MibTableColumn
dtiPathTraceabilityServerProtVersion = _DtiPathTraceabilityServerProtVersion_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 4, 1, 9),
    _DtiPathTraceabilityServerProtVersion_Type()
)
dtiPathTraceabilityServerProtVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiPathTraceabilityServerProtVersion.setStatus("current")
if mibBuilder.loadTexts:
    dtiPathTraceabilityServerProtVersion.setDescription("The DTI Protocol Version of the clock synchronization server associated with this management entity.")
_DtiProtocolClientFsmStatsTable_Object = MibTable
dtiProtocolClientFsmStatsTable = _DtiProtocolClientFsmStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 6)
)
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsTable.setReference("DOCSIS Timing Interface Specification, DTI Client Mode Transition Diagram.")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsTable.setDescription("Statistics associated to the DTI client state machine. This table contains counters of the most significant DTI finite State machine transitions and states as reported in the DTI Client Frame. Below is a description of the State Transition and counters supported (not all State Transitions need object definitions): T1: Warmup to Free-run Normally once after the clock warms up. Rather than defining a counter for this state transition, the managed system updates the object ifDiscontinuity with the time when the clock performs a transition to Free-run State T2: Free-run to Fast Not defined counter. T2 = T3 + 1 T3: Fast to Free-run (dtiProtocolClientFsmStatsT3Count) T4: Fast to Normal (dtiProtocolClientFsmStatsT4Count) Counts the times the clock enters to the normal mode of operation. T5: Normal to Bridging Not defined counter. T5 = T6 + T7 T6: Bridging to Normal (dtiProtocolClientFsmStatsT6Count) T7: Bridging to Holdover (dtiProtocolClientFsmStatsT7Count) T8: Holdover to Fast No counter defined. If DTI Client State is Holdover, T8 = T7 - 1 other DTI Client State, T8 = T7 This table also includes the active time the DTI client is in Normal state(dtiProtocolClientFsmStatsNormalActiveTime) and Holdover state (dtiProtocolClientFsmStatsHoldoverActiveTime).")
_DtiProtocolClientFsmStatsEntry_Object = MibTableRow
dtiProtocolClientFsmStatsEntry = _DtiProtocolClientFsmStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 6, 1)
)
dtiProtocolClientFsmStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsEntry.setDescription("A conceptual row entry in the DTI FSM Statistics table. In the DTI Server (proxy) this table has an entry for each DTI client interface as well as an entry for each Server (proxy) interface to root server. In the DTI client there is an entry for each client interface.")
_DtiProtocolClientFsmStatsT3Count_Type = Counter32
_DtiProtocolClientFsmStatsT3Count_Object = MibTableColumn
dtiProtocolClientFsmStatsT3Count = _DtiProtocolClientFsmStatsT3Count_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 6, 1, 1),
    _DtiProtocolClientFsmStatsT3Count_Type()
)
dtiProtocolClientFsmStatsT3Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT3Count.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT3Count.setReference("DOCSIS Timing Interface Specification, DTI Client Mode Transition Diagram.")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT3Count.setDescription("Counts the Transition from Fast to Free-run state (T3). This transition occurs when the client aborts the clock acquisition due to a high Frame Error Rate.")
_DtiProtocolClientFsmStatsT4Count_Type = Counter32
_DtiProtocolClientFsmStatsT4Count_Object = MibTableColumn
dtiProtocolClientFsmStatsT4Count = _DtiProtocolClientFsmStatsT4Count_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 6, 1, 2),
    _DtiProtocolClientFsmStatsT4Count_Type()
)
dtiProtocolClientFsmStatsT4Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT4Count.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT4Count.setReference("DOCSIS Timing Interface Specification, DTI Client Mode Transition Diagram.")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT4Count.setDescription("Counts the Transition from Fast to Normal state (T4). This transition occurs when the client acquires for the first time or recovers a stable clock reference.")
_DtiProtocolClientFsmStatsT6Count_Type = Counter32
_DtiProtocolClientFsmStatsT6Count_Object = MibTableColumn
dtiProtocolClientFsmStatsT6Count = _DtiProtocolClientFsmStatsT6Count_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 6, 1, 3),
    _DtiProtocolClientFsmStatsT6Count_Type()
)
dtiProtocolClientFsmStatsT6Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT6Count.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT6Count.setReference("DOCSIS Timing Interface Specification, DTI Client Mode Transition Diagram.")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT6Count.setDescription("Counts the Transition from Bridging to Normal state (T6). This transition occurs when in Bridging mode the Frame Error rate is reduced and the DTI client recovers the clock reference before a bridging mode timeout.")
_DtiProtocolClientFsmStatsT7Count_Type = Counter32
_DtiProtocolClientFsmStatsT7Count_Object = MibTableColumn
dtiProtocolClientFsmStatsT7Count = _DtiProtocolClientFsmStatsT7Count_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 6, 1, 4),
    _DtiProtocolClientFsmStatsT7Count_Type()
)
dtiProtocolClientFsmStatsT7Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT7Count.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT7Count.setReference("DOCSIS Timing Interface Specification, DTI Client Mode Transition Diagram.")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsT7Count.setDescription("Counts the Transition from Bridging to Holdover state (T7). This transition occurs when the client is in Bridging mode, the bridging timeout expires and the DTI client enters in Holdover mode.")
_DtiProtocolClientFsmStatsNormalActiveTime_Type = Counter32
_DtiProtocolClientFsmStatsNormalActiveTime_Object = MibTableColumn
dtiProtocolClientFsmStatsNormalActiveTime = _DtiProtocolClientFsmStatsNormalActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 6, 1, 5),
    _DtiProtocolClientFsmStatsNormalActiveTime_Type()
)
dtiProtocolClientFsmStatsNormalActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsNormalActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsNormalActiveTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsNormalActiveTime.setReference("DOCSIS Timing Interface Specification, DTI Client Mode Transition Diagram.")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsNormalActiveTime.setDescription("The cumulative count in 10 KHz clock cycles the DTI client is being in Normal Mode. The percentage of time the DTI client is being operating in Normal Mode is calculated as the ratio of this object and sysUpTime within two consecutive measurements. Note that the value sysUpTime is given in hundreds of seconds, therefore it needs to be multiplied by 100.")
_DtiProtocolClientFsmStatsHoldoverActiveTime_Type = Counter32
_DtiProtocolClientFsmStatsHoldoverActiveTime_Object = MibTableColumn
dtiProtocolClientFsmStatsHoldoverActiveTime = _DtiProtocolClientFsmStatsHoldoverActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 1, 6, 1, 6),
    _DtiProtocolClientFsmStatsHoldoverActiveTime_Type()
)
dtiProtocolClientFsmStatsHoldoverActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsHoldoverActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsHoldoverActiveTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsHoldoverActiveTime.setReference("DOCSIS Timing Interface Specification, DTI Client Mode Transition Diagram.")
if mibBuilder.loadTexts:
    dtiProtocolClientFsmStatsHoldoverActiveTime.setDescription("The cumulative count in 10 KHz clock cycles the DTI client is being in Holdover Mode. The percentage of time the DTI client is being operating in Holdover Mode is calculated as the ratio of this object and sysUpTime within two consecutive measurements. Note that the value sysUpTime is given in hundreds of seconds; therefore it needs to be multiplied by 100.")
_DtiServerObjects_ObjectIdentity = ObjectIdentity
dtiServerObjects = _DtiServerObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2)
)
_DtiServerProperties_ObjectIdentity = ObjectIdentity
dtiServerProperties = _DtiServerProperties_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 1)
)


class _DtiServerRootClockType_Type(Integer32):
    """Custom type dtiServerRootClockType based on Integer32"""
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
        *(("ituI", 1),
          ("ituII", 2),
          ("ituIII", 3),
          ("st3", 4))
    )


_DtiServerRootClockType_Type.__name__ = "Integer32"
_DtiServerRootClockType_Object = MibScalar
dtiServerRootClockType = _DtiServerRootClockType_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 1, 1),
    _DtiServerRootClockType_Type()
)
dtiServerRootClockType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiServerRootClockType.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerRootClockType.setDescription("The clock type of the root server this server is connected. If dtiServerHopCount is 'root' the clock type is the self clock. 'ituI' corresponds to an ITU Type I clock. 'ituII' corresponds to an ITU Type II clock. 'ituIII' corresponds to an ITU Type III clock. 'st3' corresponds to an ANSI T1.101 ST3 clock.")


class _DtiServerHopCount_Type(Integer32):
    """Custom type dtiServerHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("root", 1),
          ("proxy", 2))
    )


_DtiServerHopCount_Type.__name__ = "Integer32"
_DtiServerHopCount_Object = MibScalar
dtiServerHopCount = _DtiServerHopCount_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 1, 2),
    _DtiServerHopCount_Type()
)
dtiServerHopCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiServerHopCount.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerHopCount.setDescription("This object indicates the type of the DTI server. 'root' indicates the server is the DTI root server. 'proxy' indicates the DTI server is connected to a root DTI server.")


class _DtiServerExternalTimingSource_Type(Integer32):
    """Custom type dtiServerExternalTimingSource based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noExternal", 1),
          ("gps", 2),
          ("network", 3))
    )


_DtiServerExternalTimingSource_Type.__name__ = "Integer32"
_DtiServerExternalTimingSource_Object = MibScalar
dtiServerExternalTimingSource = _DtiServerExternalTimingSource_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 1, 3),
    _DtiServerExternalTimingSource_Type()
)
dtiServerExternalTimingSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiServerExternalTimingSource.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerExternalTimingSource.setDescription("The type of external clock that provides the reference for this DTI server. 'none' indicates the DTI server has no timing reference input. 'gps' indicates the timing source is GPS. 'network' indicates the timing is obtained from a network such as a PDH, or SONET network.")


class _DtiServerToDSources_Type(Bits):
    """Custom type dtiServerToDSources based on Bits"""
    namedValues = NamedValues(
        *(("default", 0),
          ("userTime", 1),
          ("ntpv4", 2),
          ("gps", 3))
    )

_DtiServerToDSources_Type.__name__ = "Bits"
_DtiServerToDSources_Object = MibScalar
dtiServerToDSources = _DtiServerToDSources_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 1, 4),
    _DtiServerToDSources_Type()
)
dtiServerToDSources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dtiServerToDSources.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerToDSources.setDescription("Indicates the DTI Server's registered Time of Day sources. A bit set to '1' has the following meaning: 'default' the internal DTI Server ToD reference without external updates. 'userTime' indicates the capability of ToD being set by a manager entity either setting dtiServerGlobalToDValue or dtiProtocolControlToDValue. 'ntpv4' indicates support of NTP Network Time Protocol version 4. 'gps' indicates support of GPS ToD gpssec. The initialization or configuration of GPS or NTPv4 ToD sources is not defined in this MIB module.")
_DtiServerGlobalParameters_ObjectIdentity = ObjectIdentity
dtiServerGlobalParameters = _DtiServerGlobalParameters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 2)
)


class _DtiServerGlobalTimeInterval_Type(Unsigned32):
    """Custom type dtiServerGlobalTimeInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_DtiServerGlobalTimeInterval_Type.__name__ = "Unsigned32"
_DtiServerGlobalTimeInterval_Object = MibScalar
dtiServerGlobalTimeInterval = _DtiServerGlobalTimeInterval_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 2, 1),
    _DtiServerGlobalTimeInterval_Type()
)
dtiServerGlobalTimeInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiServerGlobalTimeInterval.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerGlobalTimeInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    dtiServerGlobalTimeInterval.setDescription("The time interval used to calculate dtiProtocolPerformanceDelay and dtiProtocolPerformanceWanderTSeconds for all Client-Server connections of the managed system. A set to this object overrides all the entries of dtiProtocolControlTimeInterval previously configured. The value zero indicates the Wander for T Seconds and Protocol Delay is not calculated.")


class _DtiServerGlobalErrorRateInterval_Type(Unsigned32):
    """Custom type dtiServerGlobalErrorRateInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_DtiServerGlobalErrorRateInterval_Type.__name__ = "Unsigned32"
_DtiServerGlobalErrorRateInterval_Object = MibScalar
dtiServerGlobalErrorRateInterval = _DtiServerGlobalErrorRateInterval_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 2, 2),
    _DtiServerGlobalErrorRateInterval_Type()
)
dtiServerGlobalErrorRateInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiServerGlobalErrorRateInterval.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerGlobalErrorRateInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    dtiServerGlobalErrorRateInterval.setDescription("The time interval used to calculate the value of dtiProtocolPerformanceFrameErrorRate for all Client-Server connections of the managed system. A set to this object overrides all the entries of dtiProtocolControlErrorRateInterval previously configured. The value zero indicates no current FER measurements are being taken.")


class _DtiServerGlobalJitterTimeInterval_Type(Unsigned32):
    """Custom type dtiServerGlobalJitterTimeInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_DtiServerGlobalJitterTimeInterval_Type.__name__ = "Unsigned32"
_DtiServerGlobalJitterTimeInterval_Object = MibScalar
dtiServerGlobalJitterTimeInterval = _DtiServerGlobalJitterTimeInterval_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 2, 3),
    _DtiServerGlobalJitterTimeInterval_Type()
)
dtiServerGlobalJitterTimeInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiServerGlobalJitterTimeInterval.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerGlobalJitterTimeInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    dtiServerGlobalJitterTimeInterval.setDescription("The time interval used to calculate dtiProtocolPerformancePeakToPeakJitter for all Client-Server connections of the managed system. A set to this object overrides all the entries of dtiProtocolControlErrorRateInterval previously configured. The value zero indicates no Jitter measurements are being taken.")


class _DtiServerGlobalToDMethod_Type(Integer32):
    """Custom type dtiServerGlobalToDMethod based on Integer32"""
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
        *(("default", 1),
          ("userTime", 2),
          ("ntpv4", 3),
          ("gps", 4))
    )


_DtiServerGlobalToDMethod_Type.__name__ = "Integer32"
_DtiServerGlobalToDMethod_Object = MibScalar
dtiServerGlobalToDMethod = _DtiServerGlobalToDMethod_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 2, 4),
    _DtiServerGlobalToDMethod_Type()
)
dtiServerGlobalToDMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiServerGlobalToDMethod.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerGlobalToDMethod.setDescription("Selects the type of ToD Source for the DTI server operation. The set of this object to its enumerated values is described below: 'default' instructs the DTI server to use the last ToD reference as the value for its internal clock. 'userTime' instructs the DTI server to use the value of dtiServerGlobalToDValue for the DTI server internal time ticks clock. 'ntpv4' instructs the DTI server to use the NTP Network Time Protocol version 4 as the ToD reference. 'gps' instructs the DTI server to use the GPS gpssec ToD as the ToD reference. It is recommended to reject an SNMP SET to a particular ToD method if such ToD capability is not active or requires other configuration steps. A successful set of this object sets to a zero length string all the DTI Client-Server connections that previously were set via dtiProtocolControlToDValue to particular ToD Values.")


class _DtiServerGlobalToDValue_Type(OctetString):
    """Custom type dtiServerGlobalToDValue based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(33, 33),
    )


_DtiServerGlobalToDValue_Type.__name__ = "OctetString"
_DtiServerGlobalToDValue_Object = MibScalar
dtiServerGlobalToDValue = _DtiServerGlobalToDValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 2, 2, 5),
    _DtiServerGlobalToDValue_Type()
)
dtiServerGlobalToDValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dtiServerGlobalToDValue.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerGlobalToDValue.setDescription("The control object to specify the ToD value for all DTI server Client-Server connections. The format of this object is DDDDD.YYYY/MM/DD.HH:MM:SS.SHH:F.D independent of being transmitted in short or verbose message format in the DTI Server Frame. A set of this object to a valid value different of zero length string automatically sets dtiServerGlobalToDMethod to 'userTime'. Setting this object to zero re-establishes the ToD source to the current Server ToD reference dtiServerGlobalToDMethod 'default', 'ntpProtocol' or 'gps'.")
_DtiClientObjects_ObjectIdentity = ObjectIdentity
dtiClientObjects = _DtiClientObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 1, 3)
)
_DtiMibConformance_ObjectIdentity = ObjectIdentity
dtiMibConformance = _DtiMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 2)
)
_DtiMibCompliances_ObjectIdentity = ObjectIdentity
dtiMibCompliances = _DtiMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 2, 1)
)
_DtiMibGroups_ObjectIdentity = ObjectIdentity
dtiMibGroups = _DtiMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 2, 2)
)

# Managed Objects groups

dtiBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 2, 2, 1)
)
dtiBaseGroup.setObjects(
      *(("DTI-MIB", "dtiProtocolServerToDState"),
        ("DTI-MIB", "dtiProtocolEntityType"),
        ("DTI-MIB", "dtiProtocolClientClockType"),
        ("DTI-MIB", "dtiProtocolServerStatusFlag"),
        ("DTI-MIB", "dtiProtocolClientStatusFlag"),
        ("DTI-MIB", "dtiProtocolServerToDType"),
        ("DTI-MIB", "dtiProtocolServerToDValue"),
        ("DTI-MIB", "dtiProtocolServerCableAdvanceFlag"),
        ("DTI-MIB", "dtiProtocolServerCableAdvanceValue"),
        ("DTI-MIB", "dtiProtocolClientPhaseError"),
        ("DTI-MIB", "dtiProtocolClientVersion"),
        ("DTI-MIB", "dtiProtocolClientPathTraceability"),
        ("DTI-MIB", "dtiPathTraceabilityRootServerInetAddrType"),
        ("DTI-MIB", "dtiPathTraceabilityRootServerInetAddr"),
        ("DTI-MIB", "dtiPathTraceabilityRootServerOutPhyIdx"),
        ("DTI-MIB", "dtiPathTraceabilityServerInetAddrType"),
        ("DTI-MIB", "dtiPathTraceabilityServerInetAddr"),
        ("DTI-MIB", "dtiPathTraceabilityServerOutPhyIdx"),
        ("DTI-MIB", "dtiPathTraceabilityRootServerProtVersion"),
        ("DTI-MIB", "dtiPathTraceabilityServerProtVersion"),
        ("DTI-MIB", "dtiProtocolPerformanceDelay"),
        ("DTI-MIB", "dtiProtocolPerformanceFrameErrorRate"),
        ("DTI-MIB", "dtiProtocolPerformancePeakToPeakJitter"),
        ("DTI-MIB", "dtiProtocolPerformanceWander35Second"),
        ("DTI-MIB", "dtiProtocolPerformanceWanderTSeconds"),
        ("DTI-MIB", "dtiProtocolServerClientStableFlag"))
)
if mibBuilder.loadTexts:
    dtiBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    dtiBaseGroup.setDescription("Group of object applicable to DTI Server and DTI Client.")

dtiServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 2, 2, 2)
)
dtiServerGroup.setObjects(
      *(("DTI-MIB", "dtiProtocolControlTimeInterval"),
        ("DTI-MIB", "dtiProtocolControlErrorRateInterval"),
        ("DTI-MIB", "dtiProtocolControlJitterTimeInterval"),
        ("DTI-MIB", "dtiProtocolControlTestMode"),
        ("DTI-MIB", "dtiProtocolControlToDValue"),
        ("DTI-MIB", "dtiServerRootClockType"),
        ("DTI-MIB", "dtiServerHopCount"),
        ("DTI-MIB", "dtiServerExternalTimingSource"),
        ("DTI-MIB", "dtiServerToDSources"),
        ("DTI-MIB", "dtiServerGlobalTimeInterval"),
        ("DTI-MIB", "dtiServerGlobalErrorRateInterval"),
        ("DTI-MIB", "dtiServerGlobalJitterTimeInterval"),
        ("DTI-MIB", "dtiServerGlobalToDMethod"),
        ("DTI-MIB", "dtiServerGlobalToDValue"))
)
if mibBuilder.loadTexts:
    dtiServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    dtiServerGroup.setDescription("Group of objects applicable to DTI Server only.")

dtiClientGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 2, 2, 3)
)
dtiClientGroup.setObjects(
      *(("DTI-MIB", "dtiProtocolClientFsmStatsT3Count"),
        ("DTI-MIB", "dtiProtocolClientFsmStatsT4Count"),
        ("DTI-MIB", "dtiProtocolClientFsmStatsT6Count"),
        ("DTI-MIB", "dtiProtocolClientFsmStatsT7Count"),
        ("DTI-MIB", "dtiProtocolClientFsmStatsNormalActiveTime"),
        ("DTI-MIB", "dtiProtocolClientFsmStatsHoldoverActiveTime"))
)
if mibBuilder.loadTexts:
    dtiClientGroup.setStatus("current")
if mibBuilder.loadTexts:
    dtiClientGroup.setDescription("Group of objects applicable to DTI Client.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

dtiMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7, 2, 1, 1)
)
dtiMibCompliance.setObjects(
      *(("DTI-MIB", "dtiBaseGroup"),
        ("DTI-MIB", "dtiServerGroup"),
        ("DTI-MIB", "dtiClientGroup"))
)
if mibBuilder.loadTexts:
    dtiMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    dtiMibCompliance.setDescription("The compliance statement for DTI.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DTI-MIB",
    **{"DtiCableAdvance": DtiCableAdvance,
       "dtiMib": dtiMib,
       "dtiNotifications": dtiNotifications,
       "dtiMibObjects": dtiMibObjects,
       "dtiProtocolObjects": dtiProtocolObjects,
       "dtiProtocolTable": dtiProtocolTable,
       "dtiProtocolEntry": dtiProtocolEntry,
       "dtiProtocolEntityType": dtiProtocolEntityType,
       "dtiProtocolClientClockType": dtiProtocolClientClockType,
       "dtiProtocolServerStatusFlag": dtiProtocolServerStatusFlag,
       "dtiProtocolClientStatusFlag": dtiProtocolClientStatusFlag,
       "dtiProtocolServerToDState": dtiProtocolServerToDState,
       "dtiProtocolServerToDType": dtiProtocolServerToDType,
       "dtiProtocolServerToDValue": dtiProtocolServerToDValue,
       "dtiProtocolServerCableAdvanceFlag": dtiProtocolServerCableAdvanceFlag,
       "dtiProtocolServerCableAdvanceValue": dtiProtocolServerCableAdvanceValue,
       "dtiProtocolClientPhaseError": dtiProtocolClientPhaseError,
       "dtiProtocolClientVersion": dtiProtocolClientVersion,
       "dtiProtocolClientPathTraceability": dtiProtocolClientPathTraceability,
       "dtiProtocolServerClientStableFlag": dtiProtocolServerClientStableFlag,
       "dtiProtocolControlTable": dtiProtocolControlTable,
       "dtiProtocolControlEntry": dtiProtocolControlEntry,
       "dtiProtocolControlTimeInterval": dtiProtocolControlTimeInterval,
       "dtiProtocolControlErrorRateInterval": dtiProtocolControlErrorRateInterval,
       "dtiProtocolControlJitterTimeInterval": dtiProtocolControlJitterTimeInterval,
       "dtiProtocolControlTestMode": dtiProtocolControlTestMode,
       "dtiProtocolControlToDValue": dtiProtocolControlToDValue,
       "dtiProtocolPerformanceTable": dtiProtocolPerformanceTable,
       "dtiProtocolPerformanceEntry": dtiProtocolPerformanceEntry,
       "dtiProtocolPerformanceDelay": dtiProtocolPerformanceDelay,
       "dtiProtocolPerformanceFrameErrorRate": dtiProtocolPerformanceFrameErrorRate,
       "dtiProtocolPerformancePeakToPeakJitter": dtiProtocolPerformancePeakToPeakJitter,
       "dtiProtocolPerformanceWander35Second": dtiProtocolPerformanceWander35Second,
       "dtiProtocolPerformanceWanderTSeconds": dtiProtocolPerformanceWanderTSeconds,
       "dtiPathTraceabilityTable": dtiPathTraceabilityTable,
       "dtiPathTraceabilityEntry": dtiPathTraceabilityEntry,
       "dtiPathTraceabilityIndex": dtiPathTraceabilityIndex,
       "dtiPathTraceabilityRootServerInetAddrType": dtiPathTraceabilityRootServerInetAddrType,
       "dtiPathTraceabilityRootServerInetAddr": dtiPathTraceabilityRootServerInetAddr,
       "dtiPathTraceabilityRootServerOutPhyIdx": dtiPathTraceabilityRootServerOutPhyIdx,
       "dtiPathTraceabilityServerInetAddrType": dtiPathTraceabilityServerInetAddrType,
       "dtiPathTraceabilityServerInetAddr": dtiPathTraceabilityServerInetAddr,
       "dtiPathTraceabilityServerOutPhyIdx": dtiPathTraceabilityServerOutPhyIdx,
       "dtiPathTraceabilityRootServerProtVersion": dtiPathTraceabilityRootServerProtVersion,
       "dtiPathTraceabilityServerProtVersion": dtiPathTraceabilityServerProtVersion,
       "dtiProtocolClientFsmStatsTable": dtiProtocolClientFsmStatsTable,
       "dtiProtocolClientFsmStatsEntry": dtiProtocolClientFsmStatsEntry,
       "dtiProtocolClientFsmStatsT3Count": dtiProtocolClientFsmStatsT3Count,
       "dtiProtocolClientFsmStatsT4Count": dtiProtocolClientFsmStatsT4Count,
       "dtiProtocolClientFsmStatsT6Count": dtiProtocolClientFsmStatsT6Count,
       "dtiProtocolClientFsmStatsT7Count": dtiProtocolClientFsmStatsT7Count,
       "dtiProtocolClientFsmStatsNormalActiveTime": dtiProtocolClientFsmStatsNormalActiveTime,
       "dtiProtocolClientFsmStatsHoldoverActiveTime": dtiProtocolClientFsmStatsHoldoverActiveTime,
       "dtiServerObjects": dtiServerObjects,
       "dtiServerProperties": dtiServerProperties,
       "dtiServerRootClockType": dtiServerRootClockType,
       "dtiServerHopCount": dtiServerHopCount,
       "dtiServerExternalTimingSource": dtiServerExternalTimingSource,
       "dtiServerToDSources": dtiServerToDSources,
       "dtiServerGlobalParameters": dtiServerGlobalParameters,
       "dtiServerGlobalTimeInterval": dtiServerGlobalTimeInterval,
       "dtiServerGlobalErrorRateInterval": dtiServerGlobalErrorRateInterval,
       "dtiServerGlobalJitterTimeInterval": dtiServerGlobalJitterTimeInterval,
       "dtiServerGlobalToDMethod": dtiServerGlobalToDMethod,
       "dtiServerGlobalToDValue": dtiServerGlobalToDValue,
       "dtiClientObjects": dtiClientObjects,
       "dtiMibConformance": dtiMibConformance,
       "dtiMibCompliances": dtiMibCompliances,
       "dtiMibCompliance": dtiMibCompliance,
       "dtiMibGroups": dtiMibGroups,
       "dtiBaseGroup": dtiBaseGroup,
       "dtiServerGroup": dtiServerGroup,
       "dtiClientGroup": dtiClientGroup}
)
