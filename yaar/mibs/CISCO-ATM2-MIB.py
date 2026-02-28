# SNMP MIB module (CISCO-ATM2-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM2-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:49 2026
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

(atmInterfaceConfEntry,) = mibBuilder.importSymbols(
    "ATM-MIB",
    "atmInterfaceConfEntry")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoAtm2MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 23)
)
if mibBuilder.loadTexts:
    ciscoAtm2MIB.setRevisions(
        ("1998-03-04 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAtm2MIB.setLastUpdated("9803040000Z")
if mibBuilder.loadTexts:
    ciscoAtm2MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtm2MIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtm2MIB.setDescription("This MIB Module is a supplement to the ATM-MIB [1]. It is an adaptation of a portion of the ATOMMIB supplemental MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Ciscoatm2MIBObjects_ObjectIdentity = ObjectIdentity
ciscoatm2MIBObjects = _Ciscoatm2MIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1)
)
_CiscoatmSigStatTable_Object = MibTable
ciscoatmSigStatTable = _CiscoatmSigStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoatmSigStatTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigStatTable.setDescription("This table contains ATM interface signalling monitoring , one entry per ATM signalling interface.")
_CiscoatmSigStatEntry_Object = MibTableRow
ciscoatmSigStatEntry = _CiscoatmSigStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1)
)
ciscoatmSigStatEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ciscoatmSigStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigStatEntry.setDescription("This list contains signalling statistics variables.")
_CiscoatmSigSSCOPConEvents_Type = Counter32
_CiscoatmSigSSCOPConEvents_Object = MibTableColumn
ciscoatmSigSSCOPConEvents = _CiscoatmSigSSCOPConEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 5),
    _CiscoatmSigSSCOPConEvents_Type()
)
ciscoatmSigSSCOPConEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigSSCOPConEvents.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSSCOPConEvents.setDescription("SSCOP Connection Events Counter. This counter counts the sum of the following errors: 1) SSCOP Connection Disconnect Counter The abnormal occurrence of this event is characterized by the expiry of Timer_NO_RESPONSE. (This event is communicated to the layer management with MAA-ERROR code P. See ITU-T Q.2110 [13].) 2) SSCOP Connection Initiation Failure This condition indicates the inability to establish an SSCOP connection. This event occurs whenever the number of expiries of the connection control timer (Timer_CC) exceeds the MaxCC or upon receipt of a connection reject message BGREJ PDU. (This event is communicated to layer management with MAA-ERROR code O. See ITU-T Q.2110.) 3) SSCOP Connection Re-Establ/Resynch This event occurs upon receipt of a BGN PDU or RESYNC PDU.")
_CiscoatmSigSSCOPErrdPdus_Type = Counter32
_CiscoatmSigSSCOPErrdPdus_Object = MibTableColumn
ciscoatmSigSSCOPErrdPdus = _CiscoatmSigSSCOPErrdPdus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 6),
    _CiscoatmSigSSCOPErrdPdus_Type()
)
ciscoatmSigSSCOPErrdPdus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigSSCOPErrdPdus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSSCOPErrdPdus.setDescription("SSCOP Errored PDUs Counter. This counter counts the sum of the following errors: 1) Invalid PDUs. These are defined in SSCOP and consist of PDUs with incorrect length (MAA-ERROR code U), undefined PDU type code or not 32-bit aligned. 2) PDUs that result in MAA error codes and are discarded See Errors A-M and Q-T defined in ITU-T Q.2110 [13].")
_CiscoatmSigDetectSetupAttempts_Type = Counter32
_CiscoatmSigDetectSetupAttempts_Object = MibTableColumn
ciscoatmSigDetectSetupAttempts = _CiscoatmSigDetectSetupAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 7),
    _CiscoatmSigDetectSetupAttempts_Type()
)
ciscoatmSigDetectSetupAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigDetectSetupAttempts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigDetectSetupAttempts.setDescription("Call Setup Attempts Counter. This counter counts the number of call setup attempts(both successful and unsuccessful) detected on this interface.")
_CiscoatmSigEmitSetupAttempts_Type = Counter32
_CiscoatmSigEmitSetupAttempts_Object = MibTableColumn
ciscoatmSigEmitSetupAttempts = _CiscoatmSigEmitSetupAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 8),
    _CiscoatmSigEmitSetupAttempts_Type()
)
ciscoatmSigEmitSetupAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigEmitSetupAttempts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigEmitSetupAttempts.setDescription("Call Setup Attempts Counter. This counter counts the number of call setup attempts(both successful and unsuccessful) transmitted on this interface.")
_CiscoatmSigDetectUnavailRoutes_Type = Counter32
_CiscoatmSigDetectUnavailRoutes_Object = MibTableColumn
ciscoatmSigDetectUnavailRoutes = _CiscoatmSigDetectUnavailRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 9),
    _CiscoatmSigDetectUnavailRoutes_Type()
)
ciscoatmSigDetectUnavailRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigDetectUnavailRoutes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigDetectUnavailRoutes.setDescription("Number of Route Unavailability detected on this interface. This counter is incremented when a RELEASE, RELEASE COMPLETE (only when not preceded by a RELEASE mesg for the same call), ADD PARTY REJECT, or STATUS message that contains one of the following cause code values is received (Note: These cause values apply to both UNI3.0 and UNI3.1): Cause Value Meaning 1 unallocated (unassigned) number 2 no route to specified transit network 3 no route to destination 88 incompatible destination NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigEmitUnavailRoutes_Type = Counter32
_CiscoatmSigEmitUnavailRoutes_Object = MibTableColumn
ciscoatmSigEmitUnavailRoutes = _CiscoatmSigEmitUnavailRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 10),
    _CiscoatmSigEmitUnavailRoutes_Type()
)
ciscoatmSigEmitUnavailRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigEmitUnavailRoutes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigEmitUnavailRoutes.setDescription("Number of Route Unavailability transmitted from this interface. This counter is incremented when a RELEASE, RELEASE COMPLETE (only when not preceded by a RELEASE mesg for the same call), ADD PARTY REJECT, or STATUS message that contains one of the following cause code values is transmitted (Note: These cause values apply to both UNI3.0 and UNI3.1): Cause Value Meaning 1 unallocated (unassigned) number 2 no route to specified transit network 3 no route to destination NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigDetectUnavailResrcs_Type = Counter32
_CiscoatmSigDetectUnavailResrcs_Object = MibTableColumn
ciscoatmSigDetectUnavailResrcs = _CiscoatmSigDetectUnavailResrcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 11),
    _CiscoatmSigDetectUnavailResrcs_Type()
)
ciscoatmSigDetectUnavailResrcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigDetectUnavailResrcs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigDetectUnavailResrcs.setDescription("Number of Resource Unavailability detected on this interfrace. This counter is incremented when a RELEASE, RELEASE COMPLETE (only when not preceded by a RELEASE mesg for the same call), ADD PARTY REJECT, or STATUS message that contains one of the following cause code values is received (Note: These cause values apply to both UNI3.0 and UNI3.1 unless otherwise stated): Cause Value Meaning 35 requested VPCI/VCI not available 37 user cell rate not available (UNI3.1 only) 38 network out of order 41 temporary failure 45 no VPCI/VCI available 47 resource unavailable, unspecified 49 Quality of Service unavailable 51 user cell rate not available (UNI3.0 only) 58 bearer capability not presently available 63 Service or option not available, unspecified 92 too many pending add party requests NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigEmitUnavailResrcs_Type = Counter32
_CiscoatmSigEmitUnavailResrcs_Object = MibTableColumn
ciscoatmSigEmitUnavailResrcs = _CiscoatmSigEmitUnavailResrcs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 12),
    _CiscoatmSigEmitUnavailResrcs_Type()
)
ciscoatmSigEmitUnavailResrcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigEmitUnavailResrcs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigEmitUnavailResrcs.setDescription("Number of Resource Unavailability transmitted from this interfrace. This counter is incremented when a RELEASE, RELEASE COMPLETE (only when not preceded by a RELEASE mesg for the same call), ADD PARTY REJECT, or STATUS message that contains one of the following cause code values is transmitted (Note: These cause values apply to both UNI3.0 and UNI3.1 unless otherwise stated): Cause Value Meaning 35 requested VPCI/VCI not available 37 user cell rate not available (UNI3.1 only) 38 network out of order 41 temporary failure 45 no VPCI/VCI available 47 resource unavailable, unspecified 49 Quality of Service unavailable 51 user cell rate not available (UNI3.0 only) 58 bearer capability not presently available 63 Service or option not available, unspecified 92 too many pending add party requests NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigDetectCldPtyEvents_Type = Counter32
_CiscoatmSigDetectCldPtyEvents_Object = MibTableColumn
ciscoatmSigDetectCldPtyEvents = _CiscoatmSigDetectCldPtyEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 13),
    _CiscoatmSigDetectCldPtyEvents_Type()
)
ciscoatmSigDetectCldPtyEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigDetectCldPtyEvents.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigDetectCldPtyEvents.setDescription("Number of Called Party Responsible For Unsuccessful Call detected on this interface. This counter is incremented when a RELEASE, RELEASE COMPLETE (only when not preceded by a RELEASE mesg for the same call), ADD PARTY REJECT, or STATUS message that contains one of the following cause code values is received (Note: These cause values apply to both UNI3.0 and UNI3.1): Cause Value Meaning 17 user busy 18 no user responding 21 call rejected 22 number changed 23 user rejects all calls with calling line id restriction (CLIR) 27 destination out of order 31 normal, unspecified 88 incompatible destination NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted. Note: Cause Value #30 'response to STATUS ENQUIRY' was not included in this memo since it did not apply to a hard failure.")
_CiscoatmSigEmitCldPtyEvents_Type = Counter32
_CiscoatmSigEmitCldPtyEvents_Object = MibTableColumn
ciscoatmSigEmitCldPtyEvents = _CiscoatmSigEmitCldPtyEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 14),
    _CiscoatmSigEmitCldPtyEvents_Type()
)
ciscoatmSigEmitCldPtyEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigEmitCldPtyEvents.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigEmitCldPtyEvents.setDescription("Number of Called Party Responsible For Unsuccessful Call transmitted from this interface. This counter is incremented when a RELEASE, RELEASE COMPLETE (only when not preceded by a RELEASE mesg for the same call), ADD PARTY REJECT, or STATUS message that contains one of the following cause code values is transmitted (Note: These cause values apply to both UNI3.0 and UNI3.1): Cause Value Meaning 17 user busy 18 no user responding 21 call rejected 22 number changed 23 user rejects all calls with calling line id restriction (CLIR) 27 destination out of order 31 normal, unspecified 88 incompatible destination NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted. Note: Cause Value #30 'response to STATUS ENQUIRY' was not included in this memo since it did not apply to a hard failure.")
_CiscoatmSigDetectMsgErrors_Type = Counter32
_CiscoatmSigDetectMsgErrors_Object = MibTableColumn
ciscoatmSigDetectMsgErrors = _CiscoatmSigDetectMsgErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 15),
    _CiscoatmSigDetectMsgErrors_Type()
)
ciscoatmSigDetectMsgErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigDetectMsgErrors.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigDetectMsgErrors.setDescription("Number of Incorrect Messages detected on this interface. The Incorrect Messages Counter reflects any sort of incorrect information in a message. This includes: - RELEASE, RELEASE COMPLETE, ADD PARTY REJECT, and STATUS messages transmitted, that contain any of the Cause values listed below. - Ignored messages. These messages are dropped because the message was so damaged that it could not be further processed. A list of dropped messages is compiled below: 1. Message with invalid protocol discriminator 2. Message with errors in the call reference I.E. - Bits 5-8 of the first octet not equal to '0000' - Bits 1-4 of the first octet indicating a length other than 3 octets - RELEASE COMPLETE message received with a call reference that does not relate to a call active or in progress - SETUP message received with call reference flag incorrectly set to 1 - SETUP message received with a call reference for a call that is already active or in progress. 3. Message too short The following cause values are monitored by this counter (Note: These cause values apply to both UNI3.0 and UNI3.1 unless otherwise stated): Cause Value Meaning 10 VPCI/VCI unacceptable (UNI3.0 only) 36 VPCI/VCI assignment failure (UNI3.1 only) 81 invalid call reference value 82 identified channel does not exist 89 invalid endpoint reference 96 mandatory information element is missing 97 message type non-existent or not implemented 99 information element non-existent or not implemented 100 invalid information element contents 101 message not compatible with call state 104 incorrect message length 111 protocol error, unspecified NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigEmitMsgErrors_Type = Counter32
_CiscoatmSigEmitMsgErrors_Object = MibTableColumn
ciscoatmSigEmitMsgErrors = _CiscoatmSigEmitMsgErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 16),
    _CiscoatmSigEmitMsgErrors_Type()
)
ciscoatmSigEmitMsgErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigEmitMsgErrors.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigEmitMsgErrors.setDescription("Number of Incorrect Messages detected on this interface. The Incorrect Messages Counter reflects any sort of incorrect information in a message. This includes: - RELEASE, RELEASE COMPLETE, ADD PARTY REJECT, and STATUS messages transmitted or received, that contain any of the Cause values listed below. - Ignored messages. These messages are dropped because the message was so damaged that it could not be further processed. A list of dropped messages is compiled below: 1. Message with invalid protocol discriminator 2. Message with errors in the call reference I.E. - Bits 5-8 of the first octet not equal to '0000' - Bits 1-4 of the first octet indicating a length other than 3 octets - RELEASE COMPLETE message received with a call reference that does not relate to a call active or in progress - SETUP message received with call reference flag incorrectly set to 1 - SETUP message received with a call reference for a call that is already active or in progress. 3. Message too short The following cause values are monitored by this counter (Note: These cause values apply to both UNI3.0 and UNI3.1 unless otherwise stated): Cause Value Meaning 10 VPCI/VCI unacceptable (UNI3.0 only) 36 VPCI/VCI assignment failure (UNI3.1 only) 81 invalid call reference value 82 identified channel does not exist 89 invalid endpoint reference 96 mandatory information element is missing 97 message type non-existent or not implemented 99 information element non-existent or not implemented 100 invalid information element contents 101 message not compatible with call state 104 incorrect message length 111 protocol error, unspecified NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigDetectClgPtyEvents_Type = Counter32
_CiscoatmSigDetectClgPtyEvents_Object = MibTableColumn
ciscoatmSigDetectClgPtyEvents = _CiscoatmSigDetectClgPtyEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 17),
    _CiscoatmSigDetectClgPtyEvents_Type()
)
ciscoatmSigDetectClgPtyEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigDetectClgPtyEvents.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigDetectClgPtyEvents.setDescription("Number of Calling Party Events detected on this interface. This counter monitors error events that occur due to the originating user doing something wrong. This counter is incremented when a RELEASE, RELEASE COMPLETE (only when not preceded by a RELEASE mesg for the same call), ADD PARTY REJECT, or STATUS message that contains one of the following cause code values is received (Note: These cause values apply to both UNI3.0 and UNI3.1): Cause Value Meaning 28 invalid number format (address incomplete) 43 access information discarded 57 bearer capability not authorized 65 bearer capability not implemented 73 unsupported combination of traffic parameters 78 AAL parameters cannot be supported (UNI3.1 only) 91 invalid transit network selection 93 AAL parameters cannot be supported (UNI3.0 only) NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigEmitClgPtyEvents_Type = Counter32
_CiscoatmSigEmitClgPtyEvents_Object = MibTableColumn
ciscoatmSigEmitClgPtyEvents = _CiscoatmSigEmitClgPtyEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 18),
    _CiscoatmSigEmitClgPtyEvents_Type()
)
ciscoatmSigEmitClgPtyEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigEmitClgPtyEvents.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigEmitClgPtyEvents.setDescription("Number of Calling Party Events transmitted from this interface. This counter monitors error events that occur due to the originating user doing something wrong. This counter is incremented when a RELEASE, RELEASE COMPLETE (only when not preceded by a RELEASE mesg for the same call), ADD PARTY REJECT, or STATUS message that contains one of the following cause code values is transmitted (Note: These cause values apply to both UNI3.0 and UNI3.1): Cause Value Meaning 28 invalid number format (address incomplete) 43 access information discarded 57 bearer capability not authorized 65 bearer capability not implemented 73 unsupported combination of traffic parameters 78 AAL parameters cannot be supported (UNI3.1 only) 91 invalid transit network selection 93 AAL parameters cannot be supported (UNI3.0 only) NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigDetectTimerExpireds_Type = Counter32
_CiscoatmSigDetectTimerExpireds_Object = MibTableColumn
ciscoatmSigDetectTimerExpireds = _CiscoatmSigDetectTimerExpireds_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 19),
    _CiscoatmSigDetectTimerExpireds_Type()
)
ciscoatmSigDetectTimerExpireds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigDetectTimerExpireds.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigDetectTimerExpireds.setDescription("Number of Timer Expiries detected on this interface. The Timer Expiries Counter provides a count of network timer expiries, and to some extent, host or switch timer expiries. The conditions for incrementing this counter are: - Expiry of any network timer - Receipt of a RELEASE or RELEASE COMPLETE message with Cause #102, 'recovery on timer expiry'. NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigEmitTimerExpireds_Type = Counter32
_CiscoatmSigEmitTimerExpireds_Object = MibTableColumn
ciscoatmSigEmitTimerExpireds = _CiscoatmSigEmitTimerExpireds_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 20),
    _CiscoatmSigEmitTimerExpireds_Type()
)
ciscoatmSigEmitTimerExpireds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigEmitTimerExpireds.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigEmitTimerExpireds.setDescription("Number of Timer Expiries transmitted from this interface. The Timer Expiries Counter provides a count of network timer expiries, and to some extent, host or switch timer expiries. The conditions for incrementing this counter are: - Expiry of any network timer - Receipt of a RELEASE or RELEASE COMPLETE message with Cause #102, 'recovery on timer expiry'. NOTE: For this counter, RELEASE COMPLETE messages that are a reply to a previous RELEASE message and contain the same cause value, are redundant (for counting purposes) and should not be counted.")
_CiscoatmSigDetectRestarts_Type = Counter32
_CiscoatmSigDetectRestarts_Object = MibTableColumn
ciscoatmSigDetectRestarts = _CiscoatmSigDetectRestarts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 21),
    _CiscoatmSigDetectRestarts_Type()
)
ciscoatmSigDetectRestarts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigDetectRestarts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigDetectRestarts.setDescription("Number of Restart Activity errors detected on this interface. The Restart Activity Counter provides a count of host, switch, or network restart activity. This counter is incremented when receiving a RESTART message.")
_CiscoatmSigEmitRestarts_Type = Counter32
_CiscoatmSigEmitRestarts_Object = MibTableColumn
ciscoatmSigEmitRestarts = _CiscoatmSigEmitRestarts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 22),
    _CiscoatmSigEmitRestarts_Type()
)
ciscoatmSigEmitRestarts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigEmitRestarts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigEmitRestarts.setDescription("Number of Restart Activity errors transmitted from this interface. The Restart Activity Counter provides a count of host, switch, or network restart activity. This counter is incremented when transmitting a RESTART message.")
_CiscoatmSigInEstabls_Type = Counter32
_CiscoatmSigInEstabls_Object = MibTableColumn
ciscoatmSigInEstabls = _CiscoatmSigInEstabls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 23),
    _CiscoatmSigInEstabls_Type()
)
ciscoatmSigInEstabls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigInEstabls.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigInEstabls.setDescription("Number of SVC VCCs established at this signalling entity for incoming connections.")
_CiscoatmSigOutEstabls_Type = Counter32
_CiscoatmSigOutEstabls_Object = MibTableColumn
ciscoatmSigOutEstabls = _CiscoatmSigOutEstabls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 1, 1, 24),
    _CiscoatmSigOutEstabls_Type()
)
ciscoatmSigOutEstabls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmSigOutEstabls.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigOutEstabls.setDescription("Number of SVC VCCs established at this signalling entity for outgoing connections.")
_CiscoatmSigSupportTable_Object = MibTable
ciscoatmSigSupportTable = _CiscoatmSigSupportTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoatmSigSupportTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportTable.setDescription("This table contains ATM local interface configuration parameters, one entry per ATM signalling interface.")
_CiscoatmSigSupportEntry_Object = MibTableRow
ciscoatmSigSupportEntry = _CiscoatmSigSupportEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2, 1)
)
ciscoatmSigSupportEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ciscoatmSigSupportEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportEntry.setDescription("This list contains signalling configuration parameters and state variables.")


class _CiscoatmSigSupportClgPtyNumDel_Type(Integer32):
    """Custom type ciscoatmSigSupportClgPtyNumDel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoatmSigSupportClgPtyNumDel_Type.__name__ = "Integer32"
_CiscoatmSigSupportClgPtyNumDel_Object = MibTableColumn
ciscoatmSigSupportClgPtyNumDel = _CiscoatmSigSupportClgPtyNumDel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2, 1, 1),
    _CiscoatmSigSupportClgPtyNumDel_Type()
)
ciscoatmSigSupportClgPtyNumDel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmSigSupportClgPtyNumDel.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportClgPtyNumDel.setDescription("This object indicates whether the Calling Party Number Information Element is transferred to the called party address. The value of this object can be: - enabled(1) This Information Element is transferred to the called party - disabled(2) This Information Element is NOT transferred to the called party.")


class _CiscoatmSigSupportClgPtySubAddr_Type(Integer32):
    """Custom type ciscoatmSigSupportClgPtySubAddr based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoatmSigSupportClgPtySubAddr_Type.__name__ = "Integer32"
_CiscoatmSigSupportClgPtySubAddr_Object = MibTableColumn
ciscoatmSigSupportClgPtySubAddr = _CiscoatmSigSupportClgPtySubAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2, 1, 2),
    _CiscoatmSigSupportClgPtySubAddr_Type()
)
ciscoatmSigSupportClgPtySubAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmSigSupportClgPtySubAddr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportClgPtySubAddr.setDescription("This object indicates whether to accept and transfer the Calling Party Subaddress Information Element from the calling party to the called party. Calling party subaddress information shall only be transferred to the called party if calling party number delivery is enabled (i.e., atmSigSupportClgPtyNumDel = 'enabled(1)'. The value of this object can be: - enabled(1) This Information Element is transferred to the called party - disabled(2) This Information Element is NOT transferred to the called party.")


class _CiscoatmSigSupportCldPtySubAddr_Type(Integer32):
    """Custom type ciscoatmSigSupportCldPtySubAddr based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoatmSigSupportCldPtySubAddr_Type.__name__ = "Integer32"
_CiscoatmSigSupportCldPtySubAddr_Object = MibTableColumn
ciscoatmSigSupportCldPtySubAddr = _CiscoatmSigSupportCldPtySubAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2, 1, 3),
    _CiscoatmSigSupportCldPtySubAddr_Type()
)
ciscoatmSigSupportCldPtySubAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmSigSupportCldPtySubAddr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportCldPtySubAddr.setDescription("This object indicates whether to accept, transfer, and deliver the Called Party Subaddress Information Element from the calling party to the called party. The value of this object can be: - enabled(1) This Information Element is transferred to the called party - disabled(2) This Information Element is NOT transferred to the called party.")


class _CiscoatmSigSupportHiLyrInfo_Type(Integer32):
    """Custom type ciscoatmSigSupportHiLyrInfo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoatmSigSupportHiLyrInfo_Type.__name__ = "Integer32"
_CiscoatmSigSupportHiLyrInfo_Object = MibTableColumn
ciscoatmSigSupportHiLyrInfo = _CiscoatmSigSupportHiLyrInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2, 1, 4),
    _CiscoatmSigSupportHiLyrInfo_Type()
)
ciscoatmSigSupportHiLyrInfo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmSigSupportHiLyrInfo.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportHiLyrInfo.setDescription("This object indicates whether to accept, transfer, and deliver the Broadband High Layer Information Element from the calling party to the called party. The value of this object can be: - enabled(1) This Information Element is transferred to the called party - disabled(2) This Information Element is NOT transferred to the called party.")


class _CiscoatmSigSupportLoLyrInfo_Type(Integer32):
    """Custom type ciscoatmSigSupportLoLyrInfo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoatmSigSupportLoLyrInfo_Type.__name__ = "Integer32"
_CiscoatmSigSupportLoLyrInfo_Object = MibTableColumn
ciscoatmSigSupportLoLyrInfo = _CiscoatmSigSupportLoLyrInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2, 1, 5),
    _CiscoatmSigSupportLoLyrInfo_Type()
)
ciscoatmSigSupportLoLyrInfo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmSigSupportLoLyrInfo.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportLoLyrInfo.setDescription("This object indicates whether to accept, transfer, and deliver the Broadband Low Layer Information Element from the calling party to the called party. The value of this object can be: - enabled(1) This Information Element is transferred to the called party - disabled(2) This Information Element is NOT transferred to the called party.")


class _CiscoatmSigSupportBlliRepeatInd_Type(Integer32):
    """Custom type ciscoatmSigSupportBlliRepeatInd based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoatmSigSupportBlliRepeatInd_Type.__name__ = "Integer32"
_CiscoatmSigSupportBlliRepeatInd_Object = MibTableColumn
ciscoatmSigSupportBlliRepeatInd = _CiscoatmSigSupportBlliRepeatInd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2, 1, 6),
    _CiscoatmSigSupportBlliRepeatInd_Type()
)
ciscoatmSigSupportBlliRepeatInd.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmSigSupportBlliRepeatInd.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportBlliRepeatInd.setDescription("This object indicates whether to accept, transfer, and deliver the Broadband Repeat Indicator with two or three instances of the Broadband Low Layer Information Element for low layer information selection from the calling party to the called party. This object shall only be transferred if atmSigSupportLoLyrInfo = 'enabled(1)'. The value of this object can be: - enabled(1) This Information Element is transferred to the called party - disabled(2) This Information Element is NOT transferred to the called party.")


class _CiscoatmSigSupportAALInfo_Type(Integer32):
    """Custom type ciscoatmSigSupportAALInfo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoatmSigSupportAALInfo_Type.__name__ = "Integer32"
_CiscoatmSigSupportAALInfo_Object = MibTableColumn
ciscoatmSigSupportAALInfo = _CiscoatmSigSupportAALInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2, 1, 7),
    _CiscoatmSigSupportAALInfo_Type()
)
ciscoatmSigSupportAALInfo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmSigSupportAALInfo.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportAALInfo.setDescription("This object indicates whether to accept, transfer, and deliver the ATM Adaptation Layer Parameters Information Element from the calling party to the called party. The value of this object can be: - enabled(1) This Information Element is transferred to the called party - disabled(2) This Information Element is NOT transferred to the called party.")


class _CiscoatmSigSupportUnknownIe_Type(Integer32):
    """Custom type ciscoatmSigSupportUnknownIe based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoatmSigSupportUnknownIe_Type.__name__ = "Integer32"
_CiscoatmSigSupportUnknownIe_Object = MibTableColumn
ciscoatmSigSupportUnknownIe = _CiscoatmSigSupportUnknownIe_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 2, 1, 8),
    _CiscoatmSigSupportUnknownIe_Type()
)
ciscoatmSigSupportUnknownIe.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmSigSupportUnknownIe.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmSigSupportUnknownIe.setDescription("This object indicates whether to accept, transfer, and deliver the unknown Information Element from the calling party to the called party, when the IE instruction field flag is set to zero.When the IE action flag is set to one, the IE action indicator should be followed regardless of this configuration. The value of this object can be: - enabled(1) This Information Element is transferred to the called party - disabled(2) This Information Element is NOT transferred to the called party.")
_CiscoatmInterfaceExtTable_Object = MibTable
ciscoatmInterfaceExtTable = _CiscoatmInterfaceExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 3)
)
if mibBuilder.loadTexts:
    ciscoatmInterfaceExtTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmInterfaceExtTable.setDescription("This table contains ATM interface configuration not defined in the atmInterfaceConfTable from the ATM-MIB. This table has information on the VPI/VCI range.")
_CiscoatmInterfaceExtEntry_Object = MibTableRow
ciscoatmInterfaceExtEntry = _CiscoatmInterfaceExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoatmInterfaceExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmInterfaceExtEntry.setDescription("An entry extends the atmInterfaceConfEntry defined in ATM-MIB. Each entry corresponds to an ATM interface.")


class _CiscoatmInterfaceConfMaxSvpcVpi_Type(Integer32):
    """Custom type ciscoatmInterfaceConfMaxSvpcVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoatmInterfaceConfMaxSvpcVpi_Type.__name__ = "Integer32"
_CiscoatmInterfaceConfMaxSvpcVpi_Object = MibTableColumn
ciscoatmInterfaceConfMaxSvpcVpi = _CiscoatmInterfaceConfMaxSvpcVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 3, 1, 16),
    _CiscoatmInterfaceConfMaxSvpcVpi_Type()
)
ciscoatmInterfaceConfMaxSvpcVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmInterfaceConfMaxSvpcVpi.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmInterfaceConfMaxSvpcVpi.setDescription("The maximum VPI that the signalling stack on the ATM interface is configured to support for allocation to switched virtual path connections.")


class _CiscoatmInterfaceCurrentMaxSvpcVpi_Type(Integer32):
    """Custom type ciscoatmInterfaceCurrentMaxSvpcVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoatmInterfaceCurrentMaxSvpcVpi_Type.__name__ = "Integer32"
_CiscoatmInterfaceCurrentMaxSvpcVpi_Object = MibTableColumn
ciscoatmInterfaceCurrentMaxSvpcVpi = _CiscoatmInterfaceCurrentMaxSvpcVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 3, 1, 17),
    _CiscoatmInterfaceCurrentMaxSvpcVpi_Type()
)
ciscoatmInterfaceCurrentMaxSvpcVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmInterfaceCurrentMaxSvpcVpi.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmInterfaceCurrentMaxSvpcVpi.setDescription("The maximum VPI that the signalling stack on the ATM interface may currently allocate to switched virtual path connections. This value is the minimum of ciscoatmInterfaceConfMaxSvpcVpi, and the ciscoatmInterfaceConfMaxSvpcVpi of the interface's UNI/NNI peer. If the interface does not negotiate with its peer to determine the maximum VPI that can be allocated to SVPCs on the interface, then the value of this object must equal ciscoatmInterfaceConfMaxSvpcVpi.")


class _CiscoatmInterfaceConfMaxSvccVpi_Type(Integer32):
    """Custom type ciscoatmInterfaceConfMaxSvccVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoatmInterfaceConfMaxSvccVpi_Type.__name__ = "Integer32"
_CiscoatmInterfaceConfMaxSvccVpi_Object = MibTableColumn
ciscoatmInterfaceConfMaxSvccVpi = _CiscoatmInterfaceConfMaxSvccVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 3, 1, 18),
    _CiscoatmInterfaceConfMaxSvccVpi_Type()
)
ciscoatmInterfaceConfMaxSvccVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmInterfaceConfMaxSvccVpi.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmInterfaceConfMaxSvccVpi.setDescription("The maximum VPI that the signalling stack on the ATM interface is configured to support for allocation to switched virtual channel connections.")


class _CiscoatmInterfaceCurrentMaxSvccVpi_Type(Integer32):
    """Custom type ciscoatmInterfaceCurrentMaxSvccVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoatmInterfaceCurrentMaxSvccVpi_Type.__name__ = "Integer32"
_CiscoatmInterfaceCurrentMaxSvccVpi_Object = MibTableColumn
ciscoatmInterfaceCurrentMaxSvccVpi = _CiscoatmInterfaceCurrentMaxSvccVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 3, 1, 19),
    _CiscoatmInterfaceCurrentMaxSvccVpi_Type()
)
ciscoatmInterfaceCurrentMaxSvccVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmInterfaceCurrentMaxSvccVpi.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmInterfaceCurrentMaxSvccVpi.setDescription("The maximum VPI that the signalling stack on the ATM interface may currently allocate to switched virtual channel connections. This value is the minimum of ciscoatmInterfaceConfMaxSvccVpi, and the ciscoatmInterfaceConfMaxSvccVpi of the interface's UNI/NNI peer. If the interface does not negotiate with its peer to determine the maximum VPI that can be allocated to SVCCs on the interface, then the value of this object must equal ciscoatmInterfaceConfMaxSvccVpi.")


class _CiscoatmInterfaceConfMinSvccVci_Type(Integer32):
    """Custom type ciscoatmInterfaceConfMinSvccVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(32, 4095),
    )


_CiscoatmInterfaceConfMinSvccVci_Type.__name__ = "Integer32"
_CiscoatmInterfaceConfMinSvccVci_Object = MibTableColumn
ciscoatmInterfaceConfMinSvccVci = _CiscoatmInterfaceConfMinSvccVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 3, 1, 20),
    _CiscoatmInterfaceConfMinSvccVci_Type()
)
ciscoatmInterfaceConfMinSvccVci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoatmInterfaceConfMinSvccVci.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmInterfaceConfMinSvccVci.setDescription("The minimum VCI that the signalling stack on the ATM interface is configured to support for allocation to switched virtual channel connections.")


class _CiscoatmInterfaceCurrentMinSvccVci_Type(Integer32):
    """Custom type ciscoatmInterfaceCurrentMinSvccVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(32, 4095),
    )


_CiscoatmInterfaceCurrentMinSvccVci_Type.__name__ = "Integer32"
_CiscoatmInterfaceCurrentMinSvccVci_Object = MibTableColumn
ciscoatmInterfaceCurrentMinSvccVci = _CiscoatmInterfaceCurrentMinSvccVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 1, 3, 1, 21),
    _CiscoatmInterfaceCurrentMinSvccVci_Type()
)
ciscoatmInterfaceCurrentMinSvccVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoatmInterfaceCurrentMinSvccVci.setStatus("current")
if mibBuilder.loadTexts:
    ciscoatmInterfaceCurrentMinSvccVci.setDescription("The minimum VCI that the signalling stack on the ATM interface may currently allocate to switched virtual channel connections. This value is the maximum of ciscoatmInterfaceConfMinSvccVci, and the ciscoatmInterfaceConfMinSvccVci of the interface's UNI/NNI peer. If the interface does not negotiate with its peer to determine the minimum VCI that can be allocated to SVCCs on the interface, then the value of this object must equal ciscoatmInterfaceConfMinSvccVci.")
_Ciscoatm2MIBConformance_ObjectIdentity = ObjectIdentity
ciscoatm2MIBConformance = _Ciscoatm2MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 3)
)
_Ciscoatm2MIBGroups_ObjectIdentity = ObjectIdentity
ciscoatm2MIBGroups = _Ciscoatm2MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 3, 1)
)
_Ciscoatm2MIBCompliances_ObjectIdentity = ObjectIdentity
ciscoatm2MIBCompliances = _Ciscoatm2MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 3, 2)
)
atmInterfaceConfEntry.registerAugmentions(
    ("CISCO-ATM2-MIB",
     "ciscoatmInterfaceExtEntry")
)
ciscoatmInterfaceExtEntry.setIndexNames(*atmInterfaceConfEntry.getIndexNames())

# Managed Objects groups

ciscoAtmSwitchServcHostGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 3, 1, 1)
)
ciscoAtmSwitchServcHostGroup.setObjects(
      *(("CISCO-ATM2-MIB", "ciscoatmSigSSCOPConEvents"),
        ("CISCO-ATM2-MIB", "ciscoatmSigSSCOPErrdPdus"),
        ("CISCO-ATM2-MIB", "ciscoatmSigDetectSetupAttempts"),
        ("CISCO-ATM2-MIB", "ciscoatmSigEmitSetupAttempts"),
        ("CISCO-ATM2-MIB", "ciscoatmSigDetectUnavailRoutes"),
        ("CISCO-ATM2-MIB", "ciscoatmSigEmitUnavailRoutes"),
        ("CISCO-ATM2-MIB", "ciscoatmSigDetectUnavailResrcs"),
        ("CISCO-ATM2-MIB", "ciscoatmSigEmitUnavailResrcs"),
        ("CISCO-ATM2-MIB", "ciscoatmSigDetectCldPtyEvents"),
        ("CISCO-ATM2-MIB", "ciscoatmSigEmitCldPtyEvents"),
        ("CISCO-ATM2-MIB", "ciscoatmSigDetectMsgErrors"),
        ("CISCO-ATM2-MIB", "ciscoatmSigEmitMsgErrors"),
        ("CISCO-ATM2-MIB", "ciscoatmSigDetectClgPtyEvents"),
        ("CISCO-ATM2-MIB", "ciscoatmSigEmitClgPtyEvents"),
        ("CISCO-ATM2-MIB", "ciscoatmSigDetectTimerExpireds"),
        ("CISCO-ATM2-MIB", "ciscoatmSigEmitTimerExpireds"),
        ("CISCO-ATM2-MIB", "ciscoatmSigDetectRestarts"),
        ("CISCO-ATM2-MIB", "ciscoatmSigEmitRestarts"),
        ("CISCO-ATM2-MIB", "ciscoatmSigInEstabls"),
        ("CISCO-ATM2-MIB", "ciscoatmSigOutEstabls"))
)
if mibBuilder.loadTexts:
    ciscoAtmSwitchServcHostGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSwitchServcHostGroup.setDescription("A collection of objects providing information for a Switch/Service/Host that implements ATM interfaces.")

ciscoAtmSwitchServcGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 3, 1, 3)
)
ciscoAtmSwitchServcGroup.setObjects(
      *(("CISCO-ATM2-MIB", "ciscoatmSigSupportClgPtyNumDel"),
        ("CISCO-ATM2-MIB", "ciscoatmSigSupportClgPtySubAddr"),
        ("CISCO-ATM2-MIB", "ciscoatmSigSupportCldPtySubAddr"),
        ("CISCO-ATM2-MIB", "ciscoatmSigSupportHiLyrInfo"),
        ("CISCO-ATM2-MIB", "ciscoatmSigSupportLoLyrInfo"),
        ("CISCO-ATM2-MIB", "ciscoatmSigSupportBlliRepeatInd"),
        ("CISCO-ATM2-MIB", "ciscoatmSigSupportAALInfo"),
        ("CISCO-ATM2-MIB", "ciscoatmSigSupportUnknownIe"))
)
if mibBuilder.loadTexts:
    ciscoAtmSwitchServcGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSwitchServcGroup.setDescription("A collection of objects providing information for a Switch/Service that implements ATM interfaces.")

ciscoAtmSwitchServcHostGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 3, 1, 4)
)
ciscoAtmSwitchServcHostGroup2.setObjects(
      *(("CISCO-ATM2-MIB", "ciscoatmInterfaceConfMaxSvpcVpi"),
        ("CISCO-ATM2-MIB", "ciscoatmInterfaceCurrentMaxSvpcVpi"),
        ("CISCO-ATM2-MIB", "ciscoatmInterfaceConfMaxSvccVpi"),
        ("CISCO-ATM2-MIB", "ciscoatmInterfaceCurrentMaxSvccVpi"),
        ("CISCO-ATM2-MIB", "ciscoatmInterfaceConfMinSvccVci"),
        ("CISCO-ATM2-MIB", "ciscoatmInterfaceCurrentMinSvccVci"))
)
if mibBuilder.loadTexts:
    ciscoAtmSwitchServcHostGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSwitchServcHostGroup2.setDescription("A collection of objects providing information regarding VPI/VCI range for SVCCs and SVPCs for a Switch/Service/Host that implements ATM interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoatm2MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 3, 2, 1)
)
ciscoatm2MIBCompliance.setObjects(
      *(("CISCO-ATM2-MIB", "ciscoAtmSwitchServcHostGroup"),
        ("CISCO-ATM2-MIB", "ciscoAtmSwitchServcGroup"))
)
if mibBuilder.loadTexts:
    ciscoatm2MIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoatm2MIBCompliance.setDescription("The compliance statement for SNMP entities which represent ATM interfaces. The compliance statements are used to determine if a particular group or object applies to hosts, networks/switches, or both.")

ciscoatm2MIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 23, 3, 2, 2)
)
ciscoatm2MIBCompliance2.setObjects(
      *(("CISCO-ATM2-MIB", "ciscoAtmSwitchServcHostGroup"),
        ("CISCO-ATM2-MIB", "ciscoAtmSwitchServcHostGroup2"),
        ("CISCO-ATM2-MIB", "ciscoAtmSwitchServcGroup"))
)
if mibBuilder.loadTexts:
    ciscoatm2MIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoatm2MIBCompliance2.setDescription("The compliance statement for SNMP entities which represent ATM interfaces. The compliance statements are used to determine if a particular group or object applies to hosts, networks/switches, or both.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM2-MIB",
    **{"ciscoAtm2MIB": ciscoAtm2MIB,
       "ciscoatm2MIBObjects": ciscoatm2MIBObjects,
       "ciscoatmSigStatTable": ciscoatmSigStatTable,
       "ciscoatmSigStatEntry": ciscoatmSigStatEntry,
       "ciscoatmSigSSCOPConEvents": ciscoatmSigSSCOPConEvents,
       "ciscoatmSigSSCOPErrdPdus": ciscoatmSigSSCOPErrdPdus,
       "ciscoatmSigDetectSetupAttempts": ciscoatmSigDetectSetupAttempts,
       "ciscoatmSigEmitSetupAttempts": ciscoatmSigEmitSetupAttempts,
       "ciscoatmSigDetectUnavailRoutes": ciscoatmSigDetectUnavailRoutes,
       "ciscoatmSigEmitUnavailRoutes": ciscoatmSigEmitUnavailRoutes,
       "ciscoatmSigDetectUnavailResrcs": ciscoatmSigDetectUnavailResrcs,
       "ciscoatmSigEmitUnavailResrcs": ciscoatmSigEmitUnavailResrcs,
       "ciscoatmSigDetectCldPtyEvents": ciscoatmSigDetectCldPtyEvents,
       "ciscoatmSigEmitCldPtyEvents": ciscoatmSigEmitCldPtyEvents,
       "ciscoatmSigDetectMsgErrors": ciscoatmSigDetectMsgErrors,
       "ciscoatmSigEmitMsgErrors": ciscoatmSigEmitMsgErrors,
       "ciscoatmSigDetectClgPtyEvents": ciscoatmSigDetectClgPtyEvents,
       "ciscoatmSigEmitClgPtyEvents": ciscoatmSigEmitClgPtyEvents,
       "ciscoatmSigDetectTimerExpireds": ciscoatmSigDetectTimerExpireds,
       "ciscoatmSigEmitTimerExpireds": ciscoatmSigEmitTimerExpireds,
       "ciscoatmSigDetectRestarts": ciscoatmSigDetectRestarts,
       "ciscoatmSigEmitRestarts": ciscoatmSigEmitRestarts,
       "ciscoatmSigInEstabls": ciscoatmSigInEstabls,
       "ciscoatmSigOutEstabls": ciscoatmSigOutEstabls,
       "ciscoatmSigSupportTable": ciscoatmSigSupportTable,
       "ciscoatmSigSupportEntry": ciscoatmSigSupportEntry,
       "ciscoatmSigSupportClgPtyNumDel": ciscoatmSigSupportClgPtyNumDel,
       "ciscoatmSigSupportClgPtySubAddr": ciscoatmSigSupportClgPtySubAddr,
       "ciscoatmSigSupportCldPtySubAddr": ciscoatmSigSupportCldPtySubAddr,
       "ciscoatmSigSupportHiLyrInfo": ciscoatmSigSupportHiLyrInfo,
       "ciscoatmSigSupportLoLyrInfo": ciscoatmSigSupportLoLyrInfo,
       "ciscoatmSigSupportBlliRepeatInd": ciscoatmSigSupportBlliRepeatInd,
       "ciscoatmSigSupportAALInfo": ciscoatmSigSupportAALInfo,
       "ciscoatmSigSupportUnknownIe": ciscoatmSigSupportUnknownIe,
       "ciscoatmInterfaceExtTable": ciscoatmInterfaceExtTable,
       "ciscoatmInterfaceExtEntry": ciscoatmInterfaceExtEntry,
       "ciscoatmInterfaceConfMaxSvpcVpi": ciscoatmInterfaceConfMaxSvpcVpi,
       "ciscoatmInterfaceCurrentMaxSvpcVpi": ciscoatmInterfaceCurrentMaxSvpcVpi,
       "ciscoatmInterfaceConfMaxSvccVpi": ciscoatmInterfaceConfMaxSvccVpi,
       "ciscoatmInterfaceCurrentMaxSvccVpi": ciscoatmInterfaceCurrentMaxSvccVpi,
       "ciscoatmInterfaceConfMinSvccVci": ciscoatmInterfaceConfMinSvccVci,
       "ciscoatmInterfaceCurrentMinSvccVci": ciscoatmInterfaceCurrentMinSvccVci,
       "ciscoatm2MIBConformance": ciscoatm2MIBConformance,
       "ciscoatm2MIBGroups": ciscoatm2MIBGroups,
       "ciscoAtmSwitchServcHostGroup": ciscoAtmSwitchServcHostGroup,
       "ciscoAtmSwitchServcGroup": ciscoAtmSwitchServcGroup,
       "ciscoAtmSwitchServcHostGroup2": ciscoAtmSwitchServcHostGroup2,
       "ciscoatm2MIBCompliances": ciscoatm2MIBCompliances,
       "ciscoatm2MIBCompliance": ciscoatm2MIBCompliance,
       "ciscoatm2MIBCompliance2": ciscoatm2MIBCompliance2}
)
